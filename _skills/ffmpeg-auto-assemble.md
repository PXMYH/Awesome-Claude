---
id: ffmpeg-auto-assemble
slug: ffmpeg-auto-assemble
name: ffmpeg 自动拼接成片 · Auto-assemble with ffmpeg
description: 参考与致谢：思路受 [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)（MIT）「脚本→配音→字幕→合成」流水线启发，本实现为独立编写的纯
  ffmpeg 版本，未复制其代码。
prompt_preview: '---

  name: ffmpeg-auto-assemble

  description: "ffmpeg 自动拼接成片：一条命令把 storyboard.json（商品图/视频片段 + 口播稿）渲染成带配音、字幕花字、转场、BGM
  自动闪避、响度标准化的 9:16 MP4，纯本地运行。Use when the user wants to assemble/edit/render a product
  video, 自动剪辑, 一键成片, 拼接视频, 图片转视频, Ken Burns, add BGM/subtitles/voice-over with ffmpeg,
  or batch-produce short videos without an editor."

  ---


  # ffmpeg 自动拼接成片 · Auto-assemble with ffmpeg


  `storyboard.json` → 配音（edge-tts）→ 每镜 Ken Burns / 视频裁切 → xfade 转场 → ASS 字幕花字 → BGM
  闪避混音 → 两遍 loudnorm（-14 LUFS）→ `ou...'
full_prompt_length: 3459
tools_mentioned:
- python
- Python
category: community
category_display: Community
source_repo: xianyu110/ecommerce-video-skills
source_path: skills/ffmpeg-auto-assemble/SKILL.md
source_url: https://github.com/xianyu110/ecommerce-video-skills/blob/main/skills/ffmpeg-auto-assemble/SKILL.md
fetched_at: '2026-12-06T23:37:09.996923+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:18.475392Z'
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
  fetched_at: '2026-12-06T23:38:18.475398Z'
indexed_at: '2026-12-06T23:38:18.475403Z'
---
