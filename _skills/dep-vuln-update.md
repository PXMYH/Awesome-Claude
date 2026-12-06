---
id: dep-vuln-update
slug: dep-vuln-update
name: Dependency vulnerability update
description: '`ids` applies everywhere, `repos` to one repo root. A repo''s own `osv-scanner.toml`
  is also honored by osv-scanner. Only waive on the user''s word.'
prompt_preview: '---

  name: dep-vuln-update

  description: Use when dependencies in a repo have known vulnerabilities and need
  updating, including when the dep-vuln hook reports advisories at commit or merge
  request time, when the user asks to fix vulns, patch CVEs or GHSAs, run an audit
  fix, or bump vulnerable packages. Covers scanning tracked lockfiles with osv-scanner,
  choosing the smallest version that clears each advisory, overrides for transitive
  deps, verifying with the repo''s own tests, and committing per r...'
full_prompt_length: 5256
tools_mentioned:
- rest
category: community
category_display: Community
source_repo: sneg55/agent-starter
source_path: skills/dep-vuln-update/SKILL.md
source_url: https://github.com/sneg55/agent-starter/blob/main/skills/dep-vuln-update/SKILL.md
fetched_at: '2026-12-06T23:35:50.775241+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:17.509390Z'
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
  fetched_at: '2026-12-06T23:38:17.509396Z'
indexed_at: '2026-12-06T23:38:17.509401Z'
---
