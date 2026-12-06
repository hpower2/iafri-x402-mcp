# iafri-x402-mcp

[![hpower2/iafri-x402-mcp MCP server](https://glama.ai/mcp/servers/hpower2/iafri-x402-mcp/badges/score.svg)](https://glama.ai/mcp/servers/hpower2/iafri-x402-mcp)

Zero-dependency Python 3.9+ `stdio`-to-Streamable-HTTP MCP bridge to **27 live pay-per-call x402 v2 tools** settled in **USDC on Base mainnet** (`https://x402.iafri.com/mcp`).

No npm, no PyPI packages, no API keys or accounts required—pay per call with x402 v2 micropayments on Base.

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

## Available Tools (27 Base USDC x402 v2 Tools)

### Crypto, DeFi & On-Chain
| Tool | Description |
| --- | --- |
| `hl_funding_alpha` | Real-time Hyperliquid 235-perp extreme funding-rate & open-interest alpha feed |
| `hl_l2_spreads` | Live Hyperliquid L2 orderbook best bid/ask spread & top-of-book depth across major pairs |
| `hl_breakout_signals` | Live 15m EMA20/EMA50 + 20-bar Donchian breakout signals across 10 liquid Hyperliquid perps |
| `dex_token_price` | Live cross-DEX token price, 24h volume, liquidity & FDV via DexScreener |
| `base_wallet_state` | Live Base mainnet wallet state: ETH/USDC balance, contract check, nonce & gas price |
| `base_swap_quote` | Live Base mainnet DEX swap quote via KyberSwap Aggregator (Velora Augustus v6.2 fallback) |
| `x402_preflight` | Pre-payment x402 endpoint preflight check: probes HTTP 402 & decodes v1/v2 `PAYMENT-REQUIRED` |
| `ofac_screen` | Live US Treasury OFAC SDN sanctions screening for crypto wallet addresses & entity/person names |

### Web, SEO & Domain Intelligence
| Tool | Description |
| --- | --- |
| `extract_markdown` | Clean token-efficient HTML-to-text/Markdown extractor for any public URL |
| `html_tables` | SSRF-guarded HTML `<table>` extractor for URLs or raw HTML |
| `page_seo_check` | Live on-page SEO audit: title, meta, H1/H2, canonical, OG tags, alt coverage & ranked fixes |
| `domain_intel` | Live DNS resolution, TLS certificate issuer/expiry, and HTTP header check |
| `ssl_check` | SSRF-guarded live TLS/SSL certificate inspector (validity, days remaining, issuer, SANs) |
| `whois_rdap` | Live RFC 9083 RDAP domain registration & WHOIS intelligence |
| `robots_sitemap` | SSRF-guarded `robots.txt` & sitemap XML/XML.GZ parser with AI crawler policy matrix |
| `company_snapshot` | Extract company summary, social profiles, public contact emails & tech-stack hints from a domain |
| `email_verify` | Live email & domain deliverability verification (RFC-5322, MX/SPF/DMARC, disposable/role checks) |
| `rss_parse` | SSRF-guarded RSS 2.0 / Atom 1.0 feed parser & normalizer |
| `web_search` | Multi-source pure-API web search (Wikipedia, Hacker News Algolia, GitHub Public Search) |

### Developer, Data & Reference Utilities
| Tool | Description |
| --- | --- |
| `github_repo_intel` | Live public GitHub repo intelligence: stars, forks, open issues, latest release, license & activity |
| `live_bounties` | Live aggregated, spam-filtered open USDC/SOL/GitHub developer bounties JSON feed |
| `cron_next` | Deterministic sub-2ms 5-field cron schedule evaluator with IANA timezone support |
| `csv_preflight` | Deterministic CSV pre-import validation: delimiter, header, row/column counts & type inference |
| `json_preflight` | Deterministic broken-JSON preflight & repair (strips code fences, JS comments, trailing commas) |
| `fx_rate` | Live ECB reference foreign-exchange rate & amount conversion |
| `weather` | Live global weather & 3-day forecast by city via Open-Meteo |
| `geo_intel` | Global geocoding, reverse geocoding, postal code lookup & IANA timezone conversion |

## License

[MIT](LICENSE)
