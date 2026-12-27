# Article-first editorial release — 27 Dec 2026

This release updates 15 platform guides, source-backed stories and supporting resource pages while preserving all 43 canonical URLs, public deep links, the homepage body, and its existing navigation. Content and evidence are scoped to actual platform mechanics, historical owner captures, date-labelled public materials and original YouTube walkthrough timestamps. Unverified signed-in payout/first-rig views remain explicitly unverified. Do not convert a viewer's qualifying PTC action into an advertiser conversion metric.

## Edit workflow
- _data/review/editorial-guide-content.json defines purpose, direct answer, time, earning actions and payout routes; _data/review/guides.json contains historical and public step evidence. Update source facts in build_editorial_guides.py or the reviewed guide record. Run python _tools/build_editorial_guides.py to render the 15 guide pages only. Homepage is not modified by this script.
- _data/review/editorial-story-content.json preserves precise evidence-plate IDs and supplements the original _data/evidence_*.yml with action headings, source labels and context. Legacy Markdown text, references and complete source notes remain.
- _data/review/editorial-page-titles.json records search metadata and display titles; static source heads/front matter already reflect this edition. apply_article_metadata.py is a one-time migration of the previous source, not a routine generator.
- _data/review/editorial-story-covers.json and _tools/build_editorial_covers.py document source screenshot/crop compositions. The seven reviewed ad/publishing platform covers use genuine owner/public shots from the 27 Dec Guide refresh evidence pack. Images are actual screen captures, not guessed UI. Existing video thumbnails and footage continue to serve the players.
- ap-editorial-guide.css is scoped to article, guide, directory and support views. Do not use the older full-site generation script to overwrite this edition before the separately requested homepage redesign.
- Recheck time-sensitive payment minima, traffic rules, payout terms and availability against current operator sources. Cases are dated; don't invent account-level outcomes or replace genuine screenshots with mockups.

Verification: build all 43 sitemap routes, check local links and canonical/fragment equality against prior main, compare desktop/mobile in actual browser, then verify cover legibility and deploy only when tested.
