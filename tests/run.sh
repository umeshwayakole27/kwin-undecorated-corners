#!/usr/bin/env bash
set -euo pipefail
repo=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/src"
for file in Window.cpp Effect.cpp metadata.json kcm/options.kcfg; do
    install -Dm644 "$1/src/$file" "$tmp/src/$file"
done
cd "$tmp"
git init --quiet
git apply --check "$repo/undecorated.patch"
git apply "$repo/undecorated.patch"
python "$repo/verify.py" .
