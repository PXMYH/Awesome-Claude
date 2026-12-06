---
id: c-review-c-review
slug: c-review-c-review
name: C/C++ Security Review
description: Design rationale, the coverage gate's threat model and its known limitations
  are in
prompt_preview: '---

  name: c-review

  description: Performs comprehensive C/C++ security review for memory corruption,
  integer overflows, race conditions, and platform-specific vulnerabilities. Use when
  auditing native C/C++ applications, reviewing daemons or services for memory safety,
  or hunting integer overflow / use-after-free / race conditions in userspace code.

  allowed-tools: Workflow AskUserQuestion Bash Read

  ---


  # C/C++ Security Review


  Resolve four parameters, make one `Workflow` call, return the report....'
full_prompt_length: 12542
tools_mentioned:
- Rust
- Go
- Python
- Java
category: security
category_display: Security
source_repo: trailofbits/skills
source_path: plugins/c-review/skills/c-review/SKILL.md
source_url: https://github.com/trailofbits/skills/blob/main/plugins/c-review/skills/c-review/SKILL.md
fetched_at: '2026-12-06T23:36:08.190351+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:17.664860Z'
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
  fetched_at: '2026-12-06T23:38:17.664866Z'
indexed_at: '2026-12-06T23:38:17.664876Z'
---
