---
id: code-review-gate-zh
slug: code-review-gate-zh
name: 代码审查
description: '- **验收**：提供了验收标准时，在最终结论前逐条勾验；没有则跳过并说明。'
prompt_preview: "---\nname: code-review-gate-zh\ndescription: 写完代码、提交前或合并 PR 时使用；用户说“帮我\
  \ review”“提交前检查一下”“看看这次改动”“PR review”，或要求严格审查/合入门禁时也使用。\n---\n\n# 代码审查\n\n> 检查代码缺陷、测试质量和变更影响，并确认已发现的问题是否闭环。\n\
  \n## 资源与执行位置\n\n- `references/`、`scripts/`、`assets/` 均相对本次读取的 `SKILL.md` 所在目录。\n\
  - shell 命令从**被审项目根目录**执行；`docs/work/`、代码路径与项目规则均属于被审项目。\n- 下文的 `CODE_REVIEW_SKILL_DIR`\
  \ 指 skill 安装目录的绝对路径。每次 shell 调用都设置它，\n  或直接用实际绝对路径替换；不要假定不同 shell 调用会保留变量。\n- 脚本需要\
  \ Bash 3.2+、Git、awk、grep、sed 等基础命令。通过 `bash` 调用，无需依赖可执行位。\n- 报告解析需要 Python 3.9+\
  \ 和 PyYAML；默认调..."
full_prompt_length: 7147
tools_mentioned:
- python
- Python
category: community
category_display: Community
source_repo: kyy-logs/code-review-skill
source_path: skills/code-review-gate-zh/SKILL.md
source_url: https://github.com/kyy-logs/code-review-skill/blob/main/skills/code-review-gate-zh/SKILL.md
fetched_at: '2026-12-06T23:31:18.108983+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.798313Z'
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
  fetched_at: '2026-12-06T23:38:12.798319Z'
indexed_at: '2026-12-06T23:38:12.798325Z'
---
