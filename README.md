# iafri-x402-mcp

[![hpower2/iafri-x402-mcp MCP server](https://glama.ai/mcp/servers/hpower2/iafri-x402-mcp/badges/score.svg)](https://glama.ai/mcp/servers/hpower2/iafri-x402-mcp)

Zero-dependency Python 3.9+ `stdio`-to-Streamable-HTTP MCP bridge to **128 live pay-per-call APIs & MCP tools** (including keyless OpenAI-compatible `/v1/chat/completions`, live web-search answers, Polymarket smart-money whale scan, deep multi-file code review, and AI image generation) with **dual-chain USDC settlement (Base mainnet + Solana mainnet)** and **dual-protocol payment support (x402 v2 + MPP)** at `https://x402.iafri.com/mcp`.

No npm, no PyPI packages, no API keys or accounts required—pay per call ($0.001–$0.05 USDC) with **x402 v2** or **MPP (Machine Payments Protocol)** on **Base** (`eip155:8453`) or **Solana** (`solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp`), **or subscribe with a credit card via Polar.sh** for an instant `polar_` License Key unlocking all 128 APIs + Hosted MCP.

## Credit Card / Web2 SaaS Subscriptions (Polar.sh)

Prefer a standard credit card instead of on-chain USDC? Subscribe via Polar.sh to receive an instant `polar_` License Key that works across all **128 REST endpoints** and the **Hosted Streamable HTTP MCP server** (`https://x402.iafri.com/mcp`):

| Plan | Price | Checkout Link |
| --- | --- | --- |
| **Starter** | **$19/mo** | [Subscribe Starter ($19/mo) →](https://buy.polar.sh/polar_cl_JhPXw4VajSAda7xSoM664MGhMA2CPXBur1MDa4BdKui) |
| **Pro** *(Popular)* | **$49/mo** | [Subscribe Pro ($49/mo) →](https://buy.polar.sh/polar_cl_G3QAothyDXqzkNUsKz0hH5l3vdT23McGwUgso4O4BPR) |
| **Scale** | **$149/mo** | [Subscribe Scale ($149/mo) →](https://buy.polar.sh/polar_cl_PDhUSSLyS65118HYSDaA2Z9StSC1GZIip4Ynv37r8hx) |

Use your `polar_` License Key in any HTTP or MCP request via `Authorization: Bearer polar_...` (or `X-Polar-License-Key: polar_...`):

```bash
curl -s https://x402.iafri.com/x402/ofac-screen \
  -H 'Authorization: Bearer polar_YOUR_LICENSE_KEY'
```

## Agent Identity & Discovery

| Resource | Value / URL |
| --- | --- |
| **MCP Streamable HTTP** | `https://x402.iafri.com/mcp` |
| **A2A Agent Card** | `https://x402.iafri.com/.well-known/agent-card.json` |
| **ERC-8004 On-Chain Identity** | `agentId #1234345` (Base mainnet) |
| **x402 Discovery** | `https://x402.iafri.com/.well-known/x402` |
| **OpenAPI 3.1 Spec** | `https://x402.iafri.com/openapi.json` |
| **LLM Catalog (`llms.txt`)** | `https://x402.iafri.com/llms.txt` |
| **Protocols** | x402 v2 (`PAYMENT-REQUIRED` / `PAYMENT-SIGNATURE`) & MPP (`WWW-Authenticate: Payment` / `Authorization: Payment`) |
| **Settlement Networks** | Base USDC (`eip155:8453`) & Solana USDC (`solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp`) |

## Quickstart

### 1. Direct Streamable HTTP (no bridge needed)

If your MCP client natively supports Streamable HTTP transport, connect directly to:

```text
https://x402.iafri.com/mcp
```

### 2. Local Python (`stdio`, zero dependencies)

Requires Python 3.9+ (stdlib only):

```bash
python3 server.py
```

Example MCP client config (Claude Desktop, Cursor, Windsurf, etc.):

```json
{
  "mcpServers": {
    "iafri-x402": {
      "command": "python3",
      "args": ["/path/to/iafri-x402-mcp/server.py"]
    }
  }
}
```

### 3. Docker (`stdio`)

```bash
docker build -t iafri-x402-mcp .
docker run -i --rm iafri-x402-mcp
```

Example MCP client config with Docker:

```json
{
  "mcpServers": {
    "iafri-x402": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "iafri-x402-mcp"]
    }
  }
}
```

### Configuration

| Variable | Default | Description |
| --- | --- | --- |
| `X402_MCP_URL` | `https://x402.iafri.com/mcp` | Upstream Streamable HTTP MCP endpoint |
| `X402_MCP_TIMEOUT` | `30` | HTTP request timeout in seconds |

## Available Tools (128 Live Dual-Chain Base + Solana USDC / x402 v2 + MPP Tools & Endpoints)

### High-Ticket Intelligence, Search, Code Review & Image Gen (v3.3.0)
| Tool | Price (USDC) | Description |
| --- | --- | --- |
| `ai_image_gen` | $0.05 | High-res AI image generation via xAI Grok Imagine & Zhipu CogView-4 with style and aspect ratio controls |
| `live_search_answer` | $0.045 | Live multi-source web search + grounded AI synthesis with inline citations |
| `deep_code_review` | $0.035 | Deep multi-file security, architecture, and bug code review with actionable patch suggestions |
| `pm_smart_money_scan` | $0.025 | Polymarket smart-money whale position, orderbook imbalance & consensus scanner |
| `v1_chat_completions` | $0.002+ | Keyless OpenAI-compatible `/v1/chat/completions` LLM gateway settled per request in Base or Solana USDC |
| `ai_extract_json` | $0.002 | Structured JSON extraction from unstructured text or URLs against a caller-supplied schema |
| `ai_url_summarize` | $0.002 | Fetch and summarize any public URL into concise key takeaways |
| `ai_code_review` | $0.005 | Automated security, bug, and maintainability review for code snippets or diffs |
| `ai_contract_audit` | $0.005 | Smart-contract vulnerability and rug-pull heuristic audit |
| `solana_tx_status` | $0.002 | Solana transaction finality, fee, and SPL/USDC transfer receipt decoder |
| `perp_funding_arb` | $0.005 | Cross-venue perpetual funding-rate arbitrage scanner |

### Crypto, DeFi, Security & On-Chain (13)
| Tool | Price (USDC) | Description |
| --- | --- | --- |
| `hl_funding_alpha` | $0.002 | Real-time Hyperliquid 235-perp extreme funding-rate & open-interest alpha feed |
| `hl_l2_spreads` | $0.002 | Live Hyperliquid L2 orderbook best bid/ask spread & top-of-book depth across major pairs |
| `hl_breakout_signals` | $0.005 | Live 15m EMA20/EMA50 + 20-bar Donchian breakout signals across 10 liquid Hyperliquid perps |
| `dex_token_price` | $0.002 | Live cross-DEX token price, 24h volume, liquidity & FDV via DexScreener |
| `base_wallet_state` | $0.001 | Live Base mainnet wallet state: ETH/USDC balance, contract check, nonce & gas price |
| `base_swap_quote` | $0.001 | Live Base mainnet DEX swap quote via KyberSwap Aggregator (Velora Augustus v6.2 fallback) |
| `base_tx_status` | $0.002 | Multi-chain EVM transaction receipt, finality, gas/fee breakdown & ERC-20 Transfer decoder (Base, Ethereum, Arbitrum, Optimism, Polygon) |
| `solana_swap_quote` | $0.001 | Live Solana DEX swap quote & optional unsigned transaction builder via Jupiter Swap v1 |
| `tx_guard` | $0.002 | Pre-send EVM transaction safety & send-trap guard (OFAC SDN, zero/burn/token traps, bytecode & balances) with allow/warn/block verdict |
| `evm_decode_calldata` | $0.002 | Pure-Python EVM calldata ABI decoder (21 built-in DeFi/x402/ERC-8004 selectors + Sourcify 4byte + multicall decode + risk flags) |
| `x402_preflight` | $0.001 | Pre-payment x402 endpoint preflight check: probes HTTP 402 & decodes v1/v2 `PAYMENT-REQUIRED` |
| `ofac_screen` | $0.001 | Live US Treasury OFAC SDN sanctions screening for crypto wallet addresses & entity/person names |
| `prompt_injection_scan` | $0.002 | Deterministic zero-dependency LLM prompt-injection & Unicode smuggling scanner across 7 weighted signal families |

### Web, SEO & Domain Intelligence (11)
| Tool | Price (USDC) | Description |
| --- | --- | --- |
| `extract_markdown` | $0.002 | Clean token-efficient HTML-to-text/Markdown extractor for any public URL |
| `html_tables` | $0.001 | SSRF-guarded HTML `<table>` extractor for URLs or raw HTML |
| `page_seo_check` | $0.005 | Live on-page SEO audit: title, meta, H1/H2, canonical, OG tags, alt coverage & ranked fixes |
| `domain_intel` | $0.002 | Live DNS resolution, TLS certificate issuer/expiry, and HTTP header check |
| `ssl_check` | $0.001 | SSRF-guarded live TLS/SSL certificate inspector (validity, days remaining, issuer, SANs) |
| `whois_rdap` | $0.001 | Live RFC 9083 RDAP domain registration & WHOIS intelligence |
| `robots_sitemap` | $0.001 | SSRF-guarded `robots.txt` & sitemap XML/XML.GZ parser with AI crawler policy matrix |
| `company_snapshot` | $0.005 | Extract company summary, social profiles, public contact emails & tech-stack hints from a domain |
| `email_verify` | $0.002 | Live email & domain deliverability verification (RFC-5322, MX/SPF/DMARC, disposable/role checks) |
| `rss_parse` | $0.001 | SSRF-guarded RSS 2.0 / Atom 1.0 feed parser & normalizer |
| `web_search` | $0.002 | Multi-source pure-API web search (Wikipedia, Hacker News Algolia, GitHub Public Search) |

### Developer, Data & Reference Utilities (11)
| Tool | Price (USDC) | Description |
| --- | --- | --- |
| `github_repo_intel` | $0.002 | Live public GitHub repo intelligence: stars, forks, open issues, latest release, license & activity |
| `live_bounties` | $0.005 | Live aggregated, spam-filtered open USDC/SOL/GitHub developer bounties JSON feed |
| `cron_next` | $0.001 | Deterministic sub-2ms 5-field cron schedule evaluator with IANA timezone support |
| `csv_preflight` | $0.001 | Deterministic CSV pre-import validation: delimiter, header, row/column counts & type inference |
| `json_preflight` | $0.001 | Deterministic broken-JSON preflight & repair (strips code fences, JS comments, trailing commas) |
| `markdown_toc` | $0.001 | SSRF-guarded Markdown outline, nested TOC, links, fenced code blocks & reading-time stats |
| `semver_check` | $0.001 | Pure-Python SemVer 2.0 parser, comparator, constraint evaluator (`^`, `~`, `>=`, `||`), sorter & next-bump calculator |
| `ics_parse` | $0.001 | SSRF-guarded RFC 5545 iCalendar (`.ics`) parser extracting VEVENT blocks and recurrence rules |
| `fx_rate` | $0.002 | Live ECB reference foreign-exchange rate & amount conversion |
| `weather` | $0.002 | Live global weather & 3-day forecast by city via Open-Meteo |
| `geo_intel` | $0.002 | Global geocoding, reverse geocoding, postal code lookup & IANA timezone conversion |

### Expanded AI Automation, DeFi Analytics, Macro & Security Suite (v2.6.0)
| Tool | Price (USDC) | Description |
| --- | --- | --- |
| `token_security` | $0.002 | Multi-chain token rug/honeypot security scanner (EVM GoPlus + Honeypot.is + Solana RugCheck) |
| `defi_yields` | $0.002 | Live DeFiLlama yield pool scanner & protocol TVL filter |
| `polymarket_odds` | $0.002 | Live Polymarket prediction-market odds, 24h volume & liquidity scanner |
| `evm_gas_tracker` | $0.001 | Parallel 5-chain EVM gas tracker (Base, Ethereum, Arbitrum, Optimism, Polygon) |
| `ens_resolve` | $0.001 | ENS, Basenames (`.base.eth`) & reverse `0x` address resolver |
| `dex_trending` | $0.002 | Live DexScreener top boosted trending tokens enriched with price, volume & liquidity |
| `btc_mempool` | $0.001 | Live Bitcoin mempool & sat/vB fee tracker (Blockstream + mempool.space fallback) |
| `crypto_market_pulse` | $0.002 | Live Crypto Fear & Greed Index + CoinGecko global market cap & dominance pulse |
| `stablecoin_peg` | $0.002 | Live DeFiLlama USD stablecoin peg & depeg monitor (bps deviation & supply deltas) |
| `defi_hacks` | $0.002 | Live DeFiLlama crypto exploit & hack intelligence feed by chain & attack vector |
| `pkg_security` | $0.002 | Live npm & PyPI package vulnerability scanner via OSV.dev (CVE/GHSA advisories) |
| `chain_tvl` | $0.001 | Live DeFiLlama blockchain TVL leaderboard & global market share |
| `defi_fees` | $0.002 | Live DeFiLlama protocol fees & revenue leaderboard (24h/7d/30d/all-time) |
| `dex_volumes` | $0.002 | Live DeFiLlama DEX trading volume rankings (global & per-chain) |
| `evm_contract_info` | $0.002 | Live Sourcify v2 EVM smart contract verifier, proxy implementation & ABI lookup |
| `sec_filings` | $0.002 | Live SEC EDGAR public company filings lookup (10-K, 10-Q, 8-K, Form 4) |
| `ai_translate` | $0.003 | Keyless AI text translator with tone control & language detection |
| `ai_classify` | $0.003 | Keyless AI zero-shot text classifier & sentiment scorer |
| `ai_sql_gen` | $0.003 | Keyless AI natural-language to read-only SQL SELECT generator with DDL/DML safety guard |
| `ai_regex_gen` | $0.003 | Keyless AI regex generator with live Python `re.compile()` verification |
| `ai_commit_msg` | $0.003 | Keyless AI Conventional Commits generator from unified git diffs |
| `ai_pii_redact` | $0.003 | Hybrid regex + AI contextual PII redactor (mask/hash/detect) |
| `ai_test_gen` | $0.003 | Keyless AI unit test generator (pytest, unittest, jest, vitest, go, junit) |
| `ai_meeting_notes` | $0.003 | Keyless AI meeting transcript extractor (summary, decisions, action items) |

### Expanded Market, Research, On-Chain & AI Workflow Suite (v2.7.0)
| Tool | Price (USDC) | Description |
| --- | --- | --- |
| `crypto_trending` | $0.002 | Live CoinGecko trending coins, categories & search momentum |
| `arxiv_search` | $0.001 | Live arXiv academic paper search with abstracts, authors & PDF links |
| `hn_search` | $0.001 | Live Hacker News Algolia story & discussion search |
| `macro_indicator` | $0.002 | Live World Bank macroeconomic indicators (GDP, CPI, unemployment) by country |
| `wiki_entity` | $0.001 | Structured Wikipedia & Wikidata entity summary, facts & links |
| `ai_schema_gen` | $0.003 | Keyless AI JSON Schema / TypeScript / Pydantic model generator |
| `ai_email_draft` | $0.003 | Keyless AI professional email drafter with tone & context controls |
| `ai_fact_extract` | $0.003 | Keyless AI structured claim, entity & fact extractor from raw text |
| `erc20_token_info` | $0.002 | Live ERC-20 token metadata, supply, decimals & market metrics |
| `solana_network_stats` | $0.001 | Live Solana mainnet TPS, epoch progress, slot & validator stats |
| `rust_go_audit` | $0.002 | Live Rust (`crates.io`) & Go module vulnerability scanner via OSV.dev |
| `crypto_ohlc_vol` | $0.002 | Live crypto OHLC candles & realized volatility metrics |
| `scholar_citations` | $0.002 | Live OpenAlex / Semantic Scholar academic citation & paper lookup |
| `ai_openapi_gen` | $0.003 | Keyless AI OpenAPI 3.1 specification generator from endpoint descriptions |
| `ai_log_triage` | $0.003 | Keyless AI stack trace & error log root-cause triage |
| `ai_competitor_matrix` | $0.003 | Keyless AI structured competitor feature & positioning comparison matrix |

### v3.0.0 Milestone Expansion (100 Live Tools)
| Tool | Price (USDC) | Description |
| --- | --- | --- |
| `evm_wallet_multichain` | $0.002 | Parallel 6-chain EVM RPC wallet scan (Base/ETH/Arb/OP/Polygon/BSC) with native balance, nonce & EOA/contract status |
| `btc_address_intel` | $0.002 | Live Bitcoin address intel (Blockstream + Mempool failover): confirmed/mempool BTC balance, tx counts & top UTXOs |
| `public_holidays` | $0.001 | Live Nager.Date public holidays & business-day checker (`is_holiday`, `is_weekend`, `next_business_day`) |
| `earthquake_feed` | $0.001 | Live USGS real-time earthquake GeoJSON feed with magnitude/period filters, tsunami alerts & radius search |
| `hf_hub_search` | $0.001 | Live Hugging Face Hub model & dataset discovery with downloads, likes, pipeline tasks & tags |
| `ai_data_clean` | $0.003 | Keyless AI + deterministic CSV/JSON/text data cleaner (whitespace trim, snake_case normalization, null handling) |
| `ai_rubric_score` | $0.003 | Keyless AI weighted rubric evaluator grading submissions 0-100 across custom criteria |
| `ai_prompt_optimize` | $0.003 | Keyless AI prompt engineer splitting draft prompts into system + user templates with token delta |

> Full live 128-tool catalog & OpenAPI 3.1 schema (v3.3.0): [`https://x402.iafri.com/.well-known/x402`](https://x402.iafri.com/.well-known/x402) and [`https://x402.iafri.com/openapi.json`](https://x402.iafri.com/openapi.json).

## License

[MIT](LICENSE)
