---
id: verify-unbrowse
slug: verify-unbrowse
name: verify-unbrowse
description: When a command, tool, screen or route changes, update its file under
  `references/features/`. In Claude Code, run
prompt_preview: '---

  name: verify-unbrowse

  description: Prove a change to the Unbrowse node (unbrowse-core) works by running
  it. Builds the node from this checkout, starts a scratch node on its own port and
  home that never touches the owner''s node on 7788, checks it with a doctor, asks
  it for a goal on a real page the way an agent does (unbrowse_do, the agent API,
  MCP tools, unb, owner commands), shows its logs, and cleans up while keeping the
  evidence. Use before saying an Unbrowse change works, when a reviewer...'
full_prompt_length: 8911
tools_mentioned:
- rust
category: community
category_display: Community
source_repo: unbrowse-ai/unbrowse
source_path: skills/verify-unbrowse/SKILL.md
source_url: https://github.com/unbrowse-ai/unbrowse/blob/main/skills/verify-unbrowse/SKILL.md
fetched_at: '2026-12-06T23:36:34.232067+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:17.964497Z'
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
  fetched_at: '2026-12-06T23:38:17.964503Z'
indexed_at: '2026-12-06T23:38:17.964508Z'
---
