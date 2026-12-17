#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Johnny Lemarquis (JOHLEM) — see NOTICE
# Download official EU legal texts (English) from EUR-Lex into texts/eu/<name>/.
# Usage: ./scripts/fetch-eu-texts.sh            (from the repo root)
# Reuse of EUR-Lex content is authorised with acknowledgement of the source
# (Commission Decision 2011/833/EU). Only the Official Journal is authentic.
set -euo pipefail

BASE="https://eur-lex.europa.eu/legal-content/EN/TXT"
OUT="texts/eu"

# name|CELEX number
TEXTS=(
  "dora|32022R2554"
  "dora-rts-ict-risk-2024-1774|32024R1774"
  "dora-rts-incident-reporting-2025-301|32025R0301"
  "dora-rts-incident-classification-2024-1772|32024R1772"
  "dora-its-register-of-information-2024-2956|32024R2956"
  "dora-rts-tlpt-2025-1190|32025R1190"
  "dora-rts-third-party-policy-2024-1773|32024R1773"
  "dora-rts-subcontracting-2025-532|32025R0532"
  "nis2|32022L2555"
  "nis2-implementing-regulation-2024-2690|32024R2690"
  "gdpr|32016R0679"
  "ai-act-original|32024R1689"
  "ai-act-consolidated-2026-07-27|02024R1689-20260727"
  "ai-act-digital-omnibus-2026-1744|32026R1744"
  "cyber-resilience-act|32024R2847"
  "ai-act-harmonised-standards-decision-2026-2274|32026D2274"
  "data-act|32023R2854"
  "eidas2|32024R1183"
  "eidas2-relying-party-registration-2025-848|32025R0848"
  "psd2|32015L2366"
  "psd2-rts-sca-2018-389|32018R0389"
  "sme-definition-recommendation-2003-361|32003H0361"
)

for entry in "${TEXTS[@]}"; do
  name="${entry%%|*}"
  celex="${entry##*|}"
  dir="$OUT/$name"
  mkdir -p "$dir"
  for fmt in PDF HTML; do
    ext=$(echo "$fmt" | tr 'A-Z' 'a-z')
    file="$dir/$name.$ext"
    echo "-> $name ($celex) $fmt"
    if curl -fsSL --retry 2 -o "$file" "$BASE/$fmt/?uri=CELEX:$celex"; then
      # EUR-Lex sometimes returns an HTML error page instead of a PDF
      if [ "$ext" = "pdf" ] && ! head -c 4 "$file" | grep -q '%PDF'; then
        echo "   !! not a PDF, removed: check the CELEX number" >&2
        rm -f "$file"
      fi
    else
      echo "   !! download failed" >&2
      rm -f "$file"
    fi
  done
  cat > "$dir/SOURCE.md" <<EOF
# $name

- CELEX: \`$celex\`
- Source: $BASE/?uri=CELEX:$celex
- Downloaded: $(date +%F)
- © European Union, https://eur-lex.europa.eu — reuse authorised with acknowledgement of the source.
- Only the Official Journal of the European Union is authentic. Check for later consolidated versions.
EOF
done

echo "Done. Review with: git status texts/"
