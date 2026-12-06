---
id: gptq
slug: gptq
name: GPTQ (Generative Pre-trained Transformer Quantization)
description: '- `quantizing-models-bitsandbytes`: Quantizes LLMs to 8-bit or 4-bit
  for 50-75% memory reduction with minimal accuracy loss.'
prompt_preview: '---

  name: gptq

  description: Quantizes LLMs to 4-bit (also 3-bit) with GPTQ using group-wise quantization
  (group size 128 by default), via AutoGPTQ and transformers. Covers loading pre-quantized
  GPTQ models, quantizing your own model, choosing group size, selecting ExLlamaV2,
  Marlin, or Triton kernels, and QLoRA fine-tuning with PEFT. Use when fitting 70B-class
  models onto limited or consumer GPUs, cutting memory about 4x versus FP16, speeding
  up inference, finding pre-quantized checkpoints on Hu...'
full_prompt_length: 14229
tools_mentioned:
- python
category: community
category_display: Community
source_repo: KalarisLabs/research-agent-skills
source_path: skills/gptq/SKILL.md
source_url: https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/gptq/SKILL.md
fetched_at: '2026-12-06T23:26:42.083100+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:08.713257Z'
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
  fetched_at: '2026-12-06T23:38:08.713262Z'
indexed_at: '2026-12-06T23:38:08.713268Z'
---
