---
id: plagiarism-checker
slug: plagiarism-checker
name: Plagiarism Checker
description: '```'
prompt_preview: "---\nname: plagiarism-checker\ndescription: Scans lyrics for phrases\
  \ that may match existing songs using web search and LLM knowledge. Use before release\
  \ to check for unintentional borrowing.\nargument-hint: <album-name> [track-slug]\n\
  model: sonnet\neffort: high\nallowed-tools:\n  - Read\n  - Glob\n  - Grep\n  - WebSearch\n\
  \  - WebFetch\n  - bitwize-music-mcp\n---\n\n## Your Task\n\n**Target**: $ARGUMENTS\n\
  \n1. Get lyrics for the specified track(s)\n2. Extract distinctive phrases using\
  \ MCP tool\n3. Web search top phr..."
full_prompt_length: 5678
tools_mentioned: []
category: community
category_display: Community
source_repo: bitwize-music-studio/claude-ai-music-skills
source_path: skills/plagiarism-checker/SKILL.md
source_url: https://github.com/bitwize-music-studio/claude-ai-music-skills/blob/main/skills/plagiarism-checker/SKILL.md
fetched_at: '2026-12-06T23:28:32.298002+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:10.095397Z'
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
  fetched_at: '2026-12-06T23:38:10.095404Z'
indexed_at: '2026-12-06T23:38:10.095410Z'
---
