---
id: lsp-extract-function
slug: lsp-extract-function
name: 'lsp-extract-function: Extract Code Block into a Named Function'
description: '- **Go:** gopls may offer "Extract function" in code actions for selection
  ranges.'
prompt_preview: '---

  name: lsp-extract-function

  description: Extract a selected code block into a named function. Primary path uses
  the language server''s extract-function code action; falls back to manual extraction
  when no code action is available. Validates captured variables, scope shadowing,
  and compilation after extraction.

  argument-hint: "[file-path] [start-line] [end-line] [new-function-name]"

  user-invocable: true

  allowed-tools: mcp__agent-lsp__list_symbols mcp__agent-lsp__suggest_fixes mcp__agent-lsp__ex...'
full_prompt_length: 8097
tools_mentioned:
- JavaScript
- TypeScript
- Python
- go
- typescript
- Go
category: community
category_display: Community
source_repo: blackwell-systems/agent-lsp
source_path: skills/lsp-extract-function/SKILL.md
source_url: https://github.com/blackwell-systems/agent-lsp/blob/main/skills/lsp-extract-function/SKILL.md
fetched_at: '2026-12-06T23:28:39.235324+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:10.217178Z'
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
  fetched_at: '2026-12-06T23:38:10.217184Z'
indexed_at: '2026-12-06T23:38:10.217190Z'
---
