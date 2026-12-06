---
id: log-analyzer
slug: log-analyzer
name: 📋 log-analyzer — 日志分析助手
description: '- 报告中的示例日志行必须先脱敏凭据、Authorization Header、Cookie 及用户个人隐私字段。'
prompt_preview: '---

  name: log-analyzer

  description: 应用与系统日志文件分析助手，解析多行或大体积日志、聚类高频异常、统计状态码与延迟分布并定位故障根因。用于用户要求分析 .log 文件、排查线上/测试环境故障日志或汇总异常趋势时；默认只读并脱敏敏感信息，访问生产容器/云日志服务前必须取得明确授权，单条英文报错翻译请使用
  error-translator。

  ---


  # 📋 log-analyzer — 日志分析助手


  ## 触发边界


  - **适用**：解析本地 `.log` / `.txt` / JSON 日志流、按时间窗筛选聚合错误模式、关联部署/流量波动并定位根因。

  - **不适用**：单条或短段英文异常消息的翻译与代码语法排障 → 请使用 `error-translator`。


  ## 核心原则


  1. **大文件先采样，禁止整文件直接载入。** 读取日志前先检查文件体积与行数；超过数 MB 的日志必须按时间窗、关键字或尾部（tail）分块流式筛选，避免撑爆上下文或导致内存溢出。

  2. **远程与生产日志访问门禁。** 默认仅分析用户已提供的本地日志文件或日...'
full_prompt_length: 2246
tools_mentioned:
- Node.js
- Docker
- FastAPI
- AWS
- Django
- Kubernetes
- Go
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/log-analyzer/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/log-analyzer/SKILL.md
fetched_at: '2026-12-06T23:31:21.561615+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.841770Z'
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
  fetched_at: '2026-12-06T23:38:12.841776Z'
indexed_at: '2026-12-06T23:38:12.841782Z'
---
