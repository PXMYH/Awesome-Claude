---
id: lsp-local-symbols
slug: lsp-local-symbols
name: lsp-local-symbols
description: inspect_symbol(file_path="/repo/server.go", line=42, column=2)
prompt_preview: '---

  name: lsp-local-symbols

  description: Fast file-scoped symbol analysis — find all usages of a symbol within
  the current file, list all symbols defined in the file, and get type info at a position.
  Use when you need local-scope analysis without a workspace-wide search.

  argument-hint: "[symbol-name] in [file-path]"

  user-invocable: true

  allowed-tools: mcp__agent-lsp__open_document mcp__agent-lsp__list_symbols mcp__agent-lsp__inspect_symbol
  mcp__agent-lsp__get_document_highlights

  license: MIT

  com...'
full_prompt_length: 5449
tools_mentioned:
- rust
- go
- typescript
- python
category: community
category_display: Community
source_repo: blackwell-systems/agent-lsp
source_path: skills/lsp-local-symbols/SKILL.md
source_url: https://github.com/blackwell-systems/agent-lsp/blob/main/skills/lsp-local-symbols/SKILL.md
fetched_at: '2026-12-06T23:28:40.266076+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:10.239024Z'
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
  fetched_at: '2026-12-06T23:38:10.239030Z'
indexed_at: '2026-12-06T23:38:10.239036Z'
---
