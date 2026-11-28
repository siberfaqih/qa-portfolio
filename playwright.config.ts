import { defineConfig, devices } from '@playwright/test';

/**
 * Sauce Demo E2E suite.
 *
 * The same specs run as different users:
 * - standard_user          → regression suite, expected to pass
 * - standard_user-mobile   → same flows on a mobile viewport (Pixel 5)
 * - problem_user           → defect-detection run; failures here are logged as bugs
 */
export default defineConfig({
  testDir: './tests/ui',
  timeout: 30_000,
  expect: { timeout: 7_000 },
  fullyParallel: true,
  retries: 0,
  reporter: [
    ['list'],
    ['html', { outputFolder: 'reports/ui', open: 'never' }],
    ['json', { outputFile: 'reports/ui/results.json' }],
  ],
  use: {
    baseURL: 'https://www.saucedemo.com',
    screenshot: 'only-on-failure',
    trace: 'retain-on-failure',
    video: 'retain-on-failure',
    testIdAttribute: 'data-test',
  },
  projects: [
    {
      name: 'standard_user',
      use: { ...devices['Desktop Chrome'] },
      metadata: { user: 'standard_user' },
    },
    {
      name: 'standard_user-mobile',
      use: { ...devices['Pixel 5'] },
      testIgnore: /login\.spec\.ts/,
      metadata: { user: 'standard_user' },
    },
    {
      name: 'problem_user',
      use: { ...devices['Desktop Chrome'] },
      testIgnore: /login\.spec\.ts/,
      metadata: { user: 'problem_user' },
    },
  ],
});
