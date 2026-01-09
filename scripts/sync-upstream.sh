#!/bin/bash
# sync-upstream.sh
# Syncs teslim-branch with the latest from official Alpaca repo

set -e  # Exit on error

echo "🔄 Fetching latest from official Alpaca repo..."
git fetch origin

echo "📍 Switching to teslim-branch..."
git checkout teslim-branch

echo "🔀 Rebasing onto latest origin/main..."
git rebase origin/main

echo "🚀 Pushing to your fork..."
git push my-fork teslim-branch --force

echo "✅ Sync complete! Your branch is now up to date with Alpaca's latest."
