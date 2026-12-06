---
id: pipeline-gpu-kernel
slug: pipeline-gpu-kernel
name: Pipeline GPU Kernel
description: '- `analyze-kernel-bottleneck` — identify whether the kernel is memory-bound
  and calculate the compute/load ratio that drives variant selection'
prompt_preview: "---\nname: pipeline-gpu-kernel\ndescription: >\n  Apply software\
  \ pipelining (double-buffering) to a tiled GPU kernel to overlap\n  global memory\
  \ loads with Tensor Core computation. Covers prologue/loop/epilogue\n  restructuring,\
  \ LDG-register vs cp.async (LDGSTS) variant selection based on\n  compute/load ratio,\
  \ shared memory budget verification against architecture-specific\n  occupancy cliffs,\
  \ and SASS-level verification of load/compute overlap.\nlicense: MIT\nallowed-tools:\
  \ Read Write Edit Bash Grep Gl..."
full_prompt_length: 18916
tools_mentioned: []
category: community
category_display: Community
source_repo: pjt222/agent-almanac
source_path: skills/pipeline-gpu-kernel/SKILL.md
source_url: https://github.com/pjt222/agent-almanac/blob/main/skills/pipeline-gpu-kernel/SKILL.md
fetched_at: '2026-12-06T23:35:01.275116+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:16.687500Z'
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
  fetched_at: '2026-12-06T23:38:16.687506Z'
indexed_at: '2026-12-06T23:38:16.687511Z'
---
