#!/usr/bin/env python3
"""
Script to help switch from paper trading to live trading configuration.
"""
import os
from pathlib import Path

def main():
    env_file = Path(".env")

    if not env_file.exists():
        print("No .env file found. Run 'alpaca-mcp init' first.")
        return 1

    # Read current config
    with open(env_file, 'r') as f:
        content = f.read()

    # Check if already live
    if 'ALPACA_PAPER_TRADE = False' in content or 'ALPACA_PAPER_TRADE=false' in content:
        print("Account is already configured for live trading.")
        return 0

    print("Current configuration is for PAPER TRADING.")
    print("To switch to LIVE trading:")
    print("1. Visit https://app.alpaca.markets")
    print("2. Upgrade to a funded account")
    print("3. Get your LIVE API keys")
    print("4. Update the .env file:")
    print("   - Change ALPACA_PAPER_TRADE = True to ALPACA_PAPER_TRADE = False")
    print("   - Update ALPACA_API_KEY and ALPACA_SECRET_KEY with live keys")
    print("   - Remove or comment out TRADE_API_URL")
    print()
    print("⚠️  WARNING: Live trading involves real money and risk!")
    print("   Make sure you understand the risks before proceeding.")

    return 0

if __name__ == "__main__":
    exit(main())