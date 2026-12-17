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

Put articles in the appropriate existing folder or in `_posts`. After GitHub Pages builds, the homepage cards list up to three tagged articles, newest first. If a card has fewer than three tagged articles, it fills the remaining slots with existing references. Tag only platforms the post actually discusses. The homepage feature row shows the six newest dated articles with a `youtube_id`. Add the video ID from its YouTube URL as `youtube_id: "VIDEO_ID"`.

## YouTube metadata

Video article cards ask YouTube for the current title when readers open the site and use YouTube's thumbnail URL directly. The original titles stay in the HTML as fallbacks if YouTube is unavailable; thumbnails may take time to refresh in YouTube's cache. Changing the title or thumbnail on YouTube does not require a GitHub edit. New tagged and dated video posts appear on the homepage after a build. The separate seven-video archive is curated in `_layouts/default.html`.

## Sitemap

The public sitemap is `/blog/sitemap.xml`. Videos with a `youtube_id` and standard Jekyll posts are included automatically. For another content page, use `sitemap: true` in its front matter or add its canonical URL path to the static sitemap list. Use `sitemap: false` to exclude an article. The sitemap omits duplicate archive routes and non-content files.
