#!/usr/bin/env bash
set -euo pipefail

mkdir -p reports

newman run postman/demo_api.postman_collection.json \
  -e postman/local.postman_environment.json \
  --folder "A) Health" \
  --folder "B) Auth" \
  --folder "C) Products - Happy Path" \
  --folder "D) Products - Negative" \
  --folder "E) Security Basics (auth checks)" \
  --folder "F) Contract Checks (schema-like checks using JS)" \
  --folder "G) Performance Smoke (response time assertions)" \
  --reporters cli,htmlextra,junit \
  --reporter-htmlextra-export reports/report.html \
  --reporter-junit-export reports/junit.xml
