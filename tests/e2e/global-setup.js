const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('@playwright/test');
const { LoginPage } = require('./pages/login.page');

module.exports = async () => {
  const baseURL = process.env.BASE_URL || 'http://localhost:8000';
  const username = process.env.ADMIN_USERNAME || 'admin';
  const password = process.env.ADMIN_PASSWORD || 'admin123';

  const authDir = path.resolve('output/playwright/.auth');
  fs.mkdirSync(authDir, { recursive: true });

  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  const loginPage = new LoginPage(page);

  await loginPage.goto(baseURL);
  await loginPage.login(username, password);
  await page.context().storageState({ path: path.join(authDir, 'admin.json') });

  await browser.close();
};
