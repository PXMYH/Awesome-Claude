---
id: analyze-kernel-bottleneck
slug: analyze-kernel-bottleneck
name: Analyze Kernel Bottleneck
description: '- `pipeline-gpu-kernel` -- implement software pipelining with cp.async
  when analysis identifies a memory-bound kernel with low compute/load ratio'
prompt_preview: "---\nname: analyze-kernel-bottleneck\ndescription: >\n  Systematically\
  \ identify whether a GPU kernel is compute-bound, memory-bound,\n  or latency-bound\
  \ using roofline analysis, occupancy calculations, compute/load\n  ratio per tile,\
  \ and SASS instruction inspection. Produces a decision matrix\n  for optimization\
  \ strategy selection (cp.async, warp interleaving, tiling,\n  double-buffering,\
  \ or CuAssembler hand-tuning).\nlicense: MIT\nallowed-tools: Read Grep Glob Bash\n\
  metadata:\n  author: Philipp Thoss\n  ve..."
full_prompt_length: 16964
tools_mentioned: []
category: community
category_display: Community
source_repo: pjt222/agent-almanac
source_path: skills/analyze-kernel-bottleneck/SKILL.md
source_url: https://github.com/pjt222/agent-almanac/blob/main/skills/analyze-kernel-bottleneck/SKILL.md
fetched_at: '2026-12-06T23:34:26.050101+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:15.955060Z'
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
  fetched_at: '2026-12-06T23:38:15.955067Z'
indexed_at: '2026-12-06T23:38:15.955072Z'
---
