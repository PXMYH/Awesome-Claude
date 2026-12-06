---
id: env-manager
slug: env-manager
name: 环境变量管理器
description: '| 框架 | 客户端暴露前缀 | 常见本地文件 | 说明 |'
prompt_preview: '---

  name: env-manager

  description: 环境变量与 .env 安全管理助手，只读扫描 .env* 文件与源码中的环境变量引用、识别缺失或硬编码密钥，并生成脱敏的 .env.example
  与校验模板。用于用户要求整理环境变量、检查缺失配置、核查 .gitignore 泄漏风险或生成配置模板时；绝不回显真实 Secret 原文，修改真实 .env
  文件前必须取得确认。

  ---


  # 环境变量管理器


  ## 触发边界


  - **适用**：梳理项目 `.env*` 变量清单、对比源码引用找出缺失配置、检查 `.gitignore` 与客户端前缀泄露（如 `NEXT_PUBLIC_`
  / `VITE_`）、生成安全的 `.env.example` 与校验 Schema。

  - **不适用**：全仓库源码注入/越权漏洞审计 → `security-audit`；第三方依赖 CVE 核查 → `dep-auditor`。


  ## 核心原则


  1. **凭据零回显。** 扫描 `.env*` 文件时只提取变量名、来源文件和是否为空，**严禁在终端输出、报告、`.env.e...'
full_prompt_length: 3338
tools_mentioned:
- Docker
- Python
- redis
- React
- Vue
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/env-manager/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/env-manager/SKILL.md
fetched_at: '2026-12-06T23:31:20.769363+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.824471Z'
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
  fetched_at: '2026-12-06T23:38:12.824477Z'
indexed_at: '2026-12-06T23:38:12.824483Z'
---
