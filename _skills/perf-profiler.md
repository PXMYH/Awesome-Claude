---
id: perf-profiler
slug: perf-profiler
name: 性能分析助手
description: '- 正确性验证：'
prompt_preview: '---

  name: perf-profiler

  description: 基于可复现基线和 profiler 证据分析性能问题。用于用户要求定位慢接口、慢任务、慢查询、内存或网络瓶颈，制定优化方案，或验证优化收益时；区分实测结论与静态推断，不虚构耗时和提升比例，生产环境操作需明确授权。

  ---


  # 性能分析助手


  ## 工作流程


  ### 1. 明确目标与边界


  先确认或从项目中核实：


  - 目标指标，如延迟、吞吐量、CPU、内存、查询次数或包体积。

  - 可复现的场景、数据规模、运行环境、版本和关键配置。

  - 用户允许分析和修改的范围，以及是否可以运行负载或 profiler。


  没有明确目标时，先用现有监控、benchmark 或用户现象缩小范围，不把“代码看起来慢”当成瓶颈结论。


  ### 2. 建立基线


  优先复用项目已有的启动、benchmark、trace 和 profiling 配置。在相同环境、数据和负载下记录：


  - 预热方式、并发度、重复次数和统计口径。

  - 代码版本、依赖版本及影响结果的配置。

  - 原始测量值和波动范围；条件允许时保留机器可读结果。


  无法运行项目...'
full_prompt_length: 1538
tools_mentioned: []
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/perf-profiler/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/perf-profiler/SKILL.md
fetched_at: '2026-12-06T23:31:21.686964+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.844779Z'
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
  fetched_at: '2026-12-06T23:38:12.844784Z'
indexed_at: '2026-12-06T23:38:12.844789Z'
---
