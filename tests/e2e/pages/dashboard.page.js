class DashboardPage {
  constructor(page) {
    this.page = page;
  }

  async goto() {
    await this.page.goto('/admin/');
  }

  async assertLoaded() {
    await this.page.getByRole('heading', { name: 'Site administration' }).waitFor();
  }

  async openProducts() {
    await this.page.goto('/admin/api/product/');
  }

  async openUsers() {
    await this.page.goto('/admin/auth/user/');
  }
}

module.exports = { DashboardPage };
