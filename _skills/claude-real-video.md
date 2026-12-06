---
id: claude-real-video
slug: claude-real-video
name: claude-real-video — let Claude actually watch a video
description: '- `--speakers`: label every transcript line with the speaker ([SPEAKER_00]
  ...) — use for interviews, podcasts, meetings. Needs `pip install "claude-real-video[speakers]"`
  (45 MB local model, download...'
prompt_preview: '---

  name: claude-real-video

  description: Watch a video for the user. Use when the user shares a video URL (YouTube
  etc.) or local video file and wants it summarized, analyzed, or discussed — Claude
  can''t ingest video directly, so this skill extracts scene-aware keyframes + transcript
  first, then reads those.

  ---


  # claude-real-video — let Claude actually watch a video


  ## When to use


  The user gives you a video (URL or file path) and asks what''s in it, to summarize
  it, to analyze its structure,...'
full_prompt_length: 2556
tools_mentioned:
- Python
category: community
category_display: Community
source_repo: HUANGCHIHHUNGLeo/claude-real-video
source_path: skills/claude-real-video/SKILL.md
source_url: https://github.com/HUANGCHIHHUNGLeo/claude-real-video/blob/master/skills/claude-real-video/SKILL.md
fetched_at: '2026-12-06T23:25:37.620802+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:07.686687Z'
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
  fetched_at: '2026-12-06T23:38:07.686693Z'
indexed_at: '2026-12-06T23:38:07.686699Z'
---
