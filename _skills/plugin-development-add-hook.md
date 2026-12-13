---
id: plugin-development-add-hook
slug: plugin-development-add-hook
name: Add a hook
description: '```'
prompt_preview: '---

  description: Add a hook to a plugin''s hooks/hooks.json, with a script under scripts/
  when it runs a command

  argument-hint: "<EventName> [matcher] [--plugin=<plugin-name>]"

  disable-model-invocation: true

  ---


  # Add a hook


  Add a `$0` hook to a plugin''s `hooks/hooks.json`. Matcher: `$1` (may be empty).
  The full argument string is: $ARGUMENTS


  **Read first:** `${CLAUDE_PLUGIN_ROOT}/skills/plugin-authoring/schemas/hooks-schema.md`.
  It lists every event, which events take a matcher and what it ma...'
full_prompt_length: 5504
tools_mentioned:
- rest
category: community
category_display: Community
source_repo: ivan-magda/claude-code-plugin-template
source_path: plugins/plugin-development/skills/add-hook/SKILL.md
source_url: https://github.com/ivan-magda/claude-code-plugin-template/blob/main/plugins/plugin-development/skills/add-hook/SKILL.md
fetched_at: '2026-12-13T15:34:12.737501+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-13T15:40:13.451586Z'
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
  fetched_at: '2026-12-13T15:40:13.451589Z'
indexed_at: '2026-12-13T15:40:13.451594Z'
---
