---
id: query
slug: query
name: 0xArchive API Skill
description: Claude skill for 0xArchive API Skill
prompt_preview: "---\r\nname: 0xarchive\r\nversion: 1.23.1\r\ndescription: >\r\n \
  \ Query historical and real-time crypto market data from 0xArchive across two venues:\
  \ Hyperliquid and Lighter.\r\n  Lighter has two deployments: mainnet at /v1/lighter\
  \ and Robinhood Chain at /v1/rh-lighter (USDG-quoted, e.g. BTC, AAPL-USDG).\r\n\
  \  Hyperliquid includes HIP-3 builder perps (/v1/hyperliquid/hip3), HIP-4 outcome\
  \ markets (/v1/hyperliquid/hip4), and Spot (/v1/hyperliquid/spot, e.g. HYPE-USDC).\r\
  \n  Covers orderbooks, trades, candles, fun..."
full_prompt_length: 109754
tools_mentioned:
- REST
- WebSocket
- go
category: community
category_display: Community
source_repo: 0xArchiveIO/0xarchive-quant
source_path: skills/query/SKILL.md
source_url: https://github.com/0xArchiveIO/0xarchive-quant/blob/main/skills/query/SKILL.md
fetched_at: '2026-12-20T07:34:51.043045+00:00'
evaluation:
  model: xiaomi/mimo-v2-flash:free
  evaluated_at: '2026-12-20T07:46:08.997246Z'
  prompt_quality:
    score: 3.0
    reasoning: 'Evaluation error: 401 Client Error: Unauthorized for url: https://openrouter.ai/api/v1/chat/completions'
  usefulness:
    score: 3.0
    reasoning: 'Evaluation error: 401 Client Error: Unauthorized for url: https://openrouter.ai/api/v1/chat/completions'
  overall_rating: 3.0
  summary: Evaluation failed
  tags_suggested: []
github_metrics:
  stars: 0
  forks: 0
  open_issues: 0
  last_commit: null
  fetched_at: '2026-12-20T07:46:33.706628Z'
indexed_at: '2026-12-20T07:46:33.706633Z'
---
