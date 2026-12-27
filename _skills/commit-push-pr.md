---
id: commit-push-pr
slug: commit-push-pr
name: Commit, Push, and Open PR
description: Do all of the above in a single message using multiple tool calls. Return
  the PR URL when done.
prompt_preview: '---

  name: commit-push-pr

  description: Create a branch, commit, push, and open or update a pull request with
  a summary and test plan. Use when the user types /commit-push-pr or asks to ship
  the current work as a PR.

  disable-model-invocation: true

  allowed-tools: Bash(git checkout -b *) Bash(git add *) Bash(git status *) Bash(git
  commit *) Bash(git push -u origin HEAD) Bash(git diff *) Bash(git branch *) Bash(git
  log *) Bash(gh pr create *) Bash(gh pr edit *) Bash(gh pr view *)

  ---


  # Commit, Push,...'
full_prompt_length: 2862
tools_mentioned: []
category: community
category_display: Community
source_repo: sneg55/agent-starter
source_path: skills/commit-push-pr/SKILL.md
source_url: https://github.com/sneg55/agent-starter/blob/main/skills/commit-push-pr/SKILL.md
fetched_at: '2026-12-27T08:31:37.627203+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-27T08:34:24.503963Z'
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
  fetched_at: '2026-12-27T08:34:24.503968Z'
indexed_at: '2026-12-27T08:34:24.503973Z'
---
