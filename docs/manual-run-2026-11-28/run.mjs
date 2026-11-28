// Scripted run of manual cases TC-UI-31, 32, 33 on Sauce Demo (standard_user) in Playwright's Chromium, Firefox and WebKit.
// Usage (from repo root): node docs/manual-run-2026-11-28/run.mjs <output-dir> [31|32|33|tab]
// Note: WebKit here is Playwright's build, not Safari. Real Safari was NOT tested.
import { chromium, firefox, webkit } from '@playwright/test';
import fs from 'node:fs';

const OUT = process.argv[2];
fs.mkdirSync(OUT, { recursive: true });
const BASE = 'https://www.saucedemo.com';
const engines = { chromium, firefox, webkit };
const log = [];
const rec = (b, tc, step, ok, detail = '') => {
  log.push({ b, tc, step, ok, detail });
  console.log(`${ok ? 'PASS' : 'FAIL'} [${b}] ${tc} ${step} ${detail}`);
};
const money = (t) => Number((t.match(/\$\s*([0-9]+(?:\.[0-9]{1,2})?)/) || [])[1]);

async function tc31(b, page) {
  const T = 'TC-UI-31';
  // 01 login
  await page.goto(BASE);
  await page.fill('#user-name', 'standard_user');
  await page.fill('#password', 'secret_sauce');
  await page.click('#login-button');
  await page.waitForURL(/inventory\.html/);
  rec(b, T, 'TC-01 login opens Products', true, page.url());
  // 10 products
  await page.waitForSelector('.inventory_item');
  await page.waitForLoadState('load');
  await page.waitForFunction(() => [...document.images].every((i) => i.complete), null, { timeout: 15000 });
  const n = await page.locator('.inventory_item').count();
  const imgs = await page.$$eval('.inventory_item img', (els) => els.map((i) => i.complete && i.naturalWidth > 0));
  const prices = await page.$$eval('.inventory_item_price', (e) => e.map((x) => x.textContent));
  rec(b, T, 'TC-10 6 products with name/price/image', n === 6 && imgs.every(Boolean) && prices.every((p) => /^\$\d/.test(p)), `items=${n} imgsLoaded=${imgs.filter(Boolean).length}`);
  const vp = page.viewportSize();
  const sw = await page.evaluate(() => document.documentElement.scrollWidth);
  rec(b, T, 'layout: no horizontal overflow', sw <= vp.width, `scrollWidth=${sw} viewport=${vp.width}`);
  await page.screenshot({ path: `${OUT}/TC-UI-31_${b}_inventory.png`, fullPage: true });
  // 20 add all
  const btns = page.locator('button[data-test^="add-to-cart"]');
  const cnt = await btns.count();
  for (let i = 0; i < cnt; i++) await page.locator('button[data-test^="add-to-cart"]').first().click();
  const badge = await page.textContent('.shopping_cart_badge');
  const removes = await page.locator('button[data-test^="remove"]').count();
  rec(b, T, 'TC-20 badge=6 and 6 Remove buttons', badge === '6' && removes === 6, `badge=${badge} remove=${removes}`);
  // 23 checkout with Backpack + Bike Light
  await page.click('[data-test="shopping-cart-link"]');
  for (const id of ['sauce-labs-fleece-jacket', 'sauce-labs-onesie', 'test.allthethings()-t-shirt-(red)', 'sauce-labs-bolt-t-shirt']) {
    await page.click(`[data-test="remove-${id}"]`);
  }
  const left = await page.locator('.cart_item').count();
  await page.click('[data-test="checkout"]');
  await page.fill('[data-test="firstName"]', 'Test');
  await page.fill('[data-test="lastName"]', 'User');
  await page.fill('[data-test="postalCode"]', '12345');
  await page.click('[data-test="continue"]');
  await page.waitForURL(/checkout-step-two/);
  const sub = money(await page.textContent('.summary_subtotal_label'));
  const tax = money(await page.textContent('.summary_tax_label'));
  const tot = money(await page.textContent('.summary_total_label'));
  const items = (await page.$$eval('.inventory_item_price', (e) => e.map((x) => Number(x.textContent.replace('$', ''))))).reduce((a, c) => a + c, 0);
  const okTot = Math.abs(items - sub) < 0.005 && Math.abs(sub + tax - tot) < 0.005;
  rec(b, T, 'TC-23 totals correct', left === 2 && okTot, `cartItems=${left} items=${items.toFixed(2)} sub=${sub} tax=${tax} total=${tot}`);
  await page.screenshot({ path: `${OUT}/TC-UI-31_${b}_checkout-overview.png`, fullPage: true });
  await page.click('[data-test="finish"]');
  const done = await page.textContent('.complete-header');
  rec(b, T, 'order completes', /thank you/i.test(done), done);
}

