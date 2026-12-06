---
id: build
slug: build
name: build — implement spec
description: '- No sub-agents. No parallel workers. Main thread only.'
prompt_preview: "---\nname: build\ndescription: |\n  Plan-then-execute implementation\
  \ against SPEC.md. Native single-thread\n  loop, no sub-agents. On test or build\
  \ failure, auto-invokes the backprop\n  skill before retrying — a failed verification\
  \ always considers whether\n  a new §V invariant would prevent recurrence. Triggers\
  \ when the user asks\n  to build, implement, execute the spec, or tackle a specific\
  \ §T task\n  (`build §T.3`, `build --next`, `implement next task`, `run the build`).\n\
  \  Expects SPEC.md to exist; i..."
full_prompt_length: 3112
tools_mentioned: []
category: community
category_display: Community
source_repo: JuliusBrussee/blueprint
source_path: skills/build/SKILL.md
source_url: https://github.com/JuliusBrussee/blueprint/blob/main/skills/build/SKILL.md
fetched_at: '2026-12-06T23:25:59.171155+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:08.014653Z'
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
  fetched_at: '2026-12-06T23:38:08.014660Z'
indexed_at: '2026-12-06T23:38:08.014665Z'
---
