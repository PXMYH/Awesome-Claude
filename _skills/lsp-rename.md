---
id: lsp-rename
slug: lsp-rename
name: 'lsp-rename: Safe Symbol Rename'
description: Tested with `gopls`, `typescript-language-server`, and `rust-analyzer`.
  Most
prompt_preview: '---

  name: lsp-rename

  description: Two-phase safe rename across the entire workspace. Use when renaming
  any symbol, function, method, variable, type, or identifier — shows all affected
  sites before executing atomically via LSP. Never renames without confirmation.

  argument-hint: "[old-name] [new-name]"

  user-invocable: true

  allowed-tools: mcp__agent-lsp__go_to_symbol mcp__agent-lsp__prepare_rename mcp__agent-lsp__find_references
  mcp__agent-lsp__rename_symbol mcp__agent-lsp__apply_edit mcp__agent-ls...'
full_prompt_length: 7899
tools_mentioned:
- rust
- typescript
- go
category: community
category_display: Community
source_repo: blackwell-systems/agent-lsp
source_path: skills/lsp-rename/SKILL.md
source_url: https://github.com/blackwell-systems/agent-lsp/blob/main/skills/lsp-rename/SKILL.md
fetched_at: '2026-12-06T23:28:40.772813+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:10.248844Z'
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
  fetched_at: '2026-12-06T23:38:10.248850Z'
indexed_at: '2026-12-06T23:38:10.248856Z'
---
