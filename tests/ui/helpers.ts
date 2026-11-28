import { Page, TestInfo, expect } from '@playwright/test';

export const PASSWORD = 'secret_sauce';

/** The Sauce Demo user this project runs as (see playwright.config.ts). */
export function userFor(testInfo: TestInfo): string {
  return (testInfo.project.metadata as { user?: string }).user ?? 'standard_user';
}

export async function login(page: Page, username: string, password = PASSWORD) {
  await page.goto('/');
  await page.locator('#user-name').fill(username);
  await page.locator('#password').fill(password);
  await page.locator('#login-button').click();
}

export async function loginAndExpectInventory(page: Page, username: string) {
  await login(page, username);
  await expect(page).toHaveURL(/inventory\.html/);
  // Wait for the product list to render before tests read it (count()/allTextContents() do not wait).
  await expect(page.locator('.inventory_item')).toHaveCount(6);
}

/** "$29.99" or "Item total: $39.98" → 29.99 / 39.98 */
export function money(text: string | null): number {
  const match = (text ?? '').match(/\$?\s*([0-9]+(?:\.[0-9]{1,2})?)/);
  if (!match) throw new Error(`No amount found in "${text}"`);
  return Number(match[1]);
}

export const round2 = (n: number) => Math.round(n * 100) / 100;
