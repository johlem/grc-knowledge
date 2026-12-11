#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Johnny Lemarquis (JOHLEM) — see NOTICE
# Kept for compatibility: the report now lives in scripts/grc.py.
# Usage: ./scripts/verification-report.sh [max_age_days]   (default 180)
set -euo pipefail
exec python3 "$(dirname "$0")/grc.py" report --max-age "${1:-180}"
