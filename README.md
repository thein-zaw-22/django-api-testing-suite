# Django API Testing Suite

A complete repository for API testing with Django, DRF, Postman, and Newman.

This project includes:
- Django + Django REST Framework API
- PostgreSQL with Docker Compose
- JWT auth with `djangorestframework-simplejwt`
- Product CRUD endpoints protected by Bearer token
- Postman collection + environment (with chaining and assertions)
- Newman automation with CLI + HTML + JUnit reports
- GitHub Actions workflow that runs Newman on push/PR

## Current version set (latest compatible stable)

- Python: `3.14.3` (Docker image `python:3.14.3-slim`)
- Django: `5.2.11`
- Django REST Framework: `3.16.1`
- SimpleJWT: `5.5.1`
- PostgreSQL: `18.1` (Docker image `postgres:18.1-alpine3.23`)
- Newman: `6.2.1`
- newman-reporter-htmlextra: `1.23.1`
- GitHub Actions:
  - `actions/checkout@v6`
  - `actions/setup-node@v6`
  - `actions/upload-artifact@v5`

Note: DRF `3.16.1` supports Django through `5.2`, so this project intentionally stays on Django `5.2.x` for compatibility.

## 1) Project overview

A practical API testing lab that demonstrates:
- API implementation basics
- authentication and authorization testing
- happy path + negative coverage
- contract-like assertions in Postman scripts
- performance smoke checks
- CI integration and test reporting artifacts

## 2) Run API locally (Docker)

### Prerequisites
- Docker + Docker Compose
- (Optional) Node.js 18+ for Newman local execution

### Start services
```bash
cp .env.example .env
docker compose up --build
```

API base URL:
- `http://localhost:8000`

### Docker Compose management commands

Most systems use `docker compose` (v2). If your machine uses legacy syntax, replace it with `docker-compose`.

Build images only:
```bash
docker compose build
```

Start existing containers (without rebuilding):
```bash
docker compose start
```

Start services and follow logs:
```bash
docker compose up
```

Start services in background:
```bash
docker compose up -d
```

Rebuild and start in background:
```bash
docker compose up --build -d
```

Stop running containers (keep containers/volumes):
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

Show container status:
```bash
docker compose ps
```

View logs:
```bash
docker compose logs -f
```

Restart services:
```bash
docker compose restart
```

### Local PostgreSQL note (no conflict)
- You can keep PostgreSQL running on your Mac at `localhost:5432`.
- This project publishes Docker PostgreSQL on host port `5433` (`5433:5432`), so it does not conflict with local `5432`.
- Django in Docker still connects internally using `db:5432`.

### Connect pgAdmin to Docker PostgreSQL
- Host: `localhost`
- Port: `5433`
- Database: `demo_db` (or your `POSTGRES_DB` value)
- Username: `demo_user` (or your `POSTGRES_USER` value)
- Password: `demo_pass` (or your `POSTGRES_PASSWORD` value)

Health check:
- `GET http://localhost:8000/api/health`

### What happens on startup
`entrypoint.sh` performs:
1. waits for PostgreSQL
2. runs Django migrations
3. creates/updates demo user (`demo` / `demo123`)
4. seeds 3 products (idempotent)
5. starts Django server

## 3) API endpoints

### Health
- `GET /api/health` -> `200 {"status":"ok"}`

### Auth
- `POST /api/auth/login`
  - request: `{"username":"demo","password":"demo123"}`
  - response `200`: `{"access":"...","refresh":"..."}`
  - wrong creds -> `401`
- `POST /api/auth/refresh`
  - request: `{"refresh":"..."}`
  - response `200`: `{"access":"..."}`

### Products (Bearer token required)
- `GET /api/products`
- `POST /api/products`
- `GET /api/products/:id`
- `PUT /api/products/:id`
- `PATCH /api/products/:id`
- `DELETE /api/products/:id`

Validation rules:
- `name`: required, min length 2
- `price`: required, numeric, `>= 0`

Expected status codes:
- `200`: GET/PUT/PATCH
- `201`: create
- `204`: delete
- `400`: validation errors
- `401`: missing/invalid token
- `404`: unknown product id

