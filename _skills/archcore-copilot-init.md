---
id: archcore-copilot-init
slug: archcore-copilot-init
name: /archcore:init
description: 'Idempotency: the flagged Tier-1 facts and the overview are skip-on-exists;
  Tier-2 specs and rules dedupe by filename before create; conversion targets dedupe
  by a topic search before create and, for t...'
prompt_preview: '---

  name: init

  argument-hint: "[import|refresh] [path or domain]"

  description: "First-time Archcore setup. Wires the host (MCP config, hooks, CLAUDE.md/AGENTS.md
  managed block), measures the authored context the repo already holds, then composes
  a first-day seed — stack rule, run guide, data-model, integrations, config, entry
  points, public surface, a linked architecture overview, and specs for the top hotspot
  modules — shown in ONE preview and created on a single confirm. Modes, named as
  the fi...'
full_prompt_length: 18705
tools_mentioned:
- rest
- go
category: community
category_display: Community
source_repo: archcore-ai/archcore
source_path: plugins/archcore-copilot/skills/init/SKILL.md
source_url: https://github.com/archcore-ai/archcore/blob/main/plugins/archcore-copilot/skills/init/SKILL.md
fetched_at: '2026-12-20T07:37:46.147486+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-20T07:46:35.656637Z'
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
  fetched_at: '2026-12-20T07:46:35.656643Z'
indexed_at: '2026-12-20T07:46:35.656648Z'
---
