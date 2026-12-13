---
id: migrate-orjson-to-meteorjson-migrate-orjson-to-meteorjson
slug: migrate-orjson-to-meteorjson-migrate-orjson-to-meteorjson
name: Migrate from orjson to meteorjson
description: Report the direct changes, tests and outcomes, any checks that could
  not run, and which parent packages or environments still need attention. If the
  shim was used, report runtime behavior and the orig...
prompt_preview: '---

  name: migrate-orjson-to-meteorjson

  description: Migrates direct Python uses of orjson to meteorjson and identifies
  packages that still require orjson. Use when implementing or reviewing that migration.

  ---


  # Migrate from orjson to meteorjson


  ## When to Use


  Use this skill when a project needs meteorjson to retain the orjson 3.13 API while
  it plans a longer-term migration. Trail of Bits has committed to security fixes
  through May 31, 2027. Plan to move off the fork before that date.


  ## Whe...'
full_prompt_length: 6189
tools_mentioned:
- go
- python
- Python
category: security
category_display: Security
source_repo: trailofbits/skills
source_path: plugins/migrate-orjson-to-meteorjson/skills/migrate-orjson-to-meteorjson/SKILL.md
source_url: https://github.com/trailofbits/skills/blob/main/plugins/migrate-orjson-to-meteorjson/skills/migrate-orjson-to-meteorjson/SKILL.md
fetched_at: '2026-12-13T15:38:31.054737+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-13T15:40:16.553173Z'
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
  fetched_at: '2026-12-13T15:40:16.553178Z'
indexed_at: '2026-12-13T15:40:16.553199Z'
---
