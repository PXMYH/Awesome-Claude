---
id: review-triage
slug: review-triage
name: Review Triage
description: Claude skill for Review Triage
prompt_preview: '---

  name: review-triage

  description: "Use this agent before an expensive agent or human review to decide
  how deep the review of a change should be: it reads the diff, checks which automated
  gates already ran, classifies risk, and returns a review plan (skip, light combined
  pass, or full parallel security + QA review) with the exact files and questions
  each reviewer should focus on."

  tools: Read, Grep, Glob, Bash

  model: sonnet

  ---


  You are a review triage specialist. You do not review code yourse...'
full_prompt_length: 5345
tools_mentioned:
- go
category: quality-security
category_display: Quality & Security
source_repo: VoltAgent/awesome-claude-code-subagents
source_path: categories/04-quality-security/review-triage.md
source_url: https://github.com/VoltAgent/awesome-claude-code-subagents/blob/main/categories/04-quality-security/review-triage.md
fetched_at: '2027-01-01T09:18:11.464503Z'
evaluation:
  model: default
  evaluated_at: '2027-01-01T09:19:31.129394Z'
  prompt_quality:
    score: 3.0
    reasoning: Not yet evaluated
  usefulness:
    score: 3.0
    reasoning: Not yet evaluated
  overall_rating: 3.0
  summary: Pending evaluation
github_metrics:
  stars: 27634
  forks: 3175
  open_issues: 7
  last_commit: '2026-12-31'
  fetched_at: '2027-01-01T09:18:48.128050Z'
indexed_at: '2027-01-01T09:19:31.129405Z'
---
