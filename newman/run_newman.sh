#!/usr/bin/env bash
set -euo pipefail

mkdir -p reports

newman run postman/demo_api.postman_collection.json \
  -e postman/local.postman_environment.json \
  --reporters cli,htmlextra,junit \
  --reporter-htmlextra-export reports/report.html \
  --reporter-junit-export reports/junit.xml
