#!/bin/bash

set -euo pipefail

# Checking Requirements (npm - python3)
if ! command -v npm >/dev/null 2>&1; then
  echo "🔴 Failure: npm required but not found."
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "🔴 Failure: python3 required but not found."
  exit 1
fi

# Setting Paths
ROOT_DIRECTORY="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WEB_DIRECTORY="$ROOT_DIRECTORY/web"
LOG=$(realpath "$ROOT_DIRECTORY/core/log.py")
EXTRACT=$(realpath "$ROOT_DIRECTORY/core/extract.py")
PYTHON=$(command -v python3)

mkdir -p "$ROOT_DIRECTORY/data/exports"

# Installing Frontend Dependencies
echo "🟡 Installing dependencies..."
(
  cd "$WEB_DIRECTORY"
  npm install
)

# Setting Cron Automations
TAG="# echoes"

echo "🟡 Setting automations..."
{
  crontab -l 2>/dev/null | grep -vF "$TAG" || true
  echo "* * * * * \"$PYTHON\" \"$LOG\" $TAG"
  echo "0 */6 * * * \"$PYTHON\" \"$EXTRACT\" $TAG"
} | crontab -

echo "🟢 Success: installation complete."
