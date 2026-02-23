const { expect } = require('@playwright/test');

class ProductsPage {
  constructor(page) {
    this.page = page;
  }

  async goto() {
    await this.page.goto('/admin/api/product/');
  }

  async addProduct(name, price) {
    await this.page.getByRole('link', { name: 'Add product' }).click();
    await this.page.getByLabel('Name:').fill(name);
    await this.page.locator('#id_price').fill(String(price));
    await this.page.getByRole('button', { name: 'Save', exact: true }).click();
    await expect(this.page.locator('.messagelist .success')).toContainText('was added successfully');
  }

  async search(name) {
    await this.page.locator('#searchbar').fill(name);
    await this.page.locator('input[value="Search"]').click();
  }

  rowByName(name) {
    return this.page.locator('tbody tr').filter({ hasText: name }).first();
  }

  async openProduct(name) {
    await this.rowByName(name).locator('th a').first().click();
  }

  async updateProduct(name, price) {
    await this.page.getByLabel('Name:').fill(name);
    await this.page.locator('#id_price').fill(String(price));
    await this.page.getByRole('button', { name: 'Save', exact: true }).click();
    await expect(this.page.locator('.messagelist .success')).toContainText('was changed successfully');
  }

  async deleteCurrentProduct() {
    await this.page.getByRole('link', { name: 'Delete' }).click();
    await this.page.locator('input[type="submit"][value*="Yes"]').click();
    await expect(this.page.locator('.messagelist .success')).toContainText('was deleted successfully');
  }

  async validateRequiredFields() {
    await this.page.goto('/admin/api/product/add/');
    await this.page.getByRole('button', { name: 'Save', exact: true }).click();
    await expect(this.page.locator('.errornote')).toContainText('Please correct the errors below');
    await expect(this.page.locator('#id_name')).toHaveAttribute('required', '');
  }
}

module.exports = { ProductsPage };
