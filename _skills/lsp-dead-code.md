---
id: lsp-dead-code
slug: lsp-dead-code
name: lsp-dead-code
description: Do NOT auto-delete symbols without user confirmation. Present the dead
  code
prompt_preview: '---

  name: lsp-dead-code

  description: Enumerate exported symbols in a file and surface those with zero references
  across the workspace. Use when auditing for dead code, cleaning up APIs, or checking
  which exports are safe to remove.

  argument-hint: "[file-path]"

  user-invocable: true

  allowed-tools: mcp__agent-lsp__list_symbols mcp__agent-lsp__find_references mcp__agent-lsp__open_document
  mcp__agent-lsp__safe_delete_symbol

  license: MIT

  compatibility: Requires the agent-lsp MCP server (github.com/bla...'
full_prompt_length: 9527
tools_mentioned:
- Go
- TypeScript
- Rust
- go
- Java
- Python
category: community
category_display: Community
source_repo: blackwell-systems/agent-lsp
source_path: skills/lsp-dead-code/SKILL.md
source_url: https://github.com/blackwell-systems/agent-lsp/blob/main/skills/lsp-dead-code/SKILL.md
fetched_at: '2026-12-13T15:32:12.706422+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-13T15:40:11.962526Z'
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
  fetched_at: '2026-12-13T15:40:11.962531Z'
indexed_at: '2026-12-13T15:40:11.962540Z'
---