const SIG = (e) => { const s = getComputedStyle(e); return [s.outlineStyle, s.outlineWidth, s.outlineColor, s.boxShadow, s.borderTopColor, s.borderBottomColor, s.backgroundColor, s.color, s.textDecorationLine, s.transform].join('|'); };
async function focusInfo(page) {
  return page.evaluate((sigSrc) => {
    const sig = eval(sigSrc);
    const e = document.activeElement;
    if (!e || e === document.body) return null;
    const focused = sig(e);
    const s = getComputedStyle(e);
    const c = e.cloneNode(true);
    c.removeAttribute('id');
    e.parentNode.insertBefore(c, e);
    const blurred = sig(c);
    c.remove();
    return { tag: e.tagName, dt: e.getAttribute('data-test') || e.id || '', changed: focused !== blurred, outlineDesc: `${s.outlineStyle} ${s.outlineWidth}` };
  }, SIG.toString());
}

async function tabTo(page, dt, max = 40, key = 'Tab') {
  if (page.context().browser().browserType().name() === 'webkit') key = key.replace('Tab', 'Alt+Tab').replace('Shift+Alt+Tab', 'Alt+Shift+Tab');
  for (let i = 1; i <= max; i++) {
    await page.keyboard.press(key);
    const f = await focusInfo(page);
    if (f && f.dt === dt) return { presses: i, f };
  }
  return null;
}

async function tc32(b, page) {
  const T = 'TC-UI-32';
  const focusNotes = [];
  await page.goto(BASE);
  const steps = [];
  const go = async (dt, label, act, key = 'Tab') => {
    const r = await tabTo(page, dt, 40, key);
    if (!r) { rec(b, T, `reach ${label} by Tab`, false, 'not reachable within 40 Tab presses'); throw new Error('unreachable ' + label); }
    const visible = r.f.changed;
    focusNotes.push(`${label}: tabs=${r.presses} focusVisible=${visible} (outline: ${r.f.outlineDesc})`);
    rec(b, T, `reach ${label} by Tab`, true, `presses=${r.presses} visibleIndicator=${visible}`);
    if (['login-button','add-to-cart-sauce-labs-backpack','checkout','continue','finish'].includes(dt)) await page.screenshot({ path: `${OUT}/TC-UI-32_${b}_focus-${dt}.png` });
    await act();
  };
  await go('username', 'username field', async () => page.keyboard.type('standard_user'));
  await go('password', 'password field', async () => page.keyboard.type('secret_sauce'));
  try {
    await go('login-button', 'Login button', async () => page.keyboard.press('Enter'));
  } catch {
    // Tab did not reach the button (WebKit/Safari default); a keyboard user can still press Enter in the password field.
    await page.goto(BASE);
    await go('username', 'username field (retry)', async () => page.keyboard.type('standard_user'));
    await go('password', 'password field (retry)', async () => { await page.keyboard.type('secret_sauce'); await page.keyboard.press('Enter'); });
    focusNotes.push('Login button NOT reachable by Tab; login submitted via Enter in password field');
  }
  await page.waitForSelector('.inventory_item', { timeout: 8000 }).catch(() => {});
  rec(b, T, 'login via keyboard', /inventory\.html/.test(page.url()), page.url());
  await go('add-to-cart-sauce-labs-backpack', 'Add to cart (Backpack)', async () => page.keyboard.press('Enter'));
  await page.waitForSelector('.shopping_cart_badge', { timeout: 3000 }).catch(() => {});
  const badge = await page.textContent('.shopping_cart_badge').catch(() => null);
  rec(b, T, 'add to cart via Enter', badge === '1', `badge=${badge}`);
  try {
    await go('shopping-cart-link', 'cart link (Shift+Tab)', async () => page.keyboard.press('Enter'), 'Shift+Tab');
  } catch {
    // Workaround so the rest of the flow can still be assessed: open the cart by URL (NOT keyboard-only).
    await page.goto(BASE + '/cart.html');
    focusNotes.push('Cart link NOT reachable by keyboard; continued via direct URL /cart.html (workaround)');
  }
  await page.waitForSelector('.cart_list');
  await go('checkout', 'Checkout button', async () => page.keyboard.press('Enter'));
  await page.waitForSelector('[data-test="firstName"]');
  await go('firstName', 'first name', async () => page.keyboard.type('Test'));
  await go('lastName', 'last name', async () => page.keyboard.type('User'));
  await go('postalCode', 'postal code', async () => page.keyboard.type('12345'));
  await go('continue', 'Continue', async () => page.keyboard.press('Enter'));
  await page.waitForSelector('.summary_info');
  await go('finish', 'Finish', async () => page.keyboard.press('Enter'));
  const done = await page.textContent('.complete-header').catch(() => '');
  rec(b, T, 'order completed with keyboard only', /thank you/i.test(done), done);
  fs.writeFileSync(`${OUT}/TC-UI-32_${b}_focus.txt`, focusNotes.join('\n') + '\n');
}

