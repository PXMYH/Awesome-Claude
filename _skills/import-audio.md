---
id: import-audio
slug: import-audio
name: Import Audio Skill
description: Use `resolve_path` with the appropriate `path_type` ("content", "audio",
  "documents") to get the right path.
prompt_preview: '---

  name: import-audio

  description: Moves audio files to the correct album location with proper path structure,
  or pulls an approved take''s WAV and stems straight from Suno. Use when the user
  has downloaded WAV files from Suno or other sources that need to be organized, or
  wants to import the keeper, or its instrumental version, after approving a take.

  argument-hint: <file-path> <album-name> [track-slug] | --from-suno <album-name>
  <track> [--stems | --version instrumental] [--browser <app>]

  mode...'
full_prompt_length: 16943
tools_mentioned:
- go
- rest
category: community
category_display: Community
source_repo: bitwize-music-studio/claude-ai-music-skills
source_path: skills/import-audio/SKILL.md
source_url: https://github.com/bitwize-music-studio/claude-ai-music-skills/blob/main/skills/import-audio/SKILL.md
fetched_at: '2026-12-06T23:28:30.472438+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:10.061082Z'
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
  fetched_at: '2026-12-06T23:38:10.061088Z'
indexed_at: '2026-12-06T23:38:10.061093Z'
---
