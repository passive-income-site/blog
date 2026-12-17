# How to add an article to platform cards

Publish a Markdown page with a title, a date, and a `platforms` list in its front matter. An article can belong to more than one card. Use these platform keys: `rollercoin`, `miningblocks`, `faucetpay`, `publish0x`, and `mein-ppc`.

```yaml
---
layout: default
title: "What I saw in my next ad test"
date: 2026-12-18
platforms: [miningblocks, mein-ppc]
---
```

Put articles in the appropriate existing folder or in `_posts`. After GitHub Pages builds, the homepage cards list up to three tagged articles, newest first. If a card has fewer than three tagged articles, it fills the remaining slots with existing references. Tag only platforms the post actually discusses. The separate featured article row is still curated manually.
