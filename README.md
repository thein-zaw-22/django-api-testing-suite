# Django API Testing Suite

This repository is for API testing with Django, DRF, Postman, Newman, Playwright, pytest, and Locust.

## What is included
- Django + Django REST Framework API
- PostgreSQL with Docker Compose
- JWT auth with `djangorestframework-simplejwt`
- OpenAPI docs with Swagger UI and ReDoc (`drf-spectacular`)
- Product CRUD API with Bearer token protection
- Postman collection + environment
- Newman automation with HTML and JUnit reports
- GitHub Actions CI workflow for pytest, Playwright, Newman, and Locust
- Data-driven API testing with CSV and JSON data files
- Load smoke script with threshold check
- Pytest test suite (unit, functional, integration)
- Playwright E2E tests for Django Admin UI
- Locust performance testing for API load

## Current versions
- Python: `3.14.3` (`python:3.14.3-slim`)
- Django: `5.2.11`
- DRF: `3.16.1`
- SimpleJWT: `5.5.1`
- drf-spectacular: `0.28.0`
- PostgreSQL: `18.1` (`postgres:18.1-alpine3.23`)
- Newman: `6.2.1`
- `newman-reporter-htmlextra`: `1.23.1`

## 1) Project overview
This project shows a practical QA flow for API testing:
- Functional tests
- Negative tests
- Auth/security checks
- Contract checks
- Performance smoke checks
- CI automation and reports

## 2) Run API locally (Docker)

### Prerequisites
- Docker + Docker Compose
- Node.js 18+ (optional, for Newman)

### Start services
```bash
cp .env.example .env
docker compose up --build
```

API URL:
- `http://localhost:8001`

Health check:
- `GET http://localhost:8001/api/health`

API documentation:
- Swagger UI: `http://localhost:8001/api/docs/swagger/`
- ReDoc: `http://localhost:8001/api/docs/redoc/`
- OpenAPI schema JSON: `http://localhost:8001/api/schema/`

Admin UI:
- Django Admin: `http://localhost:8001/admin/`

### Docker Compose quick commands
Build only:
```bash
docker compose build
```

Start existing containers:
```bash
docker compose start
```

Start services:
```bash
docker compose up
```

Start in background:
```bash
docker compose up -d
```

Rebuild and start in background:
```bash
docker compose up --build -d
```

Stop services:
```bash
docker compose stop
```

Stop and remove containers/network:
```bash
docker compose down
```

Stop and remove containers/network/volumes:
```bash
docker compose down -v
```

See container status:
```bash
docker compose ps
```

See logs:
```bash
docker compose logs -f
```

Restart services:
```bash
docker compose restart
```

### PostgreSQL note
- Your local PostgreSQL can keep using `localhost:5432`.
- This project maps Docker DB to `5433:5432`.
- So there is no conflict with local `5432`.

### Connect pgAdmin to Docker PostgreSQL
- Host: `localhost`
- Port: `5433`
- Database: `demo_db` (or `POSTGRES_DB`)
- Username: `demo_user` (or `POSTGRES_USER`)
- Password: `demo_pass` (or `POSTGRES_PASSWORD`)

### Startup flow
`entrypoint.sh` does this:
1. Wait for PostgreSQL
2. Run migrations
3. Create/update admin user (`ADMIN_USERNAME` / `ADMIN_PASSWORD`)
4. Create/update demo user (`demo` / `demo123`)
5. Seed products (safe to rerun)
6. Start Django server

### Admin login
Default admin credentials from `.env`:
- Username: `admin`
- Password: `admin123`
- URL: `http://localhost:8001/admin/`

You can change admin credentials with:
- `ADMIN_USERNAME`
- `ADMIN_PASSWORD`
- `ADMIN_EMAIL`

## 3) API endpoints

### Health
- `GET /api/health` -> `200 {"status":"ok"}`

### Auth
- `POST /api/auth/login`
  - Request: `{"username":"demo","password":"demo123"}`
  - Response `200`: `{"access":"...","refresh":"..."}`
  - Wrong credentials: `401`
- `POST /api/auth/refresh`
  - Request: `{"refresh":"..."}`
  - Response `200`: `{"access":"..."}`

### Products (Bearer token required)
- `GET /api/products`
- `POST /api/products`
- `GET /api/products/:id`
- `PUT /api/products/:id`
- `PATCH /api/products/:id`
- `DELETE /api/products/:id`

Validation rules:
- `name`: required, min length 2
- `price`: required, numeric, >= 0

Status codes:
- `200`: GET/PUT/PATCH
- `201`: POST create
- `204`: DELETE
- `400`: validation errors
- `401`: missing/invalid token
- `404`: not found

Error format (DRF style):
- `{"detail": "Authentication credentials were not provided."}`
- `{"name": ["This field is required."]}`

## API documentation (Swagger/ReDoc)
This project auto-generates OpenAPI docs from DRF views.

