---
id: gh-star-region-breakdown
slug: gh-star-region-breakdown
name: Gh Star Region Breakdown
description: Claude skill for Gh Star Region Breakdown
prompt_preview: '---

  description: Fetch stargazer locations, classify regions, and generate a region
  breakdown chart

  argument-hint: <owner/repo>

  ---


  Generate a region breakdown chart for: $ARGUMENTS


  ## Steps


  ### 1. Fetch stargazer data


  Run the CLI to fetch all stargazers with locations (this caches the data):


  ```

  npx gh-star-region <owner/repo> --no-open

  ```


  This will paginate through all stargazers via the GitHub GraphQL API and cache the
  results.


  ### 2. Find unclassified locations


  Run the unclassified...'
full_prompt_length: 1771
tools_mentioned:
- GraphQL
category: community
category_display: Community
source_repo: ykdojo/gh-star-history
source_path: skills/gh-star-region-breakdown/SKILL.md
source_url: https://github.com/ykdojo/gh-star-history/blob/main/skills/gh-star-region-breakdown/SKILL.md
fetched_at: '2026-12-06T23:37:15.189822+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:18.536754Z'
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
  fetched_at: '2026-12-06T23:38:18.536760Z'
indexed_at: '2026-12-06T23:38:18.536770Z'
---
