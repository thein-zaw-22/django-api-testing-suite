# Test Design

## Document Info
- Project: Django API Testing Suite
- Version: 1.0
- Date: 2026-02-22

## Design Method
- Endpoint-based API test design
- Use happy path + negative path + security path
- Add contract checks for response shape
- Add response-time smoke checks
- Use data-driven iteration for create API
- Use Playwright E2E (JavaScript) with Page Object Model (POM)
- Use Locust for multi-user API performance flow

## Scenario List
- Health returns 200 and `status=ok`
- OpenAPI schema and docs endpoints are reachable
- Login success returns access/refresh token
- Login failure returns 401
- Refresh returns new access token
- Product list/create/detail/update/patch/delete works with token
- Missing/invalid fields return 400
- Missing/invalid token returns 401
- Unknown product ID returns 404
- Product contract fields and types are valid
- Error contract is `detail` or field arrays
- Performance smoke thresholds pass
- Data-driven create passes for all rows
- Data-driven create + download validation passes for all rows
- Unit serializer validation checks pass
- Integration auth + DB + CRUD flow passes
- Admin UI E2E passes (dashboard, product CRUD, user search)
- Locust run passes configured failure-ratio threshold

## Key Assertions
- Status code assertion
- Field existence assertion
- Type assertion
- Value/range assertion
- Response time assertion
- Contract assertion
- Documentation endpoint reachability assertion
- Admin UI flow assertion
- Load run failure-ratio threshold assertion

## Contract Rules
### Product Contract
- `id`: integer
- `name`: string, length >= 2
- `price`: number or decimal string, >= 0
- `created_at`: ISO date format

### Error Contract
- Either `detail` string
- Or field error arrays (`{"field": ["..."]}`)

## Data-Driven Design
- Default file: `postman/data/products.csv`
- Optional file: `postman/data/products.json`
- 5 payload rows
- Request uses `{{name}}` and `{{price}}`
- Save created IDs in `createdIds`
- Save last ID in `lastCreatedProductId`
- Save imported names in `importedNames`
- Download request validates created product by `lastCreatedProductId`

## Playwright E2E Design (JavaScript POM)
- Spec file: `tests/e2e/admin.spec.js`
- Page objects:
  - `tests/e2e/pages/login.page.js`
  - `tests/e2e/pages/dashboard.page.js`
  - `tests/e2e/pages/products.page.js`
  - `tests/e2e/pages/users.page.js`
- Setup: `tests/e2e/global-setup.js` (admin login + storageState)
- Selector strategy:
  - Prefer role/label/text
  - Use CSS/XPath only where needed
  - Use filtered table row locators for stable selection

## Locust Performance Design
- File: `performance/locustfile.py`
- User model: authenticated API user
- Weighted tasks:
  - health
  - products list
  - create/patch/delete product flow
  - CSV import/create + download validation flow
- Token handling:
  - login on start
  - refresh on 401
- Runner: `performance/run_locust.sh`
- Output:
  - HTML summary report
  - CSV stats history
- Gate:
  - fail when aggregated failure ratio is above threshold
- UI mode:
  - `docker compose exec web locust -f performance/locustfile.py --host http://localhost:8000 --web-port 8089` (container-internal app port)

## Automation Design
- Baseline run uses Postman folders A-G
- Data-driven run uses folder H only
- Load smoke script runs folder G for N iterations
- Load smoke script fails when average response time > threshold
- Pytest run covers unit, functional, integration
- Playwright run covers admin UI E2E via POM
- Locust run covers API load and failure-ratio gate
