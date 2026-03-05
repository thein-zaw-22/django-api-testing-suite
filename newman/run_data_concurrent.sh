#!/usr/bin/env bash
set -euo pipefail

USERS="${1:-2}"
if [[ "${USERS}" -lt 1 ]]; then
  echo "USERS must be >= 1"
  exit 1
fi

mkdir -p reports

echo "Running data-driven Newman with ${USERS} concurrent user(s)"

pids=()
for i in $(seq 1 "${USERS}"); do
  (
    newman run postman/demo_api.postman_collection.json \
      -e postman/local.postman_environment.json \
      --folder "H) Data-Driven (Collection Runner)" \
      -d postman/data/products.csv \
      --reporters cli,htmlextra,junit \
      --reporter-htmlextra-export "reports/data-driven-user${i}.html" \
      --reporter-junit-export "reports/data-driven-user${i}.xml" \
      > "reports/data-driven-user${i}.log" 2>&1
  ) &
  pids+=("$!")
done

failed=0
for pid in "${pids[@]}"; do
  if ! wait "${pid}"; then
    failed=1
  fi
done

if [[ "${failed}" -ne 0 ]]; then
  echo "Concurrent data-driven run failed. Check reports/data-driven-user*.log"
  exit 1
fi

echo "Concurrent data-driven run passed."
echo "Reports:"
echo "- reports/data-driven-user1.html ... reports/data-driven-user${USERS}.html"
echo "- reports/data-driven-user1.xml  ... reports/data-driven-user${USERS}.xml"
