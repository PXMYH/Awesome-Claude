---
id: lsp-safe-edit
slug: lsp-safe-edit
name: lsp-safe-edit
description: Report the combined diagnostic diff across all files in the final summary.
prompt_preview: '---

  name: lsp-safe-edit

  description: Wrap any code edit with before/after diagnostic comparison. Speculatively
  previews the change first (preview_edit), then applies to disk only if the error
  delta is acceptable. If post-edit errors appear, surfaces code actions for quick
  fixes. Handles single and multi-file edits.

  user-invocable: true

  allowed-tools: mcp__agent-lsp__start_lsp mcp__agent-lsp__open_document mcp__agent-lsp__get_diagnostics
  mcp__agent-lsp__preview_edit mcp__agent-lsp__simulate_chain...'
full_prompt_length: 10198
tools_mentioned:
- go
category: community
category_display: Community
source_repo: blackwell-systems/agent-lsp
source_path: skills/lsp-safe-edit/SKILL.md
source_url: https://github.com/blackwell-systems/agent-lsp/blob/main/skills/lsp-safe-edit/SKILL.md
fetched_at: '2026-12-06T23:28:40.932564+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:10.251900Z'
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
  fetched_at: '2026-12-06T23:38:10.251906Z'
indexed_at: '2026-12-06T23:38:10.251913Z'
---
