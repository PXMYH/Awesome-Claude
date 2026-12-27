---
id: apify-cross-border-sourcing
slug: apify-cross-border-sourcing
name: 'Cross-border sourcing: AliExpress product to 1688 / Alibaba price ladder'
description: '- **AliExpress row has a `status` other than `ok`** → the product is
  unavailable or removed; report it and skip its image search (nothing is billed for
  it on the image side if you skip).'
prompt_preview: '---

  name: apify-cross-border-sourcing

  description: Find the cheaper upstream source of an AliExpress product. Takes AliExpress
  product URLs, pulls each product''s retail price, variants and main photo, runs
  a reverse image search on 1688.com (Chinese factory prices in CNY) and Alibaba.com
  (export wholesale in USD with MOQ), and returns a price ladder per product - retail
  vs. wholesale, MOQ, supplier, match quality - with the cost stated before the run.
  Use when the user says "find the supplier fo...'
full_prompt_length: 14929
tools_mentioned: []
category: community
category_display: Community
source_repo: apify/awesome-skills
source_path: skills/apify-cross-border-sourcing/SKILL.md
source_url: https://github.com/apify/awesome-skills/blob/main/skills/apify-cross-border-sourcing/SKILL.md
fetched_at: '2026-12-27T08:17:10.163059+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-27T08:34:21.119878Z'
  prompt_quality:
    score: 3.0
    reasoning: Not yet evaluated
  usefulness:
    score: 3.0
    reasoning: Not yet evaluated
  overall_rating: 3.0
  summary: Pending evaluation
github_metrics:
  stars: 0
  forks: 0
  open_issues: 0
  last_commit: null
  fetched_at: '2026-12-27T08:34:21.119883Z'
indexed_at: '2026-12-27T08:34:21.119888Z'
---
