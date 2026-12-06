---
id: skill-translator
slug: skill-translator
name: 英文 Skill 本地化与安全预检器
description: '- 绝不替用户自动执行被审查 Skill 中携带的 shell 命令、安装脚本或外部网络请求。'
prompt_preview: '---

  name: skill-translator

  description: 将英文 SKILL.md、AGENTS.md、CLAUDE.md 或命令模板本地化为自然的简体中文版本，同时保留原有工作流契约、技术术语与代码结构。用于用户要求汉化第三方英文
  Skill、补充中文触发词与中文输出约定、或预检外部技能在 Windows/跨工具环境下的兼容性与安全风险时；不改写 frontmatter 键名、命令参数与代码逻辑，覆盖原文件前必须取得确认。

  ---


  # 英文 Skill 本地化与安全预检器


  把社区高星英文 `SKILL.md`、`AGENTS.md`、`CLAUDE.md` 或 slash command 模板无损转换为「中文触发稳、中文输出自然、技术契约零失真、附带安全与
  Windows 体检」的本地可用版本。


  ## 触发边界


  **适用场景：**


  - 「帮我把这个英文 SKILL.md 汉化成中文版，保留原来的格式和命令」

  - 「给这个第三方英文 Skill 加上中文触发词，让它用中文提问也能触发并用中文回复」

  - 「安装这个外部英文 Skill 前，顺便检查有没有危...'
full_prompt_length: 3774
tools_mentioned:
- aws
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/skill-translator/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/skill-translator/SKILL.md
fetched_at: '2026-12-06T23:31:22.247966+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.856010Z'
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
  fetched_at: '2026-12-06T23:38:12.856015Z'
indexed_at: '2026-12-06T23:38:12.856021Z'
---
