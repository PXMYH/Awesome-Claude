---
id: quarter-clone
slug: quarter-clone
name: Quarter Clone
description: Claude skill for Quarter Clone
prompt_preview: '---

  name: quarter-clone

  description: Clone the last quarter of the current conversation, discarding earlier
  context to reduce token usage while preserving recent work.

  ---


  Clone the last quarter of the current conversation, discarding earlier context to
  reduce token usage while preserving recent work.


  Steps:

  1. Get the current session ID and project path: `tail -1 ~/.claude/history.jsonl
  | jq -r ''[.sessionId, .project] | @tsv''`

  2. Find half-clone-conversation.sh with bash: `find ~/.claude -nam...'
full_prompt_length: 1602
tools_mentioned: []
category: community
category_display: Community
source_repo: ykdojo/claude-code-tips
source_path: skills/quarter-clone/SKILL.md
source_url: https://github.com/ykdojo/claude-code-tips/blob/main/skills/quarter-clone/SKILL.md
fetched_at: '2026-12-06T23:37:13.910023+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:18.524541Z'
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
  fetched_at: '2026-12-06T23:38:18.524547Z'
indexed_at: '2026-12-06T23:38:18.524553Z'
---
