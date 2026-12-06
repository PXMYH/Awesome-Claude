---
id: c-weather
slug: c-weather
name: Weather — Forecasts & Conditions
description: '- Default to the user''s location (check memory/SOUL.md for city)'
prompt_preview: '---

  name: c-weather

  description: Weather forecasts and conditions — current, hourly, multi-day. No API
  key needed.

  tags: [weather, forecast, temperature, assistant]

  ---


  # Weather — Forecasts & Conditions


  Get weather information using `curl` and wttr.in. No API key required, no tool to
  install.


  ## Commands


  ```bash

  # Current weather (auto-detects location)

  curl -s "wttr.in?format=3"


  # Detailed current conditions

  curl -s "wttr.in?format=%l:+%c+%t+%h+%w+%p"


  # Full forecast (today + 2 days)

  cur...'
full_prompt_length: 1406
tools_mentioned: []
category: community
category_display: Community
source_repo: daxaur/openpaw
source_path: skills/c-weather/SKILL.md
source_url: https://github.com/daxaur/openpaw/blob/main/skills/c-weather/SKILL.md
fetched_at: '2026-12-06T23:29:45.117107+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:11.327094Z'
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
  fetched_at: '2026-12-06T23:38:11.327100Z'
indexed_at: '2026-12-06T23:38:11.327106Z'
---
