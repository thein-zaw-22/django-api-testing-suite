# Test Execution

## Document Info
- Project: Django API Testing Suite
- Version: 1.0
- Date: 2026-02-22

## Build Under Test
- Branch: main
- Runtime: Docker Compose
- Base URL: `http://localhost:8001`

## Pre-Run Checklist
- [x] `.env` created
- [x] Docker services running
- [x] Health endpoint reachable
- [x] Demo/admin users available
- [x] Seed data available
- [x] Pytest dependencies installed
- [x] Newman dependencies installed
- [x] Playwright browser installed
- [x] Locust installed

## Execution Log

### Run 1: Pytest suite
Command:
```bash
docker compose exec web pytest -q
```
Result:
- Test cases: 10
- Failed: 0
- Status: PASS

### Run 2: Playwright admin E2E (JavaScript POM)
Command:
```bash
npm run e2e:admin
```
Result:
- Test cases: 4
- Failed: 0
- Status: PASS

### Run 3: Baseline API suite
Command:
```bash
npm run test:api
```
Result:
- Requests: 21
- Assertions: 43
- Failed: 0
- Status: PASS

### Run 4: Data-driven suite
Command:
```bash
npm run test:api:data
```
Result:
- Iterations: 5
- Requests: 15
- Assertions: 35
- Failed: 0
- Status: PASS

### Run 5: Data-driven concurrent suite
Command:
```bash
npm run test:api:data:concurrent
```
Result:
- Users: 2 concurrent Newman runners
- Status: PASS
- Reports: `reports/data-driven-user1.*`, `reports/data-driven-user2.*`

### Run 6: Load smoke (Newman)
Command:
```bash
npm run test:api:load
```
Result:
- Iterations: 10 (default)
- Average response time: see `reports/load_smoke.json` for the latest run value
- Threshold: 300ms
- Failed: 0
- Status: PASS

### Run 7: Performance run (Locust quick)
Command:
```bash
npm run test:perf:locust:quick
```
Result:
- Virtual users: 5
- Spawn rate: 2/sec
- Duration: 20s
- Failure ratio threshold: 10%
- Status: PASS

### Run 8: Performance run (Locust CSV flow, 2 users)
Command:
```bash
npm run test:perf:locust:data:2
```
Result:
- Virtual users: 2
- Spawn rate: 2/sec
- Duration: 30s
- Includes CSV create + download validation task
- Failure ratio threshold: 5%
- Status: PASS

## Evidence Files
- `reports/report.html`
- `reports/junit.xml`
- `reports/data-driven-report.html`
- `reports/data-driven-user1.html`
- `reports/data-driven-user2.html`
- `reports/data-driven-user1.xml`
- `reports/data-driven-user2.xml`
- `reports/load_smoke.json`
- `reports/coverage.xml`
- `reports/pytest-report.html`
- `reports/locust-report.html`
- `reports/locust_stats.csv`
- `reports/locust_stats_history.csv`
- `reports/locust_failures.csv`
- `output/playwright/html-report/`
- `output/playwright/test-results/`

## Issues Seen During Update (Fixed)
- Isolated folder run without login setup
- Baseline run included data-driven folder without data file
- Playwright strict selector issues in admin forms/tables

Fixes:
- Added login request in Postman folders G and H
- Baseline script now runs folders A-G only
- Added pytest HTML report command with plugin load option
- Refactored Playwright suite to JavaScript POM with robust selectors
