---
id: optimizing-attention-flash
slug: optimizing-attention-flash
name: Flash Attention - Fast Memory-Efficient Attention
description: '- `long-context`: Extend context windows of transformer models using
  RoPE, YaRN, ALiBi, and position interpolation techniques.'
prompt_preview: '---

  name: optimizing-attention-flash

  description: Enables Flash Attention for transformer models using PyTorch native
  scaled_dot_product_attention (PyTorch 2.2+) or the flash-attn library, including
  multi-query attention, sliding window attention, and FP8 on H100 (FlashAttention-3).
  Covers profiling speedup, checking accuracy against a baseline, and troubleshooting
  install and GPU support errors. Use when training or running transformers on long
  sequences (over 512 tokens), when standard attenti...'
full_prompt_length: 12880
tools_mentioned:
- python
category: community
category_display: Community
source_repo: KalarisLabs/research-agent-skills
source_path: skills/optimizing-attention-flash/SKILL.md
source_url: https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/optimizing-attention-flash/SKILL.md
fetched_at: '2026-12-27T08:14:58.313368+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-27T08:34:20.647922Z'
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
  fetched_at: '2026-12-27T08:34:20.647928Z'
indexed_at: '2026-12-27T08:34:20.647933Z'
---
