#!/bin/bash

set -euo pipefail

# Setting Colors
if [[ -t 1 ]]; then
    GREEN="\033[0;32m"
    RESET="\033[0m"
else
    GREEN=""
    RESET=""
fi

success() {
    printf "\n%b✓ Success: %s%b\n\n" "$GREEN" "$1" "$RESET"
    exit 0
}

# Removing Cron Automation
{
    (crontab -l 2>/dev/null || true) | grep -vF "# echoes" || true
} | crontab -

success "uninstallation complete."
