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

# Checking Requirements (crontab)
if ! command -v crontab >/dev/null 2>&1; then
  fail "crontab required but not found."
fi

# Removing Cron Automation
{
  (crontab -l 2>/dev/null || true) | grep -vF "# echoes" || true
} | crontab -

success "uninstallation complete."
