---
id: papercut-build
slug: papercut-build
name: Papercut build
description: Next is `papercut-qa`, which reads stills from the project and `STORYBOARD.md`.
  Run it per scene while building and once on the whole reel before the final render.
  After posting, `papercut-strategy` r...
prompt_preview: '---

  name: papercut-build

  description: Build and render a papercut episode from a storyboard with the library.
  Scaffolds the project, builds scenes with parallel agents, assets and audio, renders
  the mp4, then harvests reusables. Use for "build the reel", "scaffold an episode",
  "rebuild scene 4", "render it".

  ---


  # Papercut build


  Build every episode on the library instead of writing a Remotion project from scratch.
  Read `library/README.md` once.


  ## Preflight


  - Install: **Standard** or Full. N...'
full_prompt_length: 7555
tools_mentioned:
- rest
- Python
category: community
category_display: Community
source_repo: 0xS4N4TG/papercut-explainer
source_path: skills/papercut-build/SKILL.md
source_url: https://github.com/0xS4N4TG/papercut-explainer/blob/main/skills/papercut-build/SKILL.md
fetched_at: '2026-12-06T23:25:08.167792+00:00'
evaluation:
  model: xiaomi/mimo-v2-flash:free
  evaluated_at: '2026-12-06T23:37:50.779298Z'
  prompt_quality:
    score: 3.0
    reasoning: 'Evaluation error: 401 Client Error: Unauthorized for url: https://openrouter.ai/api/v1/chat/completions'
  usefulness:
    score: 3.0
    reasoning: 'Evaluation error: 401 Client Error: Unauthorized for url: https://openrouter.ai/api/v1/chat/completions'
  overall_rating: 3.0
  summary: Evaluation failed
  tags_suggested: []
github_metrics:
  stars: 0
  forks: 0
  open_issues: 0
  last_commit: null
  fetched_at: '2026-12-06T23:38:07.373407Z'
indexed_at: '2026-12-06T23:38:07.373412Z'
---
