---
id: dep-auditor
slug: dep-auditor
name: 依赖安全审计
description: '- 不输出或上传 Token、私有 registry 凭据、内部包源码和完整环境变量。'
prompt_preview: '---

  name: dep-auditor

  description: 审计 Node.js、Python、Go、Rust、JVM、Ruby 项目的依赖漏洞、版本健康度与许可证事实；当用户要求检查 package.json、lockfile、requirements、go.mod、Cargo.toml、pom.xml、Gemfile.lock，或生成不改依赖的中文审计报告时使用

  ---


  # 依赖安全审计


  ## 核心原则


  - 默认只读。用户只要求“检查、审计、报告”时，不修改 manifest、lockfile、源码、CI 或外部服务。

  - 以实际解析版本和可追溯 advisory 为证据。不要凭包名、版本年龄或记忆猜测 CVE、修复版本、可达性与许可证。

  - 优先使用项目锁定的包管理器和已有审计命令。不要为完成审计而裸跑 `npx`，也不要擅自执行 `pip install`、`go install`、`cargo
  install` 等下载命令。

  - 把“发现问题”“建议修复”“执行修改”分开。任何会改依赖或 lockfile 的动作都需要用户明确授权。

  - 许可证部分只陈述事实、...'
full_prompt_length: 3578
tools_mentioned:
- Node.js
- Ruby
- python
- Python
- go
- Rust
- Go
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/dep-auditor/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/dep-auditor/SKILL.md
fetched_at: '2026-12-06T23:31:20.501451+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.818710Z'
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
  fetched_at: '2026-12-06T23:38:12.818716Z'
indexed_at: '2026-12-06T23:38:12.818722Z'
---
