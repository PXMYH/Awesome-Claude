---
id: evolve
slug: evolve
name: /harness:evolve
description: 'Plus: LangSmith URL, `git log --oneline` summary, suggest `/harness:deploy`.'
prompt_preview: '---

  name: harness:evolve

  description: "Use when the user wants to run the optimization loop, improve agent
  performance, evolve the agent, or iterate on quality. Requires .evolver.json to
  exist (run harness:setup first)."

  argument-hint: "[--iterations N]"

  allowed-tools: [Read, Write, Edit, Bash, Glob, Grep, Agent, AskUserQuestion]

  ---


  # /harness:evolve


  Run the propose-evaluate-iterate loop. LangSmith is the evaluation backend, git
  worktrees provide isolation.


  ## Setup


  `.evolver.json` must exi...'
full_prompt_length: 14113
tools_mentioned:
- python
- Python
category: community
category_display: Community
source_repo: raphaelchristi/harness-evolver
source_path: skills/evolve/SKILL.md
source_url: https://github.com/raphaelchristi/harness-evolver/blob/main/skills/evolve/SKILL.md
fetched_at: '2026-12-06T23:35:38.917535+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:17.396929Z'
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
  fetched_at: '2026-12-06T23:38:17.396935Z'
indexed_at: '2026-12-06T23:38:17.396946Z'
---
