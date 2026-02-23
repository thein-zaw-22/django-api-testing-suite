#!/usr/bin/env bash
set -euo pipefail

ITERATIONS="${1:-10}"
THRESHOLD_MS="${2:-300}"
REPORT_PATH="reports/load_smoke.json"

mkdir -p reports

echo "Running load smoke: ${ITERATIONS} iterations, threshold ${THRESHOLD_MS}ms"

newman run postman/demo_api.postman_collection.json \
  -e postman/local.postman_environment.json \
  --folder "G) Performance Smoke (response time assertions)" \
  --iteration-count "${ITERATIONS}" \
  --reporters cli,json \
  --reporter-json-export "${REPORT_PATH}"

AVG_RESPONSE_TIME="$(node -e "const fs=require('fs');const p=process.argv[1];const r=JSON.parse(fs.readFileSync(p,'utf8'));let avg=(r.run&&r.run.timings&&typeof r.run.timings.responseAverage==='number')?r.run.timings.responseAverage:null;if(avg===null){const vals=(r.run&&r.run.executions?r.run.executions:[]).map(e=>e&&e.response&&typeof e.response.responseTime==='number'?e.response.responseTime:null).filter(v=>v!==null);avg=vals.length?vals.reduce((a,b)=>a+b,0)/vals.length:0;}process.stdout.write(avg.toFixed(2));" "${REPORT_PATH}")"

echo "Average response time: ${AVG_RESPONSE_TIME}ms"

awk -v avg="${AVG_RESPONSE_TIME}" -v threshold="${THRESHOLD_MS}" 'BEGIN { if (avg > threshold) { exit 1 } else { exit 0 } }'

echo "Load smoke passed (average <= threshold)."
