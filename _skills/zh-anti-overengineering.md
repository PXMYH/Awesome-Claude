---
id: zh-anti-overengineering
slug: zh-anti-overengineering
name: 中文防过度工程与最小改动编码纪律（zh-anti-overengineering）
description: '- 会修改数据库 Schema、CI 配置、Git 历史或外部服务的操作，依然必须先说明影响与回滚方案，经用户确认后再执行。'
prompt_preview: '---

  name: zh-anti-overengineering

  description: 中文防过度工程与最小改动编码纪律：动手前先读真实代码并亮出关键假设，拒绝为假想未来需求提前抽象，严格守住最小 Diff 边界不顺手改无关代码，并以可复现命令闭环验收。当用户要求「最小改动实现」「防过度工程」「别乱重构无关代码」「先确认假设再动手」或希望约束编码
  Agent 过度设计时激活。

  ---


  # 中文防过度工程与最小改动编码纪律（zh-anti-overengineering）


  用于约束编码 Agent 在写功能、修 Bug 和局部重构时的四类常见失控行为：**不问清歧义就猜着写、为不存在的未来需求堆砌抽象层、顺手改动无关文件弄脏 Diff、没跑验证就口头宣称完成**。


  ## 触发条件与豁免


  ### 何时激活

  - 用户明确要求：`按最小改动实现`、`防过度工程`、`不要重构无关代码`、`先亮假设再写代码`、`控制 diff 范围`。

  - 在现有生产仓库中做精准修 Bug、小步功能迭代、安全补丁或 PR 修改，需要高可读、易 Review、低回归风险的改动。


  ### 何时豁免

  -...'
full_prompt_length: 2592
tools_mentioned: []
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/zh-anti-overengineering/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/zh-anti-overengineering/SKILL.md
fetched_at: '2026-12-27T08:23:02.319880+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-27T08:34:22.322698Z'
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
  fetched_at: '2026-12-27T08:34:22.322703Z'
indexed_at: '2026-12-27T08:34:22.322708Z'
---
