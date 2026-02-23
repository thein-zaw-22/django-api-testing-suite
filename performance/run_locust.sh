#!/usr/bin/env bash
set -euo pipefail

USERS="${1:-20}"
SPAWN_RATE="${2:-5}"
RUN_TIME="${3:-1m}"
HOST="${4:-http://localhost:8000}"
FAIL_RATIO_THRESHOLD="${5:-0.05}"

mkdir -p reports

echo "Running Locust performance test"
echo "Users: ${USERS}, Spawn rate: ${SPAWN_RATE}, Run time: ${RUN_TIME}, Host: ${HOST}"

locust \
  -f performance/locustfile.py \
  --headless \
  --users "${USERS}" \
  --spawn-rate "${SPAWN_RATE}" \
  --run-time "${RUN_TIME}" \
  --host "${HOST}" \
  --html reports/locust-report.html \
  --csv reports/locust \
  --only-summary

FAIL_RATIO_THRESHOLD="${FAIL_RATIO_THRESHOLD}" python3 - <<'PY'
import csv
import os
import sys

threshold = float(os.environ.get('FAIL_RATIO_THRESHOLD', '0.05'))
stats_file = 'reports/locust_stats.csv'

if not os.path.exists(stats_file):
    print('locust_stats.csv not found; failing run.')
    sys.exit(1)

with open(stats_file, newline='') as f:
    rows = list(csv.DictReader(f))

total = None
for row in rows:
    if row.get('Name') == 'Aggregated':
        total = row
        break

if total is None:
    print('Aggregated row not found in locust_stats.csv; failing run.')
    sys.exit(1)

fail_ratio = float(total.get('Failure Rate', 0) or 0)
print(f'Aggregated failure ratio: {fail_ratio:.4f}')
print(f'Threshold: {threshold:.4f}')

if fail_ratio > threshold:
    print('Locust test failed: failure ratio above threshold')
    sys.exit(1)

print('Locust test passed: failure ratio is within threshold')
PY
