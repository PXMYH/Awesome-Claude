---
id: changelog-gen
slug: changelog-gen
name: Changelog 自动生成
description: '- **Breaking Changes** 必须置于最前并加粗提醒，必要时附迁移指引。'
prompt_preview: '---

  name: changelog-gen

  description: 从真实 Git 提交历史生成结构化中文 CHANGELOG 或 Release Notes。用于用户要求生成更新日志、版本发布说明、整理发版变更清单或建议语义化版本号时；兼容
  Conventional Commits 与中文自由提交历史，严禁编造不存在的 PR/Issue/CVE 编号，覆盖 CHANGELOG.md、打 git tag
  或发布 Release 前必须取得确认。

  ---


  # Changelog 自动生成


  ## 触发边界


  - **适用**：基于真实 Git 历史提炼面向用户与开发者的中文 `CHANGELOG` / Release Notes，并给出 Semantic Versioning
  版本号建议。

  - **不适用**：执行暂存、提交、推送、创建 PR 或 rebase → 请使用 `git-workflow`。


  ## 核心原则


  1. **默认只读起草，落盘与发版先确认。** 用户只要求生成更新日志时，直接输出草稿；写入或覆盖 `CHANGELOG.md` 需先确认格式与目标位置，**...'
full_prompt_length: 2740
tools_mentioned: []
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/changelog-gen/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/changelog-gen/SKILL.md
fetched_at: '2026-12-06T23:31:20.193802+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.812912Z'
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
  fetched_at: '2026-12-06T23:38:12.812918Z'
indexed_at: '2026-12-06T23:38:12.812923Z'
---
