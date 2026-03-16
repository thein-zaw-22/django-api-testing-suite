# Requirements and Analysis

## Document Info
- Project: Django API Testing Suite
- Version: 1.0
- Date: 2026-02-22
- Role: QA/SDET

## Goal
Build a stable API testing project that works in local and CI.

## In Scope
- Health API
- JWT auth API
- Product CRUD API (protected)
- API documentation endpoints (OpenAPI/Swagger/ReDoc)
- Docker runtime (`web` + `db`)
- Postman and Newman automation
- Data-driven API testing with CSV and JSON files
- Concurrent Newman data-driven run (2 users)
- Pytest automation (unit, functional, integration)
- Playwright E2E for Django Admin UI (JavaScript + POM)
- Locust performance testing for API load
- CI run on push and pull request

## Out of Scope
- UI visual regression testing
- Heavy stress testing at production scale
- Full penetration testing

## Main Requirements
- API base URL: `http://localhost:8000`
- Auth endpoints:
  - `POST /api/auth/login`
  - `POST /api/auth/refresh`
- Product endpoints require Bearer token
- Validation:
  - `name` required, min 2 chars
  - `price` required, numeric, >= 0
- Status codes:
  - 200, 201, 204, 400, 401, 404

## Non-Functional Requirements
- Repeatable test run in CI
- HTML + JUnit reports
- Pytest HTML + coverage reports
- Playwright HTML report and failure artifacts
- Locust HTML + CSV performance reports
- Response-time smoke checks
- Load smoke with fail threshold

## Testability Analysis
- Good testability because:
  - Docker gives stable environment
  - Seed/setup commands are repeatable
  - API contracts are clear
  - Swagger/ReDoc provide fast endpoint visibility
  - Newman, pytest, Playwright, and Locust reports provide evidence

## Risks
- Missing auth setup in isolated folder runs
- Shared environment state between reruns
- Performance timing can vary by machine
- UI selector drift in admin pages

## Mitigation
- Add folder-level login where needed
- Keep data-driven tests in separate folder
- Use configurable threshold for load smoke and locust checks
- Use POM and semantic selectors for Playwright
- Keep CI logs and report artifacts

## Requirement Trace (Short)
- Health/auth/product requirements -> Postman folders A-C
- Negative/security requirements -> folders D-E
- Contract requirements -> folder F
- Performance smoke -> folder G
- Data-driven requirement -> folder H + `postman/data/products.csv` (default) and `postman/data/products.json` (optional)
- Concurrent data-run requirement -> `newman/run_data_concurrent.sh` + `npm run test:api:data:concurrent`
- Backend/unit/integration requirement -> pytest suite in `tests/`
- API documentation requirement -> `/api/schema/`, `/api/docs/swagger/`, `/api/docs/redoc/`
- Admin UI E2E requirement -> Playwright JS POM in `tests/e2e/`
- API performance requirement -> Locust in `performance/locustfile.py` including CSV import/download checks
- CI/report requirement -> workflow + reports
