---
id: c-contacts
slug: c-contacts
name: Contacts — Address Book
description: '- Always search by partial name (uses `contains`) to be flexible'
prompt_preview: "---\nname: c-contacts\ndescription: macOS Contacts — search, list,\
  \ and look up contact details via AppleScript.\ntags: [contacts, address-book, people,\
  \ phone]\n---\n\n# Contacts — Address Book\n\nAccess macOS Contacts app via AppleScript.\
  \ No CLI tool needed.\n\n## Commands\n\n```bash\n# Search for a contact by name\n\
  osascript -e 'tell application \"Contacts\"\n  set results to (every person whose\
  \ name contains \"John\")\n  set output to \"\"\n  repeat with p in results\n  \
  \  set output to output & name of p & linefeed..."
full_prompt_length: 1864
tools_mentioned: []
category: community
category_display: Community
source_repo: daxaur/openpaw
source_path: skills/c-contacts/SKILL.md
source_url: https://github.com/daxaur/openpaw/blob/main/skills/c-contacts/SKILL.md
fetched_at: '2026-12-06T23:29:39.871624+00:00'
evaluation:
  model: default
  evaluated_at: '2026-12-06T23:38:11.226710Z'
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
  fetched_at: '2026-12-06T23:38:11.226716Z'
indexed_at: '2026-12-06T23:38:11.226721Z'
---
