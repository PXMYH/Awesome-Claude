---
id: plugin-development-test-local
slug: plugin-development-test-local
name: Test a plugin locally
description: If the marketplace or plugin existed before the test, leave it out of
  the cleanup list and say why.
prompt_preview: '---

  description: Load a plugin locally for testing, with --plugin-dir for quick iteration
  or a local marketplace to test the real install path

  argument-hint: "[plugin-path] [--marketplace]"

  disable-model-invocation: true

  ---


  # Test a plugin locally


  Target: `$0` if given, else the current directory. The full argument string is:
  $ARGUMENTS


  The full loop, with sources, is in `${CLAUDE_PLUGIN_ROOT}/skills/plugin-authoring/examples/testing-workflow.md`.


  ## 1. Validate first


  Run `claude plugin va...'
full_prompt_length: 4791
tools_mentioned: []
category: community
category_display: Community
source_repo: ivan-magda/claude-code-plugin-template
source_path: plugins/plugin-development/skills/test-local/SKILL.md
source_url: https://github.com/ivan-magda/claude-code-plugin-template/blob/main/plugins/plugin-development/skills/test-local/SKILL.md
fetched_at: '2026-12-20T07:40:12.998443+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-20T07:46:37.718779Z'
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
  fetched_at: '2026-12-20T07:46:37.718785Z'
indexed_at: '2026-12-20T07:46:37.718789Z'
---
