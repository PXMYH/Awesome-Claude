---
id: ds-mapper
slug: ds-mapper
name: 项目目录结构地图（Directory Structure Mapper）
description: '- 默认只读，不修改仓库中的任何文件。'
prompt_preview: "---\nname: ds-mapper\ndescription: 项目目录结构地图生成器，只读扫描代码库并输出带中文注释的可视化目录树、模块职责表与启动入口建议。用于用户要求「带我看看项目结构」「这个仓库怎么组织的」「画目录树」或快速上手陌生代码库时；仅产出结构导览，不替代项目\
  \ README 编写（zh-readme）或详细技术/API 手册生成（zh-docgen）。\n---\n\n# 项目目录结构地图（Directory Structure\
  \ Mapper）\n\n## 触发边界\n\n- **适用**：快速梳理任意代码库的目录层级、模块职责、入口文件与配置文件分布。\n- **不适用**：撰写开源仓库展示首页\
  \ → `zh-readme`；撰写详细架构设计、API 手册或运维文档 → `zh-docgen`。\n\n## 工作流程\n\n1. **跨平台扫描根目录（只读）**\n\
  \   - 优先使用当前 Agent 原生文件列举工具，或跨平台 Git 命令获取受版本控制的目录结构（Windows 含中文路径时关闭引号转义）：\n   \
  \  - Git 仓库：`git -c core.quotepath=false..."
full_prompt_length: 2014
tools_mentioned:
- TypeScript
- FastAPI
- Python
- go
- Go
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/ds-mapper/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/ds-mapper/SKILL.md
fetched_at: '2026-12-06T23:31:20.642977+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.821559Z'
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
  fetched_at: '2026-12-06T23:38:12.821565Z'
indexed_at: '2026-12-06T23:38:12.821570Z'
---
