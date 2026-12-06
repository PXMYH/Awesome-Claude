---
id: skill-curator
slug: skill-curator
name: Skill 收录评估器
description: '- 用户只要求评估时，仅输出报告，不修改仓库或 GitHub 状态。'
prompt_preview: '---

  name: skill-curator

  description: 中文 Skill 收录评估器。用于核验 GitHub 上的 Claude Code、Codex、Agent Skills、Plugin、MCP、CLI
  或 Agent 工作流是否值得加入精选列表；检查真实资产、安装方式、活跃度、重复项和安全边界，并生成分类、中文描述与可追溯证据。

  ---


  # Skill 收录评估器


  对候选资源进行证据驱动的核验。不要只根据仓库简介、搜索摘要或 Star 做决定。


  ## 工作流程


  ### 1. 规范化候选地址


  - 接受 GitHub 仓库、仓库子目录、PR、Issue 或用户提供的项目名。

  - 从 `tree/`、`blob/` 等子路径提取 `owner/repo`，同时保留指向独立 Skill 的原始子路径。

  - 在当前精选列表中搜索仓库名、规范化 URL 和旧名称，判断是新增、重复还是已有条目更新。

  - 遇到仓库重命名或转移时，使用最终规范地址，避免继续收录重定向 URL。


  ```bash

  rg -n "owner/repo|项目名" README.md

  ```...'
full_prompt_length: 3110
tools_mentioned:
- graphql
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/skill-curator/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/skill-curator/SKILL.md
fetched_at: '2026-12-06T23:31:22.097152+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.853211Z'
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
  fetched_at: '2026-12-06T23:38:12.853216Z'
indexed_at: '2026-12-06T23:38:12.853221Z'
---
