#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Johnny Lemarquis (JOHLEM) — see NOTICE
# Report the verification status of every note and flag stale reviews.
# Usage: ./scripts/verification-report.sh [max_age_days]   (default 180, run from the repo root)
set -euo pipefail

MAX_AGE="${1:-180}"
today=$(date +%s)

printf '%-12s %-12s %-6s %s\n' "STATUS" "REVIEWED" "AGE" "NOTE"
find . -name '*.md' -not -path './.git/*' -not -path './texts/*' \
  -not -name README.md -not -name note-template.md | sort | while read -r f; do
  head -1 "$f" | grep -q '^---$' || continue
  status=$(awk '/^---$/{n++; next} n==1 && /^verification:/{print $2}' "$f")
  reviewed=$(awk '/^---$/{n++; next} n==1 && /^last_reviewed:/{print $2}' "$f")
  status="${status:-missing}"
  age="?"
  if [ -n "$reviewed" ] && d=$(date -d "$reviewed" +%s 2>/dev/null); then
    age=$(( (today - d) / 86400 ))
    [ "$age" -gt "$MAX_AGE" ] && status="$status(STALE)"
  fi
  printf '%-12s %-12s %-6s %s\n' "$status" "${reviewed:--}" "$age" "${f#./}"
done | sort

echo
echo "Claims register (VERIFICATION.md):"
for s in "✅" "🟡" "🟠"; do
  n=$(grep -cE "^\| [A-Z0-9]+-[0-9]+ \|[^|]*\| $s" VERIFICATION.md || true)
  echo "  $s $n"
done
n=$(grep -cE "^\| [A-Z0-9]+-[0-9]+ \|[^|]*\| [^|]*❌" VERIFICATION.md || true)
echo "  ❌ $n (corrected, also counted above)"
