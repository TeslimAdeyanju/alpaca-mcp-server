#!/usr/bin/env python3
"""
Script to get Alpaca account status and buying power directly.
"""
import asyncio
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

# Import the tool function
from alpaca_mcp_server.server import get_account_info

async def main():
    try:
        result = await get_account_info()
        print(result)
    except Exception as e:
        print(f"Error: {e}")
        return 1
    return 0

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)