---
id: lsp-generate
slug: lsp-generate
name: lsp-generate
description: '- Do NOT batch `execute_command` calls — run one generator at a time'
prompt_preview: '---

  name: lsp-generate

  description: Trigger language server code generation — implement interface stubs,
  generate test skeletons, add missing methods, generate mock types. Uses suggest_fixes
  to surface generator options and execute_command to run them.

  argument-hint: "[file-path:line:col] [generation-intent]"

  user-invocable: true

  allowed-tools: mcp__agent-lsp__suggest_fixes mcp__agent-lsp__execute_command mcp__agent-lsp__apply_edit
  mcp__agent-lsp__format_document mcp__agent-lsp__get_diagnostics...'
full_prompt_length: 5888
tools_mentioned:
- TypeScript
- rust
- Python
- go
- typescript
- Rust
- Go
category: community
category_display: Community
source_repo: blackwell-systems/agent-lsp
source_path: skills/lsp-generate/SKILL.md
source_url: https://github.com/blackwell-systems/agent-lsp/blob/main/skills/lsp-generate/SKILL.md
fetched_at: '2026-12-06T23:28:39.665258+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:10.226598Z'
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
  fetched_at: '2026-12-06T23:38:10.226604Z'
indexed_at: '2026-12-06T23:38:10.226610Z'
---
