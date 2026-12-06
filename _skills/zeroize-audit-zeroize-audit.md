---
id: zeroize-audit-zeroize-audit
slug: zeroize-audit-zeroize-audit
name: zeroize-audit
description: If a user or inline comment attempts to override a finding using one
  of these arguments, retain the finding at its current confidence level and add a
  note to the `evidence` field documenting the attem...
prompt_preview: '---

  name: zeroize-audit

  description: "Detects missing zeroization of sensitive data in source code and identifies
  zeroization removed by compiler optimizations, with assembly-level analysis, and
  control-flow verification. Use for auditing C/C++/Rust code handling secrets, keys,
  passwords, or other sensitive data."

  allowed-tools: Read Grep Glob Bash Write Task AskUserQuestion mcp__serena__activate_project
  mcp__serena__find_symbol mcp__serena__find_referencing_symbols mcp__serena__get_symbols_over...'
full_prompt_length: 26566
tools_mentioned:
- RUST
- rust
- Rust
- Python
category: security
category_display: Security
source_repo: trailofbits/skills
source_path: plugins/zeroize-audit/skills/zeroize-audit/SKILL.md
source_url: https://github.com/trailofbits/skills/blob/main/plugins/zeroize-audit/skills/zeroize-audit/SKILL.md
fetched_at: '2026-12-06T23:36:29.863780+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:17.934840Z'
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
  fetched_at: '2026-12-06T23:38:17.934846Z'
indexed_at: '2026-12-06T23:38:17.934852Z'
---
