---
id: commit-push-pr
slug: commit-push-pr
name: Commit, Push, and Open PR
description: Do all of the above in a single message using multiple tool calls. Return
  the PR URL when done.
prompt_preview: "---\nname: commit-push-pr\ndescription: Full git workflow - creates\
  \ branch, commits, pushes, and creates or updates a PR with summary and test plan.\n\
  user_invocable: true\nallowed-tools:\n  - Bash(git checkout --branch:*)\n  - Bash(git\
  \ checkout -b:*)\n  - Bash(git add:*)\n  - Bash(git status:*)\n  - Bash(git push:*)\n\
  \  - Bash(git commit:*)\n  - Bash(gh pr create:*)\n  - Bash(gh pr edit:*)\n  - Bash(gh\
  \ pr view:*)\n  - Bash(gh pr merge:*)\n---\n\n# Commit, Push, and Open PR\n\n##\
  \ Context\n\nGather this context first:..."
full_prompt_length: 2652
tools_mentioned: []
category: community
category_display: Community
source_repo: sneg55/agent-starter
source_path: skills/commit-push-pr/SKILL.md
source_url: https://github.com/sneg55/agent-starter/blob/main/skills/commit-push-pr/SKILL.md
fetched_at: '2026-12-06T23:35:50.462965+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:17.503506Z'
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
  fetched_at: '2026-12-06T23:38:17.503512Z'
indexed_at: '2026-12-06T23:38:17.503517Z'
---
