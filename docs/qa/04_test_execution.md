# Test Execution

## Document Info
- Project: Django API Testing Suite
- Version: 1.0
- Date: 2026-02-22

## Build Under Test
- Branch: main
- Runtime: Docker Compose
- Base URL: `http://localhost:8000`

## Pre-Run Checklist
- [x] `.env` created
- [x] Docker services running
- [x] Health endpoint reachable
- [x] Demo/admin users available
- [x] Seed data available
- [x] Pytest dependencies installed
- [x] Newman dependencies installed
- [x] Playwright browser installed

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
- Requests: 10
- Assertions: 20
- Failed: 0
- Status: PASS

### Run 5: Load smoke
Command:
```bash
npm run test:api:load
```
Result:
- Iterations: 10
- Requests: 30
- Assertions: 50
- Average response time: 48.53ms
- Threshold: 300ms
- Failed: 0
- Status: PASS

## Evidence Files
- `reports/report.html`
- `reports/junit.xml`
- `reports/data-driven-report.html`
- `reports/load_smoke.json`
- `reports/coverage.xml`
- `reports/pytest-report.html`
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
