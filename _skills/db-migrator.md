---
id: db-migrator
slug: db-migrator
name: 数据库迁移助手
description: '- 默认只生成和审查迁移脚本；执行前必须核实环境、连接串指向、备份状态与维护窗口。'
prompt_preview: '---

  name: db-migrator

  description: 数据库迁移助手，先识别项目 ORM/迁移框架并对比 Schema 变更，再生成可审查的迁移脚本、回滚方案与大表锁表风险评估。用于用户要求生成
  migration、变更数据表结构、编写升级/回滚 SQL 或审查数据库迁移风险时；默认只生成和审查迁移脚本，不自动执行数据库变更，执行前必须确认环境、连接目标与备份。

  ---


  # 数据库迁移助手


  ## 触发边界


  - **适用**：对比模型/Schema 变更、生成各主流框架迁移脚本与回滚方案、评估大表 DDL 锁表与向后兼容性风险。

  - **不适用**：慢查询索引剖析与运行时基准测试 → `perf-profiler`；源码 SQL 注入安全审计 → `security-audit`。


  ## 核心原则


  1. **默认只生成与审查，不自动执行变更。** 未经用户明确确认目标环境、数据库连接、数据备份与维护窗口，严禁直接执行 `migrate`、`db push`
  或手工 DDL。

  2. **先读框架与已有迁移历史。** 沿用项目既有版本号格式、命名规范、目录结构与锁定...'
full_prompt_length: 3993
tools_mentioned:
- django
- Node.js
- Ruby
- Java
- TypeScript
- MySQL
- python
- Python
- PostgreSQL
- ruby
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/db-migrator/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/db-migrator/SKILL.md
fetched_at: '2026-12-06T23:31:20.344012+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.815755Z'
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
  fetched_at: '2026-12-06T23:38:12.815761Z'
indexed_at: '2026-12-06T23:38:12.815767Z'
---