Error format is DRF-consistent, e.g.:
- `{"detail": "Authentication credentials were not provided."}`
- `{"name": ["This field is required."]}`

## 4) Postman collection

Files:
- `postman/demo_api.postman_collection.json`
- `postman/local.postman_environment.json`

Environment variables:
- `baseUrl` = `http://localhost:8000`
- `accessToken`
- `refreshToken`
- `productId`

Collection folders:
- A) Health
- B) Auth
- C) Products - Happy Path
- D) Products - Negative
- E) Security Basics (auth checks)
- F) Contract Checks (schema-like checks using JS)
- G) Performance Smoke (response time assertions)

Chaining implemented:
- Login test stores `accessToken` + `refreshToken`
- Create product stores `productId`
- Subsequent product requests use `productId`

Assertions included:
- status code checks
- body fields and type checks
- validation error checks
- response time thresholds
- unauthorized checks (401)
- unknown id checks (404)
- lightweight schema/contract checks in JS

## 5) Run Newman locally

### Option A: npm scripts (included)
```bash
npm install
npm run test:api
```

### Option B: shell script
```bash
chmod +x newman/run_newman.sh
./newman/run_newman.sh
```

Reports generated in:
- `reports/report.html`
- `reports/junit.xml`

If you prefer global install:
```bash
npm install -g newman newman-reporter-htmlextra
```

## 6) CI pipeline (GitHub Actions)

Workflow file:
- `.github/workflows/newman.yml`

Triggers:
- `push`
- `pull_request`

Pipeline steps:
1. checkout
2. build and run `docker compose`
3. wait for `/api/health`
4. ensure demo user + seed data
5. install Newman dependencies
6. run Postman suite via Newman
7. upload reports as artifacts
8. print logs on failure + shutdown containers

## 7) Troubleshooting

### Port conflict (`8000` already used)
- Stop the conflicting process or change host port mapping in `docker-compose.yml`.

### Local Postgres already using `5432`
- This is expected and safe with the current compose file.
- Docker DB is mapped to `5433`, so your local `5432` remains available.

### DB not ready / connection errors
- Startup already includes retry/wait logic in `entrypoint.sh`.
- Check container logs:
```bash
docker compose logs db
docker compose logs web
```

### Migration issues
- Re-run explicitly:
```bash
docker compose exec web python manage.py migrate
```

### Demo user or seed data missing
```bash
docker compose exec web python manage.py create_demo_user
docker compose exec web python manage.py seed_data
```

## 8) What this project covers

- Test scenarios: happy path, negative, auth, and boundary checks
- Auth/token flow: login, refresh, and bearer enforcement
- Request chaining/state: capture token and product id across requests
- Automation: Newman CLI execution for repeatable runs
- CI: pipeline execution on every push and pull request
- Reporting: HTML report for humans and JUnit XML for CI tools
- Troubleshooting focus: quick pinpoint via status, contract, performance, and security checks

## API Testing Notes

### Why test status/body/contract/performance
- Status code validates protocol-level behavior (success/failure classification).
- Body assertions validate functional correctness and business response shape.
- Contract checks protect integrations from schema drift.
- Performance smoke checks catch obvious regressions early.

### Typical API test strategy
1. Start with health + auth prerequisites.
2. Cover core CRUD happy paths.
3. Add negative tests (validation, not found, unauthorized).
4. Add contract checks for key objects and errors.
5. Add lightweight performance/security smoke assertions.
6. Automate in CI and publish reports.

### Common pitfalls
- Flaky tests from shared mutable data or ordering assumptions.
- Weak isolation when re-running tests against dirty environments.
- Token expiration issues causing intermittent failures.
- Hardcoded IDs without setup/chaining.

### OWASP-inspired notes
- Send malicious-like payloads (unexpected strings, long input, special chars).
- API should return controlled `4xx` errors, not `500`.
- Error responses should not leak stack traces or internals.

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
  newman/
    run_newman.sh
  reports/
  .github/workflows/newman.yml
  README.md
```
