# Playwright Admin UI E2E Guide

This guide explains the Playwright setup in this project.

## Purpose
- Run real browser E2E tests for Django Admin UI
- Validate user flow for product and user management
- Learn robust selector patterns and POM structure

## POM Structure (Page Object Model)
- `tests/e2e/pages/login.page.js`
- `tests/e2e/pages/dashboard.page.js`
- `tests/e2e/pages/products.page.js`
- `tests/e2e/pages/users.page.js`

## Test Files
- `tests/e2e/global-setup.js` (login + storage state)
- `tests/e2e/admin.spec.js` (calls page objects)

## Main Playwright Features Used
- `globalSetup` for login and saved auth state
- `storageState` reuse for faster tests
- `test.describe` and test isolation
- `expect` assertions
- Retry, trace, screenshot, video on failure
- HTML report output

## Selector Types Used
- Role selectors: `getByRole`
- Label selectors: `getByLabel`
- Text selectors: `getByText`
- CSS locator: `locator('a[href="..."]')`
- XPath locator: `locator('//a[...]')`
- Filtered locator: `locator(...).filter({ hasText: '...' })`

## Why these selectors
- Prefer role/label/text first (stable and readable)
- Use CSS/XPath when semantic selectors are not enough
- Use filtered locators for table rows and repeated elements

## Run Commands
Install dependencies:
```bash
npm install
```

Install browser:
```bash
npx playwright install chromium
```

Run admin E2E tests:
```bash
npm run e2e:admin
```

Run headed mode:
```bash
npm run e2e:admin:headed
```

Open Playwright report:
```bash
npm run e2e:report
```

## Environment Variables
- `BASE_URL` (default: `http://localhost:8000`)
- `ADMIN_USERNAME` (default: `admin`)
- `ADMIN_PASSWORD` (default: `admin123`)

## Notes
- Start server before E2E tests.
- Auth session file is at `output/playwright/.auth/admin.json`.
- Artifacts are in `output/playwright/`.
