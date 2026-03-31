# Test Plan

## Document Info
- Project: Django API Testing Suite
- Version: 1.0
- Date: 2026-02-22

## Test Objectives
- Validate functional behavior of API endpoints
- Validate auth and negative scenarios
- Validate response contracts
- Validate smoke performance
- Validate admin UI user/product flows with Playwright E2E
- Validate API load behavior with Locust
- Run tests automatically in CI

## Test Types
- Unit testing (pytest)
- Functional API testing
- Negative testing
- Security/auth checks
- Contract testing (schema-like)
- Data-driven testing
- Performance smoke testing
- Integration testing (pytest)
- E2E UI testing (Playwright JavaScript + POM)
- Performance/load testing (Locust)

## Environment
- Local: Docker Compose (`web`, `db`)
- CI: GitHub Actions (Ubuntu runner, branch-based pipeline)
- Tools: Postman, Newman, Pytest, Playwright, Locust

## Branch Pipeline Strategy
- `wip` branch: fast validation only
- `stag` branch: full regression gate
- `main` branch: protected release gate
- PR from `wip` to `stag`: full regression before merge
- PR from `stag` to `main`: full regression before release merge

## Entry Criteria
- `.env` is ready
- Docker services are healthy
- Demo/admin users and seed data available
- Newman dependencies installed
- Pytest dependencies installed
- Playwright browser installed
- Locust installed

## Exit Criteria
- `docker compose exec web pytest -q` passes
- `npm run e2e:admin` passes
- `npm run test:api` passes
- `npm run test:api:data` passes
- `npm run test:api:data:concurrent` passes
- `npm run test:api:load` passes
- `npm run test:perf:locust:quick` passes
- `npm run test:perf:locust:data:2` passes
- Reports are generated

## Deliverables
- Postman collection and environment
- Data files for iterations (`products.csv` and `products.json`)
- Newman scripts
- pytest suite and pytest config
- Playwright JS POM suite
- Locust performance script and runner
- HTML/JUnit/load/coverage reports
- QA documentation set

## Execution Strategy
1. Start environment
2. In `wip`, run unit + integration + API smoke
3. In `stag`, run full pytest suite
4. In `stag`, run Playwright admin E2E suite
5. In `stag`, run baseline Newman suite (A-G)
6. In `stag`, run data-driven suite (H)
7. In `stag`, run concurrent data-driven suite (2 users)
8. In `stag`, run load smoke (Newman)
9. In `stag`, run Locust performance tests
10. Review reports
11. Log findings and final status

## Severity Levels
- Critical: service down, auth bypass
- High: wrong status code, broken contract, blocked admin flow
- Medium: flaky tests, inconsistent behavior, high API failure ratio in load run
- Low: docs/report formatting issue

## Risks and Backup Plan
- Docker start delay -> use health/wait checks
- Token issue in isolated run -> login setup in folder
- Performance noise -> keep threshold configurable
- Selector drift in UI -> maintain POM + semantic selectors
