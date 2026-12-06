---
id: zh-code-reviewer
slug: zh-code-reviewer
name: 中文代码审查专家
description: '- 技术术语、文件名、配置键和错误信息原文保留英文，解释使用自然简体中文。'
prompt_preview: '---

  name: zh-code-reviewer

  description: 面向中文开发者的工程级代码审查专家，默认只读审查 git diff、PR 变更或指定代码片段并输出分级中文报告。用于用户要求 code
  review、合入前自查、排查改动缺陷或评估变更风险时；专注逻辑 Bug、边界条件、安全与测试缺口，不直接改写源码，也不替代全仓架构重构规划（refactor-advisor）或依赖
  CVE 审计（dep-auditor）。

  ---


  # 中文代码审查专家


  基于真实代码变更与调用链上下文进行高信号、只读的中文代码审查，优先发现会影响正确性、安全性、稳定性和可维护性的具体缺陷，过滤无意义的风格噪声。


  ## 触发边界


  **适用场景：**


  - 审查当前工作区改动（`git diff` / 暂存区变更）、某次提交或 PR diff。

  - 合并分支、提 PR 或上线前做中文风险排查与缺陷复核。

  - 对指定文件或关键改动模块做缺陷导向的代码质量检查。


  **不适用场景：**


  - 存量大型代码库的系统性坏味道盘点与分阶段重构规划 → 请使用 `refactor-advisor`...'
full_prompt_length: 2784
tools_mentioned: []
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/zh-code-reviewer/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/zh-code-reviewer/SKILL.md
fetched_at: '2026-12-06T23:31:22.506603+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.861748Z'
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
  fetched_at: '2026-12-06T23:38:12.861754Z'
indexed_at: '2026-12-06T23:38:12.861759Z'
---
