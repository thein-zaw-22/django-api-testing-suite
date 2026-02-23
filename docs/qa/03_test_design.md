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
- Unit serializer validation checks pass
- Integration auth + DB + CRUD flow passes
- Admin UI E2E passes (dashboard, product CRUD, user search)

## Key Assertions
- Status code assertion
- Field existence assertion
- Type assertion
- Value/range assertion
- Response time assertion
- Contract assertion
- Documentation endpoint reachability assertion
- Admin UI flow assertion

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
- File: `postman/data/products.json`
- 5 payload rows
- Request uses `{{name}}` and `{{price}}`
- Save created IDs in `createdIds`
- Save last ID in `lastCreatedProductId`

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

## Automation Design
- Baseline run uses Postman folders A-G
- Data-driven run uses folder H only
- Load smoke script runs folder G for N iterations
- Load script fails when average response time > threshold
- Pytest run covers unit, functional, integration
- Playwright run covers admin UI E2E via POM
