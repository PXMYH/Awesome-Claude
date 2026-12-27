---
id: peft-fine-tuning
slug: peft-fine-tuning
name: PEFT (Parameter-Efficient Fine-Tuning)
description: '- `llm-finetuning-frontends`: Config-driven LLM fine-tuning front-ends:
  Unsloth (fast low-memory LoRA/QLoRA), Axolotl (YAML configs, DPO/KTO/ORPO/GRPO,
  multi-GPU), LLaMA…'
prompt_preview: '---

  name: peft-fine-tuning

  description: Fine-tunes LLMs with Hugging Face PEFT, using LoRA, QLoRA, IA3, AdaLoRA,
  prefix tuning, and prompt tuning so that under 1% of parameters are trained. Covers
  rank, alpha, and target module selection, loading and merging adapters, multi-adapter
  serving, and integration with TRL SFTTrainer, Axolotl, and vLLM. Use when fine-tuning
  7B-70B models on limited GPU memory, when running QLoRA on a single 24GB GPU, when
  choosing LoRA rank and alpha, when merging or sw...'
full_prompt_length: 13032
tools_mentioned:
- Python
- python
category: community
category_display: Community
source_repo: KalarisLabs/research-agent-skills
source_path: skills/peft-fine-tuning/SKILL.md
source_url: https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/peft-fine-tuning/SKILL.md
fetched_at: '2026-12-27T08:15:02.727334+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-27T08:34:20.665231Z'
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
  fetched_at: '2026-12-27T08:34:20.665237Z'
indexed_at: '2026-12-27T08:34:20.665242Z'
---
