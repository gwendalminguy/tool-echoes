#!/bin/bash

set -euo pipefail

# Setting Colors
if [[ -t 1 ]]; then
  GREEN="\033[0;32m"
  RED="\033[0;31m"
  RESET="\033[0m"
else
  GREEN=""
  RED=""
  RESET=""
fi

success() {
  printf "\n%b✓ Success: %s%b\n\n" "$GREEN" "$1" "$RESET"
  exit 0
}

fail() {
  printf "\n%b✗ Failure: %s%b\n\n" "$RED" "$1" "$RESET" >&2
  exit 1
}

# Checking Requirements (node - npm - python3 - crontab)
if ! command -v node >/dev/null 2>&1 || ! command -v npm >/dev/null 2>&1; then
  fail "node and npm required but not found."
fi

if ! node -e '
  const [major, minor] = process.versions.node.split(".").map(Number);
  const ok = (major === 20 && minor >= 19) || (major === 22 && minor >= 13) || major >= 24;
  process.exit(ok ? 0 : 1);
'; then
  fail "node 20.19+, 22.13+ or 24+ required (found $(node --version))."
fi

if ! command -v python3 >/dev/null 2>&1; then
  fail "python3 required but not found."
fi

if ! python3 -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
  fail "python3 3.10 or later required (found $(python3 --version 2>&1))."
fi

if ! command -v crontab >/dev/null 2>&1; then
  fail "crontab required but not found."
fi

# Setting Paths
ROOT_DIRECTORY="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WEB_DIRECTORY="$ROOT_DIRECTORY/web"
LOG="$ROOT_DIRECTORY/core/log.py"
EXTRACT="$ROOT_DIRECTORY/core/extract.py"
PYTHON=$(command -v python3)

mkdir -p "$ROOT_DIRECTORY/data/exports"

# Installing Frontend Dependencies
printf "\n  Installing dependencies...\n"

if ! NPM_OUTPUT=$(cd "$WEB_DIRECTORY" && npm ci --no-fund --no-audit 2>&1); then
  echo "$NPM_OUTPUT"
  fail "dependencies installation failed."
fi

# Setting Cron Automations
printf "  Setting automations...\n"

TAG="# echoes"

{
  crontab -l 2>/dev/null | grep -vF "$TAG" || true
  echo "* * * * * \"$PYTHON\" \"$LOG\" $TAG"
  echo "0 */6 * * * \"$PYTHON\" \"$EXTRACT\" $TAG"
} | crontab -

success "installation complete."
