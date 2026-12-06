---
id: refactor-advisor
slug: refactor-advisor
name: 代码重构顾问
description: '- 重构必须保持外部可观察行为不变（Behavior-preserving）；若同时发现产品逻辑 Bug，先单独报告，不悄悄混入重构。'
prompt_preview: '---

  name: refactor-advisor

  description: 存量代码重构顾问，默认只读扫描目标模块的坏味道、耦合热点与变更风险，输出可分阶段验证的中文重构方案。用于用户要求梳理技术债务、治理大文件/长函数、降低模块耦合或制定重构路线图时；默认仅输出建议方案、未经确认不直接修改源码，单次
  PR/git diff 缺陷审查请使用 zh-code-reviewer。

  ---


  # 代码重构顾问


  ## 触发边界


  - **适用**：诊断存量代码库的结构坏味道、模块耦合与技术债，制定小步可验证的重构方案。

  - **不适用**：审查本次 `git diff` 或 PR 变更缺陷 → `zh-code-reviewer`；定位运行时慢接口/内存热点 → `perf-profiler`；自动修复
  ESLint 报错 → `eslint-fix`。


  ## 核心原则


  1. **默认只读出方案，确认后再动手。** 用户只要求分析、评估或给建议时，严禁直接改写源码；经用户明确选定某一阶段并授权后，才小步实施重构。

  2. **先看测试护栏与调用面。** 不在无测试覆盖、未理清调用方的前...'
full_prompt_length: 2622
tools_mentioned:
- typescript
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/refactor-advisor/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/refactor-advisor/SKILL.md
fetched_at: '2026-12-06T23:31:21.828936+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.847534Z'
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
  fetched_at: '2026-12-06T23:38:12.847540Z'
indexed_at: '2026-12-06T23:38:12.847545Z'
---
