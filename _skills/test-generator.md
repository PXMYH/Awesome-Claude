---
id: test-generator
slug: test-generator
name: 测试生成器
description: '- 实际命令与退出状态：'
prompt_preview: '---

  name: test-generator

  description: 依据真实代码契约生成并验证函数、类与模块级单元测试或非 HTTP 服务层集成测试。用于用户要求为内部模块、纯逻辑、数据层或代码缺陷补测试、提高覆盖率、生成回归用例时；先读取现有测试与调用方，不猜测空值、异常或超时行为，不自动安装框架或访问生产依赖。HTTP/REST/GraphQL/gRPC
  路由与外部 API 契约验证优先使用 api-tester。

  ---


  # 测试生成器


  > 边界提示：本技能聚焦函数、类、领域逻辑与模块间协作的单元/集成测试；涉及 HTTP / REST / GraphQL / gRPC 路由、OpenAPI 契约与接口请求验证时，请交由
  `api-tester`。


  ## 工作流程


  ### 1. 读取真实契约


  检查目标代码及其：


  - 类型定义、公开文档、调用方和错误处理路径。

  - 现有测试、fixture、测试配置、依赖清单和项目测试命令。

  - 输入输出、副作用、状态变化、并发语义和系统边界。

  - 适用的仓库规则、Git 状态及本轮允许修改的范围。


  区分“代码当前行为”和“产...'
full_prompt_length: 1710
tools_mentioned:
- gRPC
- GraphQL
- REST
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/test-generator/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/test-generator/SKILL.md
fetched_at: '2026-12-06T23:31:22.365600+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.858847Z'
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
  fetched_at: '2026-12-06T23:38:12.858852Z'
indexed_at: '2026-12-06T23:38:12.858857Z'
---
