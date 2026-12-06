---
id: health
slug: health
name: /harness:health
description: Print final health status. If critical issues remain that couldn't be
  auto-corrected, warn the user.
prompt_preview: '---

  name: harness:health

  description: "Use when the user wants to check dataset quality, diagnose eval issues,
  or before running evolve. Checks size, difficulty distribution, dead examples, coverage,
  and splits. Auto-corrects issues found."

  allowed-tools: [Read, Write, Edit, Bash, Glob, Grep, Agent, AskUserQuestion]

  ---


  # /harness:health


  Check eval dataset quality and auto-correct issues. Can be run independently or
  is invoked by `/harness:evolve` before the iteration loop.


  ## Prerequisites...'
full_prompt_length: 3872
tools_mentioned:
- python
- Python
category: community
category_display: Community
source_repo: raphaelchristi/harness-evolver
source_path: skills/health/SKILL.md
source_url: https://github.com/raphaelchristi/harness-evolver/blob/main/skills/health/SKILL.md
fetched_at: '2026-12-06T23:35:39.076053+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:17.399876Z'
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
  fetched_at: '2026-12-06T23:38:17.399882Z'
indexed_at: '2026-12-06T23:38:17.399888Z'
---
