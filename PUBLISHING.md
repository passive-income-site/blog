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
