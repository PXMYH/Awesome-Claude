---
id: status
slug: status
name: /harness:status
description: '- Detect stagnation: if last 3 scores within 1% of each other, warn
  and suggest `/harness:evolve` with architect trigger.'
prompt_preview: '---

  name: harness:status

  description: "Use when the user asks about evolution progress, current scores, best
  version, how many iterations ran, or whether the loop is stagnating."

  allowed-tools: [Read, Bash]

  ---


  # /harness:status


  Show current evolution progress.


  ## What To Do


  ### Resolve Tool Path


  ```bash

  TOOLS="${EVOLVER_TOOLS:-$([ -d ".evolver/tools" ] && echo ".evolver/tools" || echo
  "$HOME/.evolver/tools")}"

  EVOLVER_PY="${EVOLVER_PY:-$([ -f "$HOME/.evolver/venv/bin/python" ] && echo "$HO...'
full_prompt_length: 969
tools_mentioned:
- python
category: community
category_display: Community
source_repo: raphaelchristi/harness-evolver
source_path: skills/status/SKILL.md
source_url: https://github.com/raphaelchristi/harness-evolver/blob/main/skills/status/SKILL.md
fetched_at: '2026-12-06T23:35:39.387102+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:17.402891Z'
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
  fetched_at: '2026-12-06T23:38:17.402897Z'
indexed_at: '2026-12-06T23:38:17.402902Z'
---
