---
id: daily-news-caster
slug: daily-news-caster
name: Daily News Caster Skill
description: '- **Scripts executed**: `news-aggregator-skill/scripts/fetch_news.py`
  (fetches news from public sources) and `tts/scripts/tts.py` (generates speech audio).
  Both must be present locally before this ski...'
prompt_preview: "---\nname: daily-news-caster\ndescription: Fetches the latest news\
  \ using news-aggregator-skill, formats it into a podcast script in Markdown format,\
  \ and uses the tts skill to generate a podcast audio file. Use when the user asks\
  \ to get the latest news and read it out as a podcast.\npermissions:\n  - network\n\
  \  - filesystem\ndependencies:\n  skills:\n    - news-aggregator-skill\n    - tts\n\
  \  binaries:\n    - python3\n    - ffmpeg\n---\n\n# Daily News Caster Skill\n\n\
  This skill allows the agent to fetch real-time..."
full_prompt_length: 6534
tools_mentioned: []
category: community
category_display: Community
source_repo: NoizAI/skills
source_path: skills/daily-news-caster/SKILL.md
source_url: https://github.com/NoizAI/skills/blob/main/skills/daily-news-caster/SKILL.md
fetched_at: '2026-12-06T23:27:16.932179+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:09.005013Z'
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
  fetched_at: '2026-12-06T23:38:09.005020Z'
indexed_at: '2026-12-06T23:38:09.005025Z'
---
