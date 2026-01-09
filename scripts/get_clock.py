#!/usr/bin/env python3
"""
Script to get market clock status.
"""
import asyncio
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from alpaca_mcp_server.server import get_clock

async def main():
    try:
        result = await get_clock()
        print(result)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
