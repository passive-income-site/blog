#!/usr/bin/env python3
"""Refresh offline fallback art from public YouTube covers. Needs ImageMagick and network."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import math
import re
import subprocess
from urllib.request import urlretrieve

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "assets/ascii-covers"
COLS, ROWS = 84, 32
W, H = 840, 480
RAMP = " .:-=+*#%@"
INK = [(238, 227, 207), (221, 237, 227), (244, 217, 197)]

def render(src, filename, work, tint):
    rgb = subprocess.check_output(["magick", str(src), "-resize", f"{W}x{H}^",
                                   "-gravity", "center", "-extent", f"{W}x{H}",
                                   "-resize", f"{COLS}x{ROWS}!", "-depth", "8", "RGB:-"])
    assert len(rgb) == COLS * ROWS * 3
    doc = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="100%" height="100%" fill="#10100f"/><g font-family="DejaVu Sans Mono" font-weight="bold" font-size="16" text-anchor="middle">']
    for i in range(COLS * ROWS):
        red, green, blue = rgb[i*3 : i*3+3]
        lum = (red * .299 + green * .587 + blue * .114) / 255
        v = min(1, max(0, (lum - .045) * 1.18)) ** .74
        level = min(9, math.floor(v * 9 + .5))
        if not level:
            continue
        opacity = (.65 + v * .35)
        color = '#%02x%02x%02x' % tint
        if v >= .55:
            doc.append(f'<rect x="{i%COLS*10}" y="{i//COLS*15}" width="10" height="15" fill="{color}" fill-opacity="{(v-.44)*.32:.3f}"/>')
        doc.append(f'<text x="{i%COLS*10+5}" y="{i//COLS*15+12}" fill="{color}" fill-opacity="{opacity:.3f}">{RAMP[level]}</text>')
    doc.append("</g></svg>")
    svg = work / "cover.svg"
    svg.write_text("".join(doc))
    tmp = work / "cover.webp"
    subprocess.run(["magick", str(svg), "-quality", "87", str(tmp)], check=True)
    filename.write_bytes(tmp.read_bytes())

def get_image(video_id, work):
    for name in ("maxresdefault", "hqdefault"):
        try:
            src = work / "youtube.jpg"
            urlretrieve(f"https://i.ytimg.com/vi/{video_id}/{name}.jpg", src)
            width = int(subprocess.check_output(["magick", "identify", "-format", "%w", str(src)]))
            if width >= 320:
                return src
        except Exception:
            continue
    raise RuntimeError("no suitable YouTube image")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video_ids", nargs="*", help="default: find all article and homepage video IDs")
    args = parser.parse_args()
    ids = {video for video in args.video_ids}
    if not ids:
        ids = {"0v2SNflFNIk"}
        for p in ROOT.glob("**/*.md"):
            if "_site" not in p.parts and p.name != "PUBLISHING.md":
                ids.update(re.findall(r'^youtube_id:\s*["\']?([A-Za-z0-9_-]{11})', p.read_text(), re.M))
    DEST.mkdir(parents=True, exist_ok=True)
    for video in sorted(ids):
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", video):
            parser.error(f"invalid YouTube ID: {video}")
        try:
            with TemporaryDirectory() as tmp:
                work = Path(tmp)
                src = get_image(video, work)
                render(src, DEST / (video + ".webp"), work, INK[ord(video[0]) % len(INK)])
            print(f"Converted {video}")
        except (RuntimeError, subprocess.CalledProcessError) as e:
            print(f"{video}: kept any existing cache ({e})")

if __name__ == "__main__":
    main()
