---
id: guidance
slug: guidance
name: 'Guidance: Constrained LLM Generation'
description: '- Never fabricate results, parameters, identifiers, citations or statistics.
  If something cannot be run or verified, say so plainly.'
prompt_preview: '---

  name: guidance

  description: Constrains LLM output during generation with Guidance (Microsoft Research),
  using regex, select() choices, context-free grammars, token healing, and @guidance
  functions, with Anthropic, OpenAI, Transformers, and llama.cpp backends. Use when
  you need generated text to match a regex or fixed format such as dates, emails,
  or IDs. Use when you need guaranteed valid JSON, XML, or code from a model. Use
  when building multi-step generation workflows or ReAct-style agents...'
full_prompt_length: 13043
tools_mentioned:
- ReAct
- python
- Python
category: community
category_display: Community
source_repo: KalarisLabs/research-agent-skills
source_path: skills/guidance/SKILL.md
source_url: https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/guidance/SKILL.md
fetched_at: '2026-12-06T23:26:42.520596+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:08.718985Z'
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
  fetched_at: '2026-12-06T23:38:08.718991Z'
indexed_at: '2026-12-06T23:38:08.718996Z'
---
