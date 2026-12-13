#!/bin/bash
# Rebuild every Spark page from Obsidian and push it live (GitHub -> Vercel redeploys automatically).
# Usage: ~/chester-markets/publish.sh ["commit message"]
set -euo pipefail
cd "$(dirname "$0")"
/usr/bin/python3 build.py
git add -A
if git diff --cached --quiet; then echo "Nothing changed - site already up to date."; exit 0; fi
git commit -q -m "${1:-Update pages $(date '+%d %b %Y %H:%M')}"
git push -q origin HEAD
echo "Pushed. Vercel redeploys in ~30s."
