---
id: prompt-guard
slug: prompt-guard
name: Prompt Guard - Prompt Injection & Jailbreak Detection
description: '- `nemo-guardrails`: Adds runtime safety rails to LLM applications with
  NVIDIA NeMo Guardrails, configured through Colang 2.0 flows.'
prompt_preview: '---

  name: prompt-guard

  description: Classifies text with Meta''s Prompt Guard, an 86M-parameter model loaded
  from HuggingFace, into BENIGN, INJECTION or JAILBREAK labels to detect prompt injections
  and jailbreak attempts in LLM applications. Covers user input filtering, third-party
  data and RAG document filtering, batch processing, threshold tuning, and sliding-window
  handling of texts over 512 tokens. Use when screening user prompts for jailbreaks
  before they reach an LLM. Use when filtering API...'
full_prompt_length: 12187
tools_mentioned:
- python
category: community
category_display: Community
source_repo: KalarisLabs/research-agent-skills
source_path: skills/prompt-guard/SKILL.md
source_url: https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/prompt-guard/SKILL.md
fetched_at: '2026-12-06T23:26:56.541222+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:08.840295Z'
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
  fetched_at: '2026-12-06T23:38:08.840301Z'
indexed_at: '2026-12-06T23:38:08.840306Z'
---
