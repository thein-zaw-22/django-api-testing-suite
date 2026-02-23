const { expect } = require('@playwright/test');

class UsersPage {
  constructor(page) {
    this.page = page;
  }

  async goto() {
    await this.page.goto('/admin/auth/user/');
  }

  async assertListVisible() {
    await expect(this.page.getByRole('heading', { name: /Select user to change/i })).toBeVisible();
  }

  async search(username) {
    await this.page.locator('#searchbar').fill(username);
    await this.page.locator('input[value="Search"]').click();
  }

  async assertUserVisible(username) {
    await expect(this.page.locator('tbody tr').filter({ hasText: username }).first()).toBeVisible();
  }
}

module.exports = { UsersPage };
