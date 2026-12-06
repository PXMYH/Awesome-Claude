---
id: eslint-fix
slug: eslint-fix
name: ESLint 修复助手
description: '- lint：'
prompt_preview: '---

  name: eslint-fix

  description: 安全诊断并修复 ESLint error、warning 和配置兼容问题。用于用户要求运行 lint、解释 ESLint 报错、限定范围自动修复或迁移
  ESLint 配置时；优先使用项目锁定的包管理器与版本，先预检再修改，不自动下载最新版或批量改写无关源码。

  ---


  # ESLint 修复助手


  ## 工作流程


  ### 1. 识别项目工具链


  读取：


  - `package.json` 中的 scripts、`devDependencies` 和 `packageManager`。

  - npm、pnpm、Yarn 或 Bun 的 lockfile。

  - `eslint.config.*`、`.eslintrc.*`、`.eslintignore`、Prettier 和 TypeScript 配置。

  - 适用的仓库规则、Git 状态和用户指定的文件范围。


  优先运行仓库已有的 lint script。只有确认 ESLint 已被当前项目锁定并安装时，才使用对应包管理器的本地执行方式。若缺失依赖，先报告；安装包、更新...'
full_prompt_length: 1742
tools_mentioned:
- TypeScript
- React
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/eslint-fix/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/eslint-fix/SKILL.md
fetched_at: '2026-12-06T23:31:21.037335+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.830299Z'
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
  fetched_at: '2026-12-06T23:38:12.830306Z'
indexed_at: '2026-12-06T23:38:12.830311Z'
---
