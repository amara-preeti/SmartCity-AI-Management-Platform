import { test, expect } from '@playwright/test';

test.describe('Authentication and Navigation Flow', () => {
  test('User can see login page and form controls', async ({ page }) => {
    await page.goto('/login');
    await expect(page).toHaveTitle(/SmartCity/);
    await expect(page.locator('input[type="email"]')).toBeVisible();
    await expect(page.locator('input[type="password"]')).toBeVisible();
    await expect(page.locator('button[type="submit"]')).toBeVisible();
  });

  test('Demo credentials allow access to citizen dashboard', async ({ page }) => {
    await page.goto('/login');
    await page.fill('input[type="email"]', 'citizen@example.com');
    await page.fill('input[type="password"]', 'Citizen@123456');
    await page.click('button[type="submit"]');
    await expect(page).toHaveURL(/.*dashboard/);
  });
});
