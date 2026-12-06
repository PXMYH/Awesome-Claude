---
id: pre-send-qa
slug: pre-send-qa
name: Pre-Send QA
description: Use `create_ticket` when the workspace has it (Cloud) and `create_finding`
  otherwise (Solo).
prompt_preview: "---\nname: pre-send-qa\ndescription: Pre-flight QA for an email campaign\
  \ — merge tags, broken links, spam triggers, compliance, mobile rendering — before\
  \ you hit send\nversion: \"1.1.2\"\nauthor: Cogny AI\nrequires: cogny-mcp\nplatforms:\
  \ [klaviyo, mailchimp, rule, get-a-newsletter, brevo, mailerlite, salesforce-marketing-cloud,\
  \ braze]\nuser-invocable: true\nargument-hint: \"[campaign ID | paste HTML]\"\n\
  allowed-tools:\n  # Cogny Cloud (aggregated) namespace\n  - mcp__cogny__refresh_mcp_discovery\n\
  \  - mcp__cogny..."
full_prompt_length: 20674
tools_mentioned:
- go
- rest
- JavaScript
category: community
category_display: Community
source_repo: cognyai/claude-code-marketing-skills
source_path: skills/pre-send-qa/SKILL.md
source_url: https://github.com/cognyai/claude-code-marketing-skills/blob/main/skills/pre-send-qa/SKILL.md
fetched_at: '2026-12-06T23:29:20.789398+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:10.921589Z'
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
  fetched_at: '2026-12-06T23:38:10.921595Z'
indexed_at: '2026-12-06T23:38:10.921601Z'
---