Open these URLs after server start:
- Swagger UI: `http://localhost:8001/api/docs/swagger/`
- ReDoc: `http://localhost:8001/api/docs/redoc/`
- Schema JSON: `http://localhost:8001/api/schema/`

How QA can use it:
- See all endpoints in one place
- Check request/response shape quickly
- Use it to design test cases faster

## 4) Postman collection

Files:
- `postman/demo_api.postman_collection.json`
- `postman/local.postman_environment.json`
- `postman/data/products.csv`
- `postman/data/products.json`

Environment variables:
- `baseUrl`
- `accessToken`
- `refreshToken`
- `productId`
- `createdIds`
- `lastCreatedProductId`
- `importedNames`

Folders:
- A) Health
- B) Auth
- C) Products - Happy Path
- D) Products - Negative
- E) Security Basics (auth checks)
- F) Contract Checks (schema-like checks using JS)
- G) Performance Smoke (response time assertions)
- H) Data-Driven (Collection Runner)

Chaining and state:
- Login stores `accessToken` and `refreshToken`
- Create product stores `productId`
- Data-driven folder appends IDs to `createdIds`
- CSV import/download flow verifies each created product can be downloaded by ID

Contract checks (no external JS library):
- Product contract:
  - `id` integer
  - `name` string
  - `price` numeric or decimal string, and >= 0
  - `created_at` ISO date string
- Error contract:
  - `detail` string OR
  - field error arrays (example: `{"name": ["..."]}`)

## 5) Run Newman locally

Install dependencies:
```bash
npm install
```

Run baseline suite (folders A-G):
```bash
npm run test:api
```

Run smoke suite used by `wip` CI (folders A-C):
```bash
npm run test:api:smoke
```

Run data-driven suite (folder H):
```bash
npm run test:api:data
```

Run data-driven suite with JSON file:
```bash
npm run test:api:data:json
```

Run data-driven suite with 2 concurrent users:
```bash
npm run test:api:data:concurrent
```

Run with custom concurrent users:
```bash
./newman/run_data_concurrent.sh 2
```

Run load smoke (10 iterations, fail if avg > 300ms):
```bash
npm run test:api:load
```

Shell scripts:
```bash
chmod +x newman/run_newman.sh
./newman/run_newman.sh
```

```bash
chmod +x newman/run_load_smoke.sh
./newman/run_load_smoke.sh 10 300
```

Reports:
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

## 6) Run pytest locally

Install Python dependencies (inside web container it is already installed by Docker build):
```bash
docker compose exec web pytest -q
```

Run with coverage:
```bash
docker compose exec web pytest -q --cov=api --cov=app --cov-report=term-missing --cov-report=xml:/app/reports/coverage.xml
```

Run with HTML report:
```bash
docker compose exec web pytest -q -p pytest_html --html=/app/reports/pytest-report.html --self-contained-html
```

Run by test type:
```bash
docker compose exec web pytest -q -m unit
docker compose exec web pytest -q -m functional
docker compose exec web pytest -q -m integration
```

Test type examples:
- Unit test: serializer validation logic only (no API call)
- Functional test: endpoint behavior and status/body checks
- Integration test: auth + DB + API flow together

## 7) Run Playwright E2E (Admin UI)

Install browser once:
```bash
npx playwright install chromium
```

Run admin E2E tests:
```bash
npm run e2e:admin
```

Run in headed mode:
```bash
npm run e2e:admin:headed
```

Open Playwright HTML report:
```bash
npm run e2e:report
```

Playwright files:
- `playwright.config.js`
- `tests/e2e/global-setup.js`
- `tests/e2e/admin.spec.js`
- `tests/e2e/pages/login.page.js`
- `tests/e2e/pages/dashboard.page.js`
- `tests/e2e/pages/products.page.js`
- `tests/e2e/pages/users.page.js`
- `docs/playwright/admin_e2e_guide.md`

POM pattern:
- Test flow is in `admin.spec.js`
- UI actions/selectors are in page object files under `tests/e2e/pages/`

Selector examples used:
- `getByRole(...)`
- `getByLabel(...)`
- `getByText(...)`
- `locator('css-selector')`
- `locator('//xpath')`
- `locator(...).filter({ hasText: '...' })`

Playwright artifacts:
- `output/playwright/html-report/`
- `output/playwright/test-results/`

## 8) Run Locust performance test

Quick run:
```bash
npm run test:perf:locust:quick
```

Standard run:
```bash
npm run test:perf:locust
```

CSV import/download feature run with 2 concurrent users:
```bash
npm run test:perf:locust:data:2
```

Direct command (custom values):
```bash
docker compose exec -T web ./performance/run_locust.sh 20 5 1m http://localhost:8000 0.05
```

Locust UI mode (open `http://localhost:8089`):
```bash
docker compose exec web locust -f performance/locustfile.py --host http://localhost:8000 --web-port 8089
```

Note:
- Local browser access to the Django app uses `http://localhost:8001`
- The Locust command above runs inside the `web` container, so it still targets `http://localhost:8000` internally

