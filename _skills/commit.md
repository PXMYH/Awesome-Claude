---
id: commit
slug: commit
name: Git Commit
description: Stage and create the commit in a single message. Do not do anything else.
prompt_preview: "---\nname: commit\ndescription: Create a single well-crafted git\
  \ commit from current changes. Analyzes diff, follows repo's commit style, and writes\
  \ a concise \"why not what\" message.\nuser_invocable: true\nallowed-tools:\n  -\
  \ Bash(git add:*)\n  - Bash(git status:*)\n  - Bash(git commit:*)\n---\n\n# Git\
  \ Commit\n\n## Context\n\nGather this context before committing:\n- Current git\
  \ status: `git status`\n- Current git diff (staged and unstaged): `git diff HEAD`\n\
  - Current branch: `git branch --show-current`\n- Recent..."
full_prompt_length: 2002
tools_mentioned: []
category: community
category_display: Community
source_repo: sneg55/agent-starter
source_path: skills/commit/SKILL.md
source_url: https://github.com/sneg55/agent-starter/blob/main/skills/commit/SKILL.md
fetched_at: '2026-12-06T23:35:50.598944+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:17.506484Z'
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
  fetched_at: '2026-12-06T23:38:17.506490Z'
indexed_at: '2026-12-06T23:38:17.506496Z'
---
