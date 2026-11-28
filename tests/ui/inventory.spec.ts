import { test, expect } from '@playwright/test';
import { loginAndExpectInventory, money, userFor } from './helpers';

test.describe('Inventory', () => {
  test.beforeEach(async ({ page }, testInfo) => {
    await loginAndExpectInventory(page, userFor(testInfo));
  });

  test('TC-UI-10 product list shows 6 products with name, price and image', async ({ page }) => {
    const items = page.locator('.inventory_item');
    await expect(items).toHaveCount(6);
    for (const item of await items.all()) {
      await expect(item.locator('.inventory_item_name')).not.toBeEmpty();
      await expect(item.locator('.inventory_item_price')).toContainText('$');
      await expect(item.locator('img.inventory_item_img, .inventory_item_img img').first()).toBeVisible();
    }
  });

  test('TC-UI-11 every product shows its own image', async ({ page }) => {
    const sources = await page
      .locator('.inventory_item img')
      .evaluateAll((imgs) => imgs.map((img) => (img as HTMLImageElement).getAttribute('src')));
    expect(sources).toHaveLength(6);
    expect(new Set(sources).size, `image sources: ${sources.join(', ')}`).toBe(6);
  });

  test('TC-UI-12 sort by name Z to A', async ({ page }) => {
    await page.locator('.product_sort_container').selectOption('za');
    const names = await page.locator('.inventory_item_name').allTextContents();
    const expected = [...names].sort((a, b) => b.localeCompare(a));
    expect(names).toEqual(expected);
  });

  test('TC-UI-13 sort by price low to high', async ({ page }) => {
    await page.locator('.product_sort_container').selectOption('lohi');
    const prices = (await page.locator('.inventory_item_price').allTextContents()).map(money);
    expect(prices).toEqual([...prices].sort((a, b) => a - b));
  });

  test('TC-UI-14 sort by price high to low', async ({ page }) => {
    await page.locator('.product_sort_container').selectOption('hilo');
    const prices = (await page.locator('.inventory_item_price').allTextContents()).map(money);
    expect(prices).toEqual([...prices].sort((a, b) => b - a));
  });

  test('TC-UI-15 opening a product shows the same product on the detail page', async ({ page }) => {
    const names = await page.locator('.inventory_item_name').allTextContents();
    expect(names).toHaveLength(6);
    for (let i = 0; i < names.length; i++) {
      await page.locator('.inventory_item_name').nth(i).click();
      await expect(page.locator('.inventory_details_name'), `clicked "${names[i]}"`).toHaveText(names[i]);
      await page.locator('#back-to-products').click();
    }
  });
});
