import { test, expect } from '@playwright/test';
import { login, PASSWORD } from './helpers';

// Login rules do not depend on the logged-in user, so this file only runs in the standard_user project
// (see testIgnore in playwright.config.ts).

test.describe('Login', () => {
  test('TC-UI-01 valid credentials open the Products page', async ({ page }) => {
    await login(page, 'standard_user');
    await expect(page).toHaveURL(/inventory\.html/);
    await expect(page.locator('.title')).toHaveText('Products');
  });

  test('TC-UI-02 locked-out user sees a lockout message', async ({ page }) => {
    await login(page, 'locked_out_user');
    await expect(page.getByTestId('error')).toContainText('this user has been locked out');
    await expect(page).not.toHaveURL(/inventory\.html/);
  });

  test('TC-UI-03 wrong password is rejected', async ({ page }) => {
    await login(page, 'standard_user', 'wrong_password');
    await expect(page.getByTestId('error')).toContainText('Username and password do not match');
  });

  test('TC-UI-04 empty username shows a required-field error', async ({ page }) => {
    await login(page, '', PASSWORD);
    await expect(page.getByTestId('error')).toContainText('Username is required');
  });

  test('TC-UI-05 empty password shows a required-field error', async ({ page }) => {
    await login(page, 'standard_user', '');
    await expect(page.getByTestId('error')).toContainText('Password is required');
  });

  test('TC-UI-06 inventory page cannot be opened without logging in', async ({ page }) => {
    await page.goto('/inventory.html');
    await expect(page.locator('#login-button')).toBeVisible();
    await expect(page.getByTestId('error')).toContainText('when you are logged in');
  });

  test('TC-UI-07 logout returns to the login page and ends the session', async ({ page }) => {
    await login(page, 'standard_user');
    await page.locator('#react-burger-menu-btn').click();
    await page.locator('#logout_sidebar_link').click();
    await expect(page.locator('#login-button')).toBeVisible();
    await page.goto('/inventory.html');
    await expect(page.locator('#login-button')).toBeVisible();
  });
});
