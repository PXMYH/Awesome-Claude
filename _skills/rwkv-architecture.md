---
id: rwkv-architecture
slug: rwkv-architecture
name: RWKV - Receptance Weighted Key Value
description: '- `mamba-architecture`: Explains how to use Mamba selective state-space
  models (state-spaces/mamba package, Mamba-1 with d_state=16 and Mamba-2 with multi-head
  str…'
prompt_preview: '---

  name: rwkv-architecture

  description: Covers the RWKV (Receptance Weighted Key Value) architecture, an RNN/Transformer
  hybrid with O(n) inference and no KV cache, including RWKV-7, its parallel GPT-mode
  training and sequential RNN-mode inference, state passing, fine-tuning with DeepSpeed,
  and CUDA kernel setup. Use when generating text token by token with constant memory,
  processing very long contexts of 100K+ tokens, fine-tuning an RWKV model, comparing
  RWKV memory and speed against Transfor...'
full_prompt_length: 9924
tools_mentioned:
- python
category: community
category_display: Community
source_repo: KalarisLabs/research-agent-skills
source_path: skills/rwkv-architecture/SKILL.md
source_url: https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/rwkv-architecture/SKILL.md
fetched_at: '2026-12-06T23:27:01.758072+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:08.880538Z'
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
  fetched_at: '2026-12-06T23:38:08.880544Z'
indexed_at: '2026-12-06T23:38:08.880549Z'
---
