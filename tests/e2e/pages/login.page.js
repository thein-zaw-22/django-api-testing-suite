class LoginPage {
  constructor(page) {
    this.page = page;
  }

  async goto(baseURL = '') {
    const url = baseURL ? `${baseURL}/admin/login/` : '/admin/login/';
    await this.page.goto(url);
  }

  async login(username, password) {
    await this.page.getByLabel('Username:').fill(username);
    await this.page.getByLabel('Password:').fill(password);
    await this.page.getByRole('button', { name: 'Log in' }).click();
    await this.page.waitForURL('**/admin/**');
  }
}

module.exports = { LoginPage };
