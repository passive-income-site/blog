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

## Poster edition: publish a new article

Keep the article as Markdown with `layout: default`, a title, description, date, unique `permalink` and `sitemap: true`. Use `youtube_id` only for the actual companion video. Use `platforms` tags for the platforms covered and link to the most useful related guide at the point where it helps.

Give the article its own `cover_image` when available: a 16:9 WebP with a short, readable headline, a paper-colored type panel, and a real shot or diagram from the piece. If adding a designed cover for a cataloged story, follow the matching rules in `_includes/ascii-cover.html`. These are editorial covers for the site, independent of the video's cover on YouTube. Leave original screenshots sharp in the body.

For referral links, keep the destination URL and `rel="sponsored nofollow"`. Use ordinary platform names in the sentence, and one plain disclosure near the top before the first offer.

Use `_data/ascii_routes.yml` to add a published article to a verified route in the loops map. Platform tags alone do not establish connections between platforms.

## Roadmaps and updates

Loops and Growth are the ways into the site; the dated posts hold the examples. Update `_data/ascii_routes.yml` when a better example replaces one of the stops. A stop should say what to check, then link to the exact article section or a verified video chapter. Don't turn a tested example into a claim that the same result will happen again. Growth lives at `/growth-blog.html`. Keep older posts at their existing URLs even if they're not featured. New posts still go in Markdown and appear in Updates without editing the homepage.

### Explainers versus covers

Inside Loops and Growth, use a short diagram that answers the question at that stop. A wallet receipt, a trade and an ad view mean different things; use labels and link out to actual screenshots for evidence. Keep article covers specific to the story: a slip for a payout, a branching sketch for a market choice, or an annotated screen when the screen is what readers need to see.

## Add a visual evidence story

Use the existing Markdown article and its canonical permalink. Add `evidence: my_story` to the article’s front matter, and create `_data/evidence_my_story.yml`. Keep the existing article body for full notes, old section links and references. The evidence layout uses a hero with one image and a list of `sections`. Every section should answer one question and give the reader the actual frame, screenshot or diagram that helps answer it. Give each section a unique `id`, different from any existing Markdown heading anchor. Include useful `alt` text, a caption clarifying what the image shows, and an exact source/chapter link when you have one. Use local WebPs under `assets/evidence/` for new photos and footage stills; keep the crop large enough to read when enlarged and omit private details.

Use `callouts` for labels a reader can locate on the image. Use the optional metric bars only with a shared unit and an honest scale, and keep calculator scenarios separate from receipts. Place relevant sponsored links in the section that uses them after the shared disclosure. Keep `archive: false` on any companion guide you do not want to list as a post.

The homepage player is set in `index.html`. When replacing it, check the channel’s Videos tab, update the video ID, release label, verified chapters and source still, and retain the external YouTube fallback. The separate Shorts entry does not need to change with a new long video.

### Platform links in visual articles

Keep a primary button near the start and the full list at the end. For a new platform introduced in an evidence section, add a contextual row to `_data/evidence_platform_links.yml` under the article’s evidence key and section ID, or add a `platform_links` mapping directly to the section. Use keys from `_data/platform_actions.yml`, with a short action that explains what to do there. A contextual link already present in the section text is not repeated. Use regular links for sources that aren’t referrals, and keep sponsored destinations disclosed.

## Atlas edition
The root homepage has a Beginner interactive platform map and an Advanced systems view (deep link /#systems). Links load original evidence articles at their existing canonical URLs. The standalone detailed platform guides are platform-*.html with sitemap frontmatter; the field-notes.html index links all older visual essays. Keep the referral destinations as provided, use rel="sponsored nofollow", and disclose once before the first relevant link. A conditional route on the map is not a verified receipt. Keep public images in assets/evidence/; no private account details or unverified earnings claims.

### Daily workspace and personal journal

The daily archive lives at `/work/` and shows the newest **recorded** workday. Eight existing dates have permanent routes such as `/work/2026-12-28.html`; there are no routes for days without work. Add a record to the top of `_data/workdays.json` in descending ISO date order, then add one `work/YYYY-MM-DD.html` page using `layout: workday`, exact `permalink`, quoted ISO `workday`, article title, description, and `sitemap: true`. The archive automatically chooses the newest data entry.

Group original outputs with actual published editions in each activity. Use readable platform names, real direct URLs, existing approved marks and relevant images. A review of a prior publication is not another upload; give it the Review label and link back to its original date. Keep unfinished projects as work in progress, and do not list draft-only posts or personal account dashboards as public publications. Put the workday's outcome and what's next at the bottom.

Full personal journals remain distinct permanent articles, using the `work-journal` layout and `activity_url`. Give the journal its actual cover, public contextual links and captioned evidence instead of embedding a miniature full-page workspace screenshot. Add the article to the appropriate archive and link it from the day's activity. The existing historical routes are intentionally preserved.

## Analytics and privacy
Every rendered page must include `/analytics-consent.css?v=1` and deferred `/analytics-consent.js?v=1` exactly once, either directly for standalone HTML or via its layout. GA4 G-3H5SNJDK1C loads only after the visitor opts in. Do not add direct Google tracking tags, advertising personalization, PII, or measurement keys/secrets. Keep referral anchors marked `rel="sponsored nofollow"` for the consented `referral_click` event. Public campaign links may use `utm_source`, `utm_medium`, and `utm_campaign` with short non-personal labels. Keep the privacy page and the footer preference control available to readers. A reported referral click is not a signup or payment.
