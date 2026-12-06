---
id: training-llms-megatron
slug: training-llms-megatron
name: Megatron-Core - Large-Scale LLM Training
description: '- `tensorrt-llm`: Optimizes LLM inference with NVIDIA TensorRT for maximum
  throughput and lowest latency.'
prompt_preview: '---

  name: training-llms-megatron

  description: Trains large language models (2B-462B parameters) with NVIDIA Megatron-Core
  using tensor, pipeline, sequence, context, and expert parallelism, plus FP8 on H100
  and MoE configuration for Mixtral-style models. Covers choosing TP/PP/DP/CP sizes,
  launching distributed training, tuning micro-batch size, and fixing low MFU, out-of-memory
  errors, and diverging loss. Use when training models above 10B parameters on NVIDIA
  A100/H100 GPUs, when setting up 3D p...'
full_prompt_length: 12390
tools_mentioned:
- Docker
- docker
category: community
category_display: Community
source_repo: KalarisLabs/research-agent-skills
source_path: skills/training-llms-megatron/SKILL.md
source_url: https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/training-llms-megatron/SKILL.md
fetched_at: '2026-12-06T23:27:08.691609+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:08.935245Z'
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
  fetched_at: '2026-12-06T23:38:08.935250Z'
indexed_at: '2026-12-06T23:38:08.935256Z'
---
