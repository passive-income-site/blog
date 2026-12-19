# How to add an article to platform cards

Publish a Markdown page with a title, a date, and a `platforms` list in its front matter. An article can belong to more than one card. Use these platform keys: `rollercoin`, `miningblocks`, `faucetpay`, `publish0x`, `mein-ppc`, and `leadsleap`.

```yaml
---
layout: default
title: "What I saw in my next ad test"
date: 2026-12-18
platforms: [miningblocks, mein-ppc]
---
```

Put articles in the appropriate existing folder or in `_posts`. After GitHub Pages builds, the full platform directory lists related articles, newest first. The homepage cards link to each platform’s notes; they don’t repeat the directory’s article lists. Tag only platforms the post actually discusses. The compact Latest from the blog list shows the six newest dated articles with a `youtube_id`. On the homepage, add a local `cover_image` to new video posts so the list has a thumbnail even if YouTube is unavailable. The lead story is hand-picked and is edited separately in `index.html`. Add the video ID from its YouTube URL as `youtube_id: "VIDEO_ID"`.

## Platform brand marks

The homepage and directory use the shared `_includes/platform-heading.html` template. Verified first-party icon files are stored in `assets/platform-marks`, with their official source URLs in `_data/platform_marks.yml`. If a platform does not provide a recognizable official mark, leave it without an image; the visible platform name is still the heading. Article screenshots are separate and should stay with the evidence they document.

## YouTube metadata

Video article cards ask YouTube for the current title when readers open the site and use YouTube's thumbnail URL directly. The original titles stay in the HTML as fallbacks if YouTube is unavailable; thumbnails may take time to refresh in YouTube's cache. Changing the title or thumbnail on YouTube does not require a GitHub edit. New tagged and dated video posts appear on the homepage after a build. The video archive’s featured selection is curated in `_layouts/default.html`.

## Shorts & earning mindset

This homepage lane is curated separately from the platform tests and guides. Replace the Short’s ID in the visible YouTube link, image link, image URL and `data-youtube-thumb` in `index.html` only after the new Short is publicly available. If an upload also has a written article, add it to the editorial list normally through its front matter.

## Sitemap

The public sitemap is `/blog/sitemap.xml`. Videos with a `youtube_id` and standard Jekyll posts are included automatically. For another content page, use `sitemap: true` in its front matter or add its canonical URL path to the static sitemap list. Use `sitemap: false` to exclude an article. The sitemap omits duplicate archive routes and non-content files.

## Add a post or lesson to the Passive Loops field guide

Add one or more workflow keys to the article's front matter. The newest five matching, dated articles appear under “Read and watch next” when the site rebuilds. A post can appear in more than one workflow. This works for articles with or without a video.

```yaml
---
layout: default
title: "What my second traffic test showed"
date: 2026-12-18
description: "What I measured in a second test."
loops: [payment-loop]
loop_notes:
  payment-loop: "I could match the withdrawal to a receipt, but not to a specific ad."
sitemap: true
---
```

Available keys: `platform-loop` (game decisions), `content-loop` (publishing), and `payment-loop` (traffic and payments). Keep each optional `loop_notes` entry to one source-backed takeaway. The card shows that note instead of the article description. The diagrams and featured case studies are edited by hand; new tags and takeaways update the reference lists, not the editorial advice. Set `sitemap: true` for a new standalone non-video Markdown page when it should also be in the public sitemap.

## ASCII edition: publish a new article

Keep the article in Markdown with `layout: default`, a unique `permalink`, title, description, date and `sitemap: true`. For the homepage's latest list, use the `earning/` or `rollercoin/` folder; keep evergreen Start Here separate. Specify `youtube_id` only for the actual companion video. For an article without a video, use a local `cover_image` poster if you have one. Add `platforms` tags using the platform keys in `_data/platform_marks.yml`. Link related articles from the section where they answer the next question; keep documented takeaways and real screenshots in the article. The homepage and archives reuse the cover component, titles and dates automatically.

Video art is converted from your real YouTube thumbnail. It first loads a local lightweight cover, then refreshes and converts the live thumbnail once it comes near the screen. It does not display a raw thumbnail if the refresh fails. To update the offline fallbacks before publishing (requires Python 3 and ImageMagick), run `python scripts/refresh-ascii-covers.py` from the repo. You can also give the command one or more 11-character video IDs. No key needed. Keep the previous fallback if the source is unavailable.

To connect a new article in the interactive map, edit the named route in `_data/ascii_routes.yml`. Add only a route you explain in a published guide; platform tags alone don't assert that funds or visitors can move between two sites.
