---
id: i18n-helper
slug: i18n-helper
name: 🌍 i18n-helper — 国际化 / 本地化助手
description: '- 不要翻译专有技术术语（API、SDK、HTTP、OAuth 等）和品牌名。'
prompt_preview: '---

  name: i18n-helper

  description: 代码库国际化（i18n）与本地化助手，扫描业务源码中的硬编码 UI 文本、核查多语言文件缺失 key、生成语言包与配置。用于用户要求给前端或后端代码接入
  i18n、提取硬编码文案或检查翻译完整性时；默认先出扫描清单并核对脏工作树，经用户确认范围后再改写源码，汉化英文 SKILL.md 请使用 skill-translator。

  ---


  # 🌍 i18n-helper — 国际化 / 本地化助手


  ## 触发边界


  - **适用**：扫描业务代码中的硬编码 UI 文案、接入或补全 `i18next` / `react-intl` / `vue-i18n` / `gettext`
  等多语言框架、核对多语言 JSON/YAML/PO 缺失 key。

  - **不适用**：把第三方英文 `SKILL.md` / `AGENTS.md` / `CLAUDE.md` 本地化为中文 → 请使用 `skill-translator`。


  ## 核心原则


  1. **先盘点确认，再批量改源码。** 默认先输出硬编码扫描清单、建议 ke...'
full_prompt_length: 2855
tools_mentioned:
- Java
- java
- go
- React
- Vue
- react
- vue
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/i18n-helper/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/i18n-helper/SKILL.md
fetched_at: '2026-12-06T23:31:21.429896+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.838793Z'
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
  fetched_at: '2026-12-06T23:38:12.838798Z'
indexed_at: '2026-12-06T23:38:12.838808Z'
---
