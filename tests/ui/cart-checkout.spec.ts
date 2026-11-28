import { test, expect, Page } from '@playwright/test';
import { loginAndExpectInventory, money, round2, userFor } from './helpers';

const badge = (page: Page) => page.locator('.shopping_cart_badge');

test.describe('Cart', () => {
  test.beforeEach(async ({ page }, testInfo) => {
    await loginAndExpectInventory(page, userFor(testInfo));
  });

  test('TC-UI-20 adding all 6 products updates the cart badge to 6', async ({ page }) => {
    const items = page.locator('.inventory_item');
    await expect(items).toHaveCount(6);
    const count = 6;
    for (let i = 0; i < count; i++) {
      await items.nth(i).locator('button').click();
    }
    await expect(badge(page)).toHaveText(String(count));
  });

  test('TC-UI-21 removing a product from the cart clears it', async ({ page }) => {
    await page.getByTestId('add-to-cart-sauce-labs-backpack').click();
    await expect(badge(page)).toHaveText('1');
    await page.locator('.shopping_cart_link').click();
    await expect(page.locator('.cart_item')).toHaveCount(1);
    await page.getByTestId('remove-sauce-labs-backpack').click();
    await expect(page.locator('.cart_item')).toHaveCount(0);
    await expect(badge(page)).toHaveCount(0);
  });

  test('TC-UI-22 cart keeps its items after "Continue Shopping"', async ({ page }) => {
    await page.getByTestId('add-to-cart-sauce-labs-bike-light').click();
    await page.locator('.shopping_cart_link').click();
    await page.locator('#continue-shopping').click();
    await expect(page).toHaveURL(/inventory\.html/);
    await expect(badge(page)).toHaveText('1');
  });
});

test.describe('Checkout', () => {
  test.beforeEach(async ({ page }, testInfo) => {
    await loginAndExpectInventory(page, userFor(testInfo));
    await page.getByTestId('add-to-cart-sauce-labs-backpack').click();
    await page.getByTestId('add-to-cart-sauce-labs-bike-light').click();
    await page.locator('.shopping_cart_link').click();
    await page.locator('#checkout').click();
  });

  test('TC-UI-23 complete an order: totals are correct and the cart is emptied', async ({ page }) => {
    await page.locator('#first-name').fill('Rina');
    await page.locator('#last-name').fill('Putri');
    await page.locator('#postal-code').fill('17113');
    await page.locator('#continue').click();
    await expect(page).toHaveURL(/checkout-step-two\.html/);

    // Item prices are the elements whose whole text is a price, e.g. "$29.99" (labels like "Tax: $3.20" are excluded).
    const priceCells = page.getByText(/^\$\d+\.\d{2}$/);
    await expect(priceCells).toHaveCount(2);
    const itemPrices = (await priceCells.allTextContents()).map(money);
    const subtotal = money(await page.locator('.summary_subtotal_label').textContent());
    const tax = money(await page.locator('.summary_tax_label').textContent());
    const total = money(await page.locator('.summary_total_label').textContent());

    expect(subtotal, 'item total = sum of item prices').toBe(round2(itemPrices.reduce((a, b) => a + b, 0)));
    expect(total, 'total = item total + tax').toBe(round2(subtotal + tax));

    await page.locator('#finish').click();
    await expect(page.locator('.complete-header')).toHaveText('Thank you for your order!');
    await expect(badge(page)).toHaveCount(0);
  });

  test('TC-UI-24 checkout requires first name', async ({ page }) => {
    await page.locator('#last-name').fill('Putri');
    await page.locator('#postal-code').fill('17113');
    await page.locator('#continue').click();
    await expect(page.getByTestId('error')).toContainText('First Name is required');
  });

  test('TC-UI-25 checkout requires last name', async ({ page }) => {
    await page.locator('#first-name').fill('Rina');
    await page.locator('#postal-code').fill('17113');
    await page.locator('#continue').click();
    await expect(page.getByTestId('error')).toContainText('Last Name is required');
  });

  test('TC-UI-26 checkout requires postal code', async ({ page }) => {
    await page.locator('#first-name').fill('Rina');
    await page.locator('#last-name').fill('Putri');
    await page.locator('#continue').click();
    await expect(page.getByTestId('error')).toContainText('Postal Code is required');
  });

  test('TC-UI-27 the last name field keeps what the user types', async ({ page }) => {
    await page.locator('#first-name').fill('Rina');
    await page.locator('#last-name').pressSequentially('Putri');
    await expect(page.locator('#first-name')).toHaveValue('Rina');
    await expect(page.locator('#last-name')).toHaveValue('Putri');
  });
});
