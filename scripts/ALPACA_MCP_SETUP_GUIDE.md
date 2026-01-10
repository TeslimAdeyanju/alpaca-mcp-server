# 🦙 Alpaca MCP Server - My Trading Setup

## Overview
A Model Context Protocol (MCP) server that connects AI assistants (Claude, VS Code Copilot, Cursor) to Alpaca's Trading API for natural language trading operations.

**Location:** `/Users/teslim/TeslimWorkSpace/PorfolioRepo/29/alpaca-mcp-server`

---

## 🔗 Repository Setup

| Remote | URL | Purpose |
|--------|-----|---------|
| `origin` | https://github.com/alpacahq/alpaca-mcp-server | Official Alpaca repo (pull updates) |
| `my-fork` | https://github.com/TeslimAdeyanju/alpaca-mcp-server | My fork (push my code) |

**My Branch:** `teslim-branch` - contains my custom scripts

---

## 📁 Project Structure

```
alpaca-mcp-server/
├── src/alpaca_mcp_server/
│   ├── server.py      # Main trading engine (43+ tools)
│   ├── config.py      # API key management
│   ├── helpers.py     # Utility functions
│   └── cli.py         # Command line interface
├── scripts/           # ⭐ MY CUSTOM SCRIPTS
│   ├── get_account_status.py
│   ├── get_clock.py
│   ├── get_spy.py
│   ├── switch_to_live.py
│   ├── test_alpaca.py
│   └── sync-upstream.sh
├── .env               # API credentials (SECRET!)
├── .vscode/mcp.json   # VS Code MCP config
└── pyproject.toml     # Package definition
```

---

## 🔑 Configuration

**Environment Variables (in `.env`):**
```
ALPACA_API_KEY = "your_key"
ALPACA_SECRET_KEY = "your_secret"
ALPACA_PAPER_TRADE = True   # True = paper, False = REAL MONEY ⚠️
```

---

## 🚀 How to Run

### Start MCP Server (for AI assistants)
```bash
cd /Users/teslim/TeslimWorkSpace/PorfolioRepo/29/alpaca-mcp-server
alpaca-mcp-server serve
```

### Run Custom Scripts
```bash
cd /Users/teslim/TeslimWorkSpace/PorfolioRepo/29/alpaca-mcp-server

# Check market status
python3 scripts/get_clock.py

# Check account info
python3 scripts/get_account_status.py

# Get SPY data
python3 scripts/get_spy.py

# Test connection
python3 scripts/test_alpaca.py
```

### Sync with Alpaca Updates
```bash
./scripts/sync-upstream.sh
```

Or manually:
```bash
git fetch origin
git rebase origin/main
git push my-fork teslim-branch --force
```

---

## 📊 Available Trading Tools (43+)

### Account & Portfolio
- `get_account_info()` - Account balance, buying power
- `get_positions()` - Current holdings
- `get_portfolio_history()` - Performance over time

### Stock Trading
- `place_stock_order()` - Market, limit, stop, trailing stop
- `get_orders()` - View all orders
- `cancel_order_by_id()` - Cancel specific order
- `close_position()` - Close a position

### Options Trading
- `get_option_contracts()` - Search option chains
- `place_option_market_order()` - Execute option trades
- `get_option_latest_quote()` - Current bid/ask

### Crypto Trading
- `place_crypto_order()` - Buy/sell crypto
- `get_crypto_bars()` - Historical prices
- `get_crypto_snapshot()` - Current state

### Market Data
- `get_stock_quotes()` - Historical quotes
- `get_stock_bars()` - OHLCV candles
- `get_stock_latest_quote()` - Real-time quote
- `get_clock()` - Market open/close times
- `get_calendar()` - Trading days

### Watchlists
- `create_watchlist()` - New watchlist
- `get_watchlists()` - All watchlists
- `update_watchlist_by_id()` - Modify watchlist

---

## ⚠️ Important Reminders

1. **Paper vs Live:** `ALPACA_PAPER_TRADE=True` = fake money, `False` = REAL MONEY
2. **Never commit `.env`** - Contains API secrets
3. **VS Code config overrides `.env`** - Check `.vscode/mcp.json` for active keys
4. **Get API keys:** https://app.alpaca.markets/paper/dashboard/overview

---

## 🔄 Maintenance Commands

```bash
# Switch to my branch
git checkout teslim-branch

# Check current branch
git branch

# View remotes
git remote -v

# Push changes to my fork
git push my-fork teslim-branch
```

---

*Last updated: January 9, 2026*
