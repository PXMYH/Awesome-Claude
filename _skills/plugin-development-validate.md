---
id: plugin-development-validate
slug: plugin-development-validate
name: Validate a plugin or marketplace
description: Offer to fix the errors; make changes only after the user agrees.
prompt_preview: '---

  description: Validate a plugin or marketplace with claude plugin validate, then
  run extra checks the official validator doesn''t cover

  argument-hint: "[path] [--strict]"

  allowed-tools: Bash(claude plugin validate *)

  ---


  # Validate a plugin or marketplace


  Target: `$0` if given, else the current directory. The full argument string is:
  $ARGUMENTS


  This skill only reads and reports. Don''t change files unless the user asks for
  fixes afterwards.


  ## 1. Find what to validate


  - If the target has `...'
full_prompt_length: 5241
tools_mentioned: []
category: community
category_display: Community
source_repo: ivan-magda/claude-code-plugin-template
source_path: plugins/plugin-development/skills/validate/SKILL.md
source_url: https://github.com/ivan-magda/claude-code-plugin-template/blob/main/plugins/plugin-development/skills/validate/SKILL.md
fetched_at: '2026-12-20T07:40:13.118017+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-20T07:46:37.721309Z'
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
  fetched_at: '2026-12-20T07:46:37.721314Z'
indexed_at: '2026-12-20T07:46:37.721319Z'
---
