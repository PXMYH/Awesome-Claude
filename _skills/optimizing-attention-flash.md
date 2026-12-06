---
id: optimizing-attention-flash
slug: optimizing-attention-flash
name: Flash Attention - Fast Memory-Efficient Attention
description: '- `rwkv-architecture`: Covers the RWKV (Receptance Weighted Key Value)
  architecture, an RNN/Transformer hybrid with O(n) inference and no KV cache, including
  RWKV…'
prompt_preview: '---

  name: optimizing-attention-flash

  description: Enables Flash Attention for transformer models using PyTorch native
  scaled_dot_product_attention (PyTorch 2.2+) or the flash-attn library, including
  multi-query attention, sliding window attention, and FP8 on H100 (FlashAttention-3).
  Covers profiling speedup, checking accuracy against a baseline, and troubleshooting
  install and GPU support errors. Use when training or running transformers on long
  sequences (over 512 tokens), when standard attenti...'
full_prompt_length: 12869
tools_mentioned:
- python
category: community
category_display: Community
source_repo: KalarisLabs/research-agent-skills
source_path: skills/optimizing-attention-flash/SKILL.md
source_url: https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/optimizing-attention-flash/SKILL.md
fetched_at: '2026-12-06T23:26:53.022500+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:08.814583Z'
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
  fetched_at: '2026-12-06T23:38:08.814589Z'
indexed_at: '2026-12-06T23:38:08.814594Z'
---
