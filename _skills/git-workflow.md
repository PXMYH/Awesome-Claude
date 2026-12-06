---
id: git-workflow
slug: git-workflow
name: Git 工作流助手
description: '- 执行了哪些 Git 动作、影响哪些文件和分支。'
prompt_preview: '---

  name: git-workflow

  description: 安全处理 Git 状态检查、提交信息、commit、分支、push、PR 和 rebase。用于用户要求检查改动、生成或创建提交、管理分支、推送、发起
  PR 或整理历史时；严格区分每个动作的授权，并保护工作树中已有和无关的修改。

  ---


  # Git 工作流助手


  ## 核心原则


  - 只执行用户明确要求的 Git 动作。生成提交信息不等于暂存或提交；提交不等于推送；创建 PR 不等于合并 PR、关闭 Issue 或发布 Release。

  - 把工作树中已有、未跟踪和无关的修改视为用户资产，不覆盖、不回退、不混入本轮提交。

  - 优先使用非交互命令。涉及历史重写、冲突选择或远程覆盖时降低自动化程度。


  ## 工作流程


  ### 1. 读取仓库规则与状态


  先阅读适用的 `AGENTS.md`、`CONTRIBUTING.md`、README、提交规范和 CI 说明，再检查：


  ```bash

  git status --short --branch

  git diff

  git diff --cached

  git log...'
full_prompt_length: 2051
tools_mentioned: []
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/git-workflow/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/git-workflow/SKILL.md
fetched_at: '2026-12-06T23:31:21.178557+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.833081Z'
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
  fetched_at: '2026-12-06T23:38:12.833086Z'
indexed_at: '2026-12-06T23:38:12.833091Z'
---
