#!/usr/bin/env python3
"""Publish category Markdown posts from this repository to Blogger."""
from __future__ import annotations
import os
import re
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import quote
import markdown
import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
BLOG_ID = os.environ.get("BLOGGER_BLOG_ID", "").strip()
CLIENT_ID = os.environ.get("BLOGGER_CLIENT_ID", "").strip()
CLIENT_SECRET = os.environ.get("BLOGGER_CLIENT_SECRET", "").strip()
REFRESH_TOKEN = os.environ.get("BLOGGER_REFRESH_TOKEN", "").strip()
API_ROOT = f"https://www.googleapis.com/blogger/v3/blogs/{BLOG_ID}"
RAW_ROOT = "https://raw.githubusercontent.com/passive-income-site/blog/main/"


def require_secrets() -> None:
    missing = [name for name, value in {
        "BLOGGER_BLOG_ID": BLOG_ID,
        "BLOGGER_CLIENT_ID": CLIENT_ID,
        "BLOGGER_CLIENT_SECRET": CLIENT_SECRET,
        "BLOGGER_REFRESH_TOKEN": REFRESH_TOKEN,
    }.items() if not value]
    if missing:
        raise RuntimeError("Missing GitHub Actions secrets: " + ", ".join(missing))


def access_token() -> str:
    response = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "refresh_token": REFRESH_TOKEN,
        "grant_type": "refresh_token",
    }, timeout=30)
    response.raise_for_status()
    return response.json()["access_token"]


def parse_post(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", text, re.S)
    if not match:
        raise ValueError(f"{path}: expected YAML frontmatter")
    metadata = yaml.safe_load(match.group(1)) or {}
    return metadata, match.group(2).strip()


def absolute_image(source_path: Path, url: str) -> str:
    if re.match(r"^(?:https?:|data:|//)", url, re.I):
        return url
    relative = PurePosixPath(source_path.parent.as_posix(), url.lstrip("/"))
    return RAW_ROOT + quote(relative.as_posix(), safe="/()@:+,;=-._~")


def render_body(path: Path, markdown_text: str) -> str:
    html = markdown.markdown(markdown_text, extensions=["extra", "sane_lists"])
    html = re.sub(
        r'(<img\b[^>]*\bsrc=["\'])([^"\']+)(["\'])',
        lambda m: m.group(1) + absolute_image(path, m.group(2)) + m.group(3),
        html,
        flags=re.I,
    )
    # Embed YouTube links as a playable video while retaining the source link.
    video = re.search(r"(?:youtu\.be/|youtube\.com/watch\?v=)([A-Za-z0-9_-]{11})", markdown_text)
    if video and "youtube.com/embed/" not in html:
        vid = video.group(1)
        html += (f'<div class="video-container"><iframe width="560" height="315" '
                 f'src="https://www.youtube.com/embed/{vid}" title="YouTube video player" '
                 'frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; '
                 'gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>')
    # Make the article's custom YouTube thumbnail prominent at the top when present.
    if path.as_posix() == "rollercoin/league-reset-freon-plan.md":
        thumb = absolute_image(path, "images/league-reset/youtube-thumbnail.png")
        html = (f'<p><a href="https://youtu.be/P5H9ZLyt0uQ">'
                f'<img src="{thumb}" alt="Watch the RollerCoin league reset video" '
                'style="width:100%;max-width:800px;height:auto"></a></p>') + html
    return f"<!-- github-source:{path.as_posix()} -->\n" + html


def labels_for(path: Path, metadata: dict) -> list[str]:
    labels = metadata.get("labels", metadata.get("tags", [])) or []
    if isinstance(labels, str):
        labels = [labels]
    category = path.parts[0].replace("-", " ").title()
    return list(dict.fromkeys([category, *[str(item) for item in labels]]))


def list_posts(headers: dict) -> list[dict]:
    results: list[dict] = []
    page_token = None
    while True:
        params = {"maxResults": 500, "fetchBodies": "true"}
        if page_token:
            params["pageToken"] = page_token
        response = requests.get(f"{API_ROOT}/posts", headers=headers, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        results.extend(data.get("items", []))
        page_token = data.get("nextPageToken")
        if not page_token:
            return results


def main() -> None:
    require_secrets()
    headers = {"Authorization": f"Bearer {access_token()}", "Content-Type": "application/json"}
    existing = list_posts(headers)
    by_source = {}
    by_title = {}
    for post in existing:
        body = post.get("content", "")
        marker = re.search(r"<!-- github-source:([^ ]+) -->", body)
        if marker:
            by_source[marker.group(1)] = post
        by_title[post.get("title", "").strip()] = post

    for category in ("rollercoin", "earning", "posts"):
        folder = ROOT / category
        if not folder.exists():
            continue
        for path in sorted(folder.rglob("*.md")):
            if path.name.lower() in {"index.md", "readme.md"}:
                continue
            rel_path = path.relative_to(ROOT).as_posix()
            metadata, source = parse_post(path)
            title = str(metadata.get("title") or path.stem.replace("-", " ").title()).strip()
            content = render_body(path.relative_to(ROOT), source)
            payload = {
                "kind": "blogger#post",
                "title": title,
                "content": content,
                "labels": labels_for(path.relative_to(ROOT), metadata),
            }
            description = metadata.get("description") or metadata.get("excerpt")
            if description:
                payload["customMetaData"] = str(description)
            post = by_source.get(rel_path) or by_title.get(title)
            if post:
                post_id = quote(str(post["id"]), safe="")
                response = requests.patch(f"{API_ROOT}/posts/{post_id}", headers=headers,
                                          params={"fetchBody": "true"}, json=payload, timeout=30)
                action = "Updated"
            else:
                response = requests.post(f"{API_ROOT}/posts", headers=headers,
                                         params={"isDraft": "false"}, json=payload, timeout=30)
                action = "Published"
            response.raise_for_status()
            result = response.json()
            print(f"{action}: {title} [{rel_path}] {result.get('url', '')}")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Blogger sync failed: {error}", file=sys.stderr)
        sys.exit(1)
