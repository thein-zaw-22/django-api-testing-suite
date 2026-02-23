const { test, expect } = require('@playwright/test');
const { DashboardPage } = require('./pages/dashboard.page');
const { ProductsPage } = require('./pages/products.page');
const { UsersPage } = require('./pages/users.page');

function uniqueName(prefix = 'PW Product') {
  return `${prefix} ${Date.now()}-${Math.floor(Math.random() * 10000)}`;
}

test.describe('Django Admin E2E (POM)', () => {
  test('dashboard and navigation are visible', async ({ page }) => {
    const dashboard = new DashboardPage(page);

    await dashboard.goto();
    await dashboard.assertLoaded();

    await expect(page.getByRole('link', { name: /Users/i })).toBeVisible();
    await expect(page.getByRole('link', { name: /Products/i })).toBeVisible();
  });

  test('create, edit, search, and delete Product from Admin UI', async ({ page }) => {
    const products = new ProductsPage(page);
    const productName = uniqueName();
    const updatedName = `${productName} Updated`;

    await products.goto();

    await products.addProduct(productName, '12.50');
    await expect(products.rowByName(productName)).toBeVisible();

    await products.search(productName);
    await expect(products.rowByName(productName)).toBeVisible();

    await products.openProduct(productName);
    await products.updateProduct(updatedName, '99.99');
    await expect(products.rowByName(updatedName)).toBeVisible();

    await products.openProduct(updatedName);
    await products.deleteCurrentProduct();
  });

  test('validation error appears for missing required fields', async ({ page }) => {
    const products = new ProductsPage(page);
    await products.validateRequiredFields();
  });

  test('selector examples for learning (role, label, text, css, xpath, filter)', async ({ page }) => {
    const dashboard = new DashboardPage(page);
    const users = new UsersPage(page);
    const products = new ProductsPage(page);

    await dashboard.goto();

    await expect(page.getByRole('link', { name: /Products/i })).toBeVisible();
    await expect(page.getByText('Site administration')).toBeVisible();

    const productsLinkByCss = page.locator('a[href="/admin/api/product/"]').first();
    await expect(productsLinkByCss).toBeVisible();

    const productsLinkByXpath = page.locator('//a[contains(@href, "/admin/api/product/")]').first();
    await expect(productsLinkByXpath).toBeVisible();

    await products.goto();
    await products.search('Notebook');

    const rows = page.locator('tbody tr');
    await expect(rows.first()).toBeVisible();

    const notebookRow = rows.filter({ hasText: 'Notebook' });
    await expect(notebookRow.first()).toBeVisible();

    await users.goto();
    await users.assertListVisible();
    await users.search('admin');
    await users.assertUserVisible('admin');
  });
});
