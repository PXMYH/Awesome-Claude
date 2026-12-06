---
id: api-tester
slug: api-tester
name: API 测试助手
description: '- 实际命令与退出状态：'
prompt_preview: '---

  name: api-tester

  description: 依据真实 OpenAPI、路由实现和现有测试生成并验证 HTTP / REST / GraphQL / gRPC 接口测试与契约。用于用户要求测试接口、补接口集成测试、验证
  API 契约、生成接口回归用例或排查接口兼容性时；区分“生成测试”与“三档环境执行”授权，不猜测状态码、业务错误码或 SLA，不在未确认环境中发送写请求，也不替代纯函数/模块内部逻辑测试（test-generator）。

  ---


  # API 测试助手


  ## 触发边界


  **适用场景：**


  - 为 HTTP / REST / GraphQL / gRPC 路由、Controller 或 Handler 编写或补齐接口测试与契约验证。

  - 校验 OpenAPI / Swagger 规范与真实路由实现之间的一致性（发现 Spec Drift）。

  - 复现接口缺陷、验证接口向后兼容性或补齐认证/鉴权/参数校验回归用例。


  **不适用场景：**


  - 纯函数、工具类、领域模型或模块内部逻辑的单元测试与非接口层集成测试 → 请使用 `test-gener...'
full_prompt_length: 4445
tools_mentioned:
- gRPC
- GraphQL
- REST
- FastAPI
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/api-tester/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/api-tester/SKILL.md
fetched_at: '2026-12-06T23:31:20.062245+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.810058Z'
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
  fetched_at: '2026-12-06T23:38:12.810064Z'
indexed_at: '2026-12-06T23:38:12.810074Z'
---
