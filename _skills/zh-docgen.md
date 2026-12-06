---
id: zh-docgen
slug: zh-docgen
name: 中文技术文档生成器
description: '- 不把 `.env`、配置文件或测试数据中的真实 Token、密码、内网地址写入技术文档。'
prompt_preview: '---

  name: zh-docgen

  description: 从真实代码库生成或更新中文技术文档（架构设计、模块说明、API 参考、配置与运维手册）。用于用户要求写技术文档、补全 docs/ 手册、生成内部
  API 文档或整理模块说明时；先核验真实代码与配置，不编造接口与参数，覆盖已有文档前必须确认，开源仓库首页 README 编写请使用 zh-readme，仅看目录树请使用
  ds-mapper。

  ---


  # 中文技术文档生成器


  ## 触发边界


  **适用场景：**


  - 为已有代码库生成或补全 `docs/` 下的架构设计文档、模块开发指南、配置参考、部署/运维手册或 API 参考文档。

  - 将分散在源码注释（JSDoc / docstring / GoDoc）、路由定义与配置文件中的事实整理为结构化中文文档。


  **不适用场景：**


  - 撰写或重写开源项目首页 `README.md` → 请使用 `zh-readme`。

  - 仅生成带中文注释的目录树速览 → 请使用 `ds-mapper`。

  - 汉化第三方英文 `SKILL.md` / `AGENTS.md` → 请使用...'
full_prompt_length: 1955
tools_mentioned:
- go
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/zh-docgen/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/zh-docgen/SKILL.md
fetched_at: '2026-12-06T23:31:22.648050+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.864515Z'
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
  fetched_at: '2026-12-06T23:38:12.864521Z'
indexed_at: '2026-12-06T23:38:12.864526Z'
---
