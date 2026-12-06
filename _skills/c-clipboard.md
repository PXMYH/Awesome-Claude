---
id: c-clipboard
slug: c-clipboard
name: Clipboard — Copy & Paste
description: '- When the user says "copy this" or "put this in my clipboard", use
  `pbcopy`'
prompt_preview: '---

  name: c-clipboard

  description: System clipboard — copy, paste, transform content between clipboard
  and files.

  tags: [clipboard, copy, paste, pbcopy, pbpaste]

  ---


  # Clipboard — Copy & Paste


  Read from and write to the system clipboard. Built into macOS, no install needed.


  ## Commands


  ```bash

  # Read clipboard contents

  pbpaste


  # Copy text to clipboard

  echo "hello world" | pbcopy


  # Copy file contents to clipboard

  pbcopy < /path/to/file.txt


  # Save clipboard to file

  pbpaste > /path/to/output...'
full_prompt_length: 1414
tools_mentioned: []
category: community
category_display: Community
source_repo: daxaur/openpaw
source_path: skills/c-clipboard/SKILL.md
source_url: https://github.com/daxaur/openpaw/blob/main/skills/c-clipboard/SKILL.md
fetched_at: '2026-12-06T23:29:39.712133+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:11.223746Z'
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
  fetched_at: '2026-12-06T23:38:11.223752Z'
indexed_at: '2026-12-06T23:38:11.223757Z'
---