async function tc33(b, page) {
  const T = 'TC-UI-33';
  await page.goto(BASE);
  await page.fill('#user-name', 'standard_user');
  await page.fill('#password', 'secret_sauce');
  await page.click('#login-button');
  await page.waitForURL(/inventory\.html/);
  await page.click('[data-test="add-to-cart-sauce-labs-backpack"]');
  await page.click('[data-test="add-to-cart-sauce-labs-bike-light"]');
  rec(b, T, 'precondition: 2 items in cart', (await page.textContent('.shopping_cart_badge')) === '2');
  await page.click('#react-burger-menu-btn');
  await page.click('#reset_sidebar_link');
  await page.waitForTimeout(500);
  const badgeAfter = await page.locator('.shopping_cart_badge').count();
  const removeAfter = await page.locator('button[data-test^="remove"]').count();
  rec(b, T, 'badge removed (no reload)', badgeAfter === 0, `badges=${badgeAfter}`);
  rec(b, T, 'buttons back to Add to cart (no reload)', removeAfter === 0, `removeButtons=${removeAfter}`);
  await page.screenshot({ path: `${OUT}/TC-UI-33_${b}_after-reset.png` });
  await page.reload();
  const removeReload = await page.locator('button[data-test^="remove"]').count();
  const badgeReload = await page.locator('.shopping_cart_badge').count();
  rec(b, T, 'state after reload', removeReload === 0 && badgeReload === 0, `removeButtons=${removeReload} badges=${badgeReload}`);
}

async function tabOrder(b, page) {
  await page.goto(BASE);
  await page.fill('#user-name', 'standard_user');
  await page.fill('#password', 'secret_sauce');
  await page.click('#login-button');
  await page.waitForSelector('.inventory_item');
  const seen = [];
  for (let i = 1; i <= 40; i++) {
    await page.keyboard.press(b === 'webkit' ? 'Alt+Tab' : 'Tab');
    const r = await page.evaluate(() => { const e = document.activeElement; return e === document.body ? 'BODY' : `${e.tagName.toLowerCase()}[${e.getAttribute('data-test') || e.id || ''}]`; });
    seen.push(r);
    if (r === 'BODY') break;
  }
  const hasCart = seen.includes('a[shopping-cart-link]');
  fs.writeFileSync(`${OUT}/TC-UI-32_${b}_tab-order-inventory.txt`, `Tab order on Products page (${b}):\n` + seen.map((x, i) => `${i + 1}. ${x}`).join('\n') + `\n\nCart link in tab order: ${hasCart}\n`);
  rec(b, 'TC-UI-32', 'cart link is in Tab order of Products page', hasCart, seen.join(' > '));
}

for (const [b, eng] of Object.entries(engines)) {
  for (const [name, fn] of [['31', tc31], ['32', tc32], ['33', tc33], ['tab', tabOrder]].filter(([n]) => !process.argv[3] || process.argv[3] === n)) {
    const browser = await eng.launch();
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 } });
    const page = await ctx.newPage();
    page.setDefaultTimeout(10000);
    try { await fn(b, page); } catch (e) { rec(b, 'TC-UI-' + (name === 'tab' ? '32' : name), 'ABORTED', false, e.message.split('\n')[0]); await page.screenshot({ path: `${OUT}/ERR_${b}_${name}.png` }).catch(() => {}); }
    await browser.close();
  }
}
fs.writeFileSync(`${OUT}/results.json`, JSON.stringify(log, null, 2));
