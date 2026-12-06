---
id: half-clone
slug: half-clone
name: Half Clone
description: Claude skill for Half Clone
prompt_preview: '---

  name: half-clone

  description: Clone the later half of the current conversation, discarding earlier
  context to reduce token usage while preserving recent work.

  ---


  Clone the later half of the current conversation, discarding earlier context to
  reduce token usage while preserving recent work.


  Steps:

  1. Get the current session ID and project path: `tail -1 ~/.claude/history.jsonl
  | jq -r ''[.sessionId, .project] | @tsv''`

  2. Find half-clone-conversation.sh with bash: `find ~/.claude -name "half...'
full_prompt_length: 1486
tools_mentioned: []
category: community
category_display: Community
source_repo: ykdojo/claude-code-tips
source_path: skills/half-clone/SKILL.md
source_url: https://github.com/ykdojo/claude-code-tips/blob/main/skills/half-clone/SKILL.md
fetched_at: '2026-12-06T23:37:13.308241+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:18.512250Z'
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
  fetched_at: '2026-12-06T23:38:18.512256Z'
indexed_at: '2026-12-06T23:38:18.512262Z'
---