Arguments:
1. users
2. spawn rate
3. run time
4. host
5. failure-ratio threshold

Locust files:
- `performance/locustfile.py`
- `performance/run_locust.sh`
- `postman/data/products.csv` (shared test data source)

Locust reports:
- `reports/locust-report.html`
- `reports/locust_stats.csv`
- `reports/locust_stats_history.csv`
- `reports/locust_failures.csv`

## 9) CI pipeline (GitHub Actions)

Workflow file:
- `.github/workflows/ci.yml`

Triggers:
- `push` to `wip`, `stag`, and `main`
- `pull_request` targeting `wip`, `stag`, and `main`

Branch strategy:
- `wip`: fast validation branch
- `stag`: full regression branch
- `main`: protected release branch

Recommended flow:
1. Push working changes to `wip`
2. CI runs fast checks only
3. Open PR from `wip` to `stag`
4. CI runs the full regression suite
5. Merge to `stag` only when all tests pass
6. Open PR from `stag` to `main`
7. CI runs the full regression suite again for release safety
8. Merge to `main` only when all checks pass and review is complete

`wip` CI flow:
1. Checkout code
2. Build and start Docker services
3. Wait for `/api/health`
4. Ensure demo user + seed data
5. Run `pytest -m "unit or integration"`
6. Run Newman smoke suite (`A`, `B`, `C`)
7. Upload WIP artifacts

`stag` and `main` CI flow:
1. Checkout code
2. Build and start Docker services
3. Wait for `/api/health`
4. Ensure demo user + seed data
5. Run full `pytest` with coverage
6. Run Playwright admin E2E
7. Run Newman baseline suite
8. Run Newman data-driven suite
9. Run concurrent Newman data-driven suite
10. Run Newman load smoke
11. Run Locust quick performance test
12. Run Locust CSV performance test
13. Upload full test reports and artifacts
14. Print Docker logs on failure
15. Shutdown containers

Recommended branch protection:
1. Protect `main` from direct pushes
2. Protect `stag` from direct pushes
3. Require PR review before merge to `stag` and `main`
4. Require status checks to pass before merge
5. Optionally require squash merge to keep history clean

GitHub branch protection setup:
1. Open your GitHub repository
2. Go to `Settings` -> `Branches`
3. Click `Add branch protection rule`
4. Add rule for `stag`
5. Enable:
   - `Require a pull request before merging`
   - `Require approvals`
   - `Require status checks to pass before merging`
   - Select the `CI / Stag/Main Full Regression` check
   - `Block force pushes`
   - `Do not allow bypassing the above settings` if your team wants strict control
6. Add another rule for `main`
7. Enable the same options for `main`
8. Optional: add a lighter rule for `wip`
9. For `wip`, you can require the `CI / WIP Validation` check if you want to keep shared work stable

## 10) Troubleshooting

### Port 8001 already used
- Stop that process or change port mapping in `docker-compose.yml`.

### Local Postgres already using 5432
- This is safe.
- Docker DB uses `5433` on host.

### DB not ready
Check logs:
```bash
docker compose logs db
docker compose logs web
```

### Migration issue
```bash
docker compose exec web python manage.py migrate
```

### Missing demo user or seed data
```bash
docker compose exec web python manage.py create_demo_user
docker compose exec web python manage.py seed_data
```

## 11) What this project covers
- Functional API test design
- Negative testing and error validation
- Auth/token workflow testing
- Contract testing
- Data-driven testing
- Smoke performance checks
- API load testing with Locust
- Admin UI E2E with Playwright
- Newman automation
- CI integration and reporting

## API Testing Notes

### Why test status/body/contract/performance
- Status code checks protocol behavior.
- Body checks functional correctness.
- Contract checks reduce integration break risk.
- Performance smoke checks catch obvious regressions.

### Typical API test strategy
1. Start with health and auth.
2. Cover CRUD happy path.
3. Add negative tests.
4. Add contract checks.
5. Add performance smoke checks.
6. Automate in CI with reports.

### Common pitfalls
- Flaky tests from shared data/state
- Token expiry in long runs
- Hardcoded IDs
- Environment drift between local and CI

### OWASP-inspired note
- Send unexpected payloads.
- API should return controlled `4xx`, not `500`.
- Do not expose internal stack traces.

## Project structure
```text
repo-root/
  docker-compose.yml
  Dockerfile
  .env.example
  requirements.txt
  manage.py
  app/
  api/
  postman/
    demo_api.postman_collection.json
    local.postman_environment.json
    data/
      products.csv
      products.json
  newman/
    run_newman.sh
    run_data_concurrent.sh
    run_load_smoke.sh
  performance/
    locustfile.py
    run_locust.sh
  tests/e2e/
    global-setup.js
    admin.spec.js
    pages/
      login.page.js
      dashboard.page.js
      products.page.js
      users.page.js
  docs/playwright/
    admin_e2e_guide.md
  output/playwright/
  reports/
  .github/workflows/ci.yml
  pytest.ini
  tests/
  docs/qa/
  README.md
```
