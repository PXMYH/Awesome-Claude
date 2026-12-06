---
id: error-translator
slug: error-translator
name: 错误消息翻译专家
description: '- 优先结合仓库里真实出错的文件行号作答，避免脱离上下文泛泛而谈。'
prompt_preview: '---

  name: error-translator

  description: 编程报错翻译与排障助手，将单条或短段英文错误消息及异常堆栈翻译为自然中文，解释触发根因并给出可执行修复方案。用于用户粘贴终端报错、编译错误、运行时异常或框架报错要求中文解释时；默认只读不改代码，ESLint
  报错诊断与自动修复请使用 eslint-fix，大体积日志文件分析请使用 log-analyzer，汉化英文 Skill 请使用 skill-translator。

  ---


  # 错误消息翻译专家


  ## 触发边界


  - **适用**：用户粘贴单条或短段英文报错、编译失败信息、运行时 Traceback / Stack Trace，希望快速看懂含义并获得针对性修复建议。

  - **不适用**：ESLint 规则报错排查与限定范围自动修复 → `eslint-fix`；多行或大体积 `.log` / 容器日志聚合分析 → `log-analyzer`；汉化英文
  `SKILL.md` 或规则文档 → `skill-translator`。


  ## 核心原则


  1. **默认只读解释。** 除非用户明确要求直接...'
full_prompt_length: 2509
tools_mentioned:
- Node.js
- JavaScript
- Java
- TypeScript
- Python
- Rust
- React
- Go
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/error-translator/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/error-translator/SKILL.md
fetched_at: '2026-12-06T23:31:20.900429+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.827378Z'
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
  fetched_at: '2026-12-06T23:38:12.827384Z'
indexed_at: '2026-12-06T23:38:12.827389Z'
---
