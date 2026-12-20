---
id: apify-index-actor-development
slug: apify-index-actor-development
name: Apify index Actor development (scraper + index pair)
description: '- [references/scraper-actor.md](references/scraper-actor.md) - Actor
  A: dual-write, seen-set, partial records, turndown (Patterns 1-4)'
prompt_preview: '---

  name: apify-index-actor-development

  description: Build a two-Actor "scraper + index" pair on Apify in TypeScript. Actor
  A is a scheduled scraper that accumulates records in a named dataset (idempotent
  via a seen-set, keeps partial records on failure, optional HTML-to-Markdown enrichment).
  Actor B is an index/search Actor that reads A''s named dataset and exposes filters
  in two modes from one codebase - a one-shot run (input filters to default dataset)
  and a Standby HTTP API (query params to J...'
full_prompt_length: 13512
tools_mentioned:
- TypeScript
- Python
- JavaScript
- typescript
category: community
category_display: Community
source_repo: apify/awesome-skills
source_path: skills/apify-index-actor-development/SKILL.md
source_url: https://github.com/apify/awesome-skills/blob/main/skills/apify-index-actor-development/SKILL.md
fetched_at: '2026-12-20T07:37:42.431838+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-20T07:46:35.608270Z'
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
  fetched_at: '2026-12-20T07:46:35.608275Z'
indexed_at: '2026-12-20T07:46:35.608280Z'
---
