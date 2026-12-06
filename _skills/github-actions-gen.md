---
id: github-actions-gen
slug: github-actions-gen
name: GitHub Actions CI/CD 生成器
description: '- [ ] 命令、运行时和 lockfile 来自真实项目证据'
prompt_preview: '---

  name: github-actions-gen

  description: 分析真实项目并生成或修订安全、可验证的 GitHub Actions workflow；当用户要求创建 CI、测试矩阵、构建、Release、部署、缓存、Secrets、OIDC、PR
  自动化或排查 workflow 配置时使用

  ---


  # GitHub Actions CI/CD 生成器


  ## 核心原则


  - 先读项目，再生成 workflow。不要凭项目名猜测运行时、包管理器、测试命令或部署目标。

  - 默认只生成只读 CI。Release、部署、推送镜像、写回仓库和调用外部 webhook 必须先确认目标、凭据、环境保护与回滚方式。

  - 将不可信 PR 代码与 Secrets、写权限、自托管 Runner 隔离。不要为方便而改用 `pull_request_target` 执行 PR 代码。

  - 把所有 Action 固定到核验过的完整 40 位 commit SHA，并在旁边保留版本注释。不要使用 `@main`、`@master`、`@latest`
  或可移动的 `@vN` tag。

  - 为...'
full_prompt_length: 4254
tools_mentioned:
- go
- Rust
- Go
- Node.js
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/github-actions-gen/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/github-actions-gen/SKILL.md
fetched_at: '2026-12-06T23:31:21.309357+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.835920Z'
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
  fetched_at: '2026-12-06T23:38:12.835926Z'
indexed_at: '2026-12-06T23:38:12.835931Z'
---
