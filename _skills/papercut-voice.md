---
id: papercut-voice
slug: papercut-voice
name: Papercut voice
description: Next is `papercut-build` (stubs, scenes, sound, render). It reads `src/plan.json`
  and the Timing section of `papercut/STORYBOARD.md`. Any later voice change reruns
  `build_vo.py` and `timing_md.py`; th...
prompt_preview: '---

  name: papercut-voice

  description: Voice a papercut reel and time it to the picture. Three paths, local
  Qwen3-TTS, your own recording or another TTS, or a placeholder voice. Covers delivery
  rules, voice.json, captions and scene timing. Use for "set up the voice", "re-voice
  this", "time the script".

  ---


  # Papercut voice


  Every later stage needs two things in the narration folder: `voice/final_narrator/<id>.wav`
  (one WAV per script line) and `timing_narrator.js` (a start and end for every word...'
full_prompt_length: 7335
tools_mentioned:
- go
- Python
category: community
category_display: Community
source_repo: 0xS4N4TG/papercut-explainer
source_path: skills/papercut-voice/SKILL.md
source_url: https://github.com/0xS4N4TG/papercut-explainer/blob/main/skills/papercut-voice/SKILL.md
fetched_at: '2026-12-06T23:25:09.507866+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:07.397273Z'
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
  fetched_at: '2026-12-06T23:38:07.397293Z'
indexed_at: '2026-12-06T23:38:07.397298Z'
---
