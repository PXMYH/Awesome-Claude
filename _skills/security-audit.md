---
id: security-audit
slug: security-audit
name: 源码安全审计助手
description: '- 发现疑似泄露的真实密钥时，明确提醒用户立即撤销并轮换凭据，而非仅删除代码行。'
prompt_preview: '---

  name: security-audit

  description: 源码级代码安全审计助手，按威胁面只读排查注入、越权、硬编码密钥、XSS、SSRF 与敏感信息泄露并输出可验证的中文修复方案。用于用户要求对源码做安全审查、漏洞排查或上线前安全加固时；默认只读不改代码、不回显真实密钥原文，第三方依赖
  CVE 与 lockfile 审计请使用 dep-auditor。

  ---


  # 源码安全审计助手


  ## 触发边界


  **适用场景：**


  - 对指定目录、模块、接口或代码变更进行源码级静态安全审计。

  - 排查硬编码密钥、注入漏洞、鉴权越权、反序列化、XSS/CSRF/SSRF 与敏感日志泄露。


  **不适用场景：**


  - `package.json` / `lockfile` / `requirements.txt` / `go.mod` / `Cargo.lock` 等第三方依赖
  CVE 漏洞与许可证核验 → 请使用 `dep-auditor`（严禁在本技能中凭版本号猜测 CVE）。

  - 常规功能 Bug 与代码风格审查 → 请使用 `zh-code-reviewer`。

  -...'
full_prompt_length: 2463
tools_mentioned:
- go
- WebSocket
- Java
category: community
category_display: Community
source_repo: laolaoshiren/claude-code-skills-zh
source_path: skills/security-audit/SKILL.md
source_url: https://github.com/laolaoshiren/claude-code-skills-zh/blob/main/skills/security-audit/SKILL.md
fetched_at: '2026-12-06T23:31:21.971020+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:12.850398Z'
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
  fetched_at: '2026-12-06T23:38:12.850404Z'
indexed_at: '2026-12-06T23:38:12.850409Z'
---
