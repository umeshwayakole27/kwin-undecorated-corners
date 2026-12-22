#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if (( EUID == 0 )); then echo "Run makepkg as your regular user." >&2; exit 1; fi
log="build-$(date +%Y%m%d-%H%M%S).log"
printf 'Build log %s/%s\n' "$PWD" "$log"
{
    pacman -Q kwin kdecoration plasma-workspace qt6-base || true
    makepkg --cleanbuild --syncdeps --force --install
} 2>&1 | tee "$log"
echo 'Log out and back in before enabling Rounded Corners (undecorated windows).'
