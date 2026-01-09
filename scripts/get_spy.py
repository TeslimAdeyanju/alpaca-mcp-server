#!/usr/bin/env python3
"""
Script to get SPY (S&P 500) snapshot.
"""
import asyncio
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from alpaca_mcp_server.server import get_stock_snapshot

async def main():
    try:
        result = await get_stock_snapshot('SPY')
        print(result)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())