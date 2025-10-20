# jules-scratch/verification/verify_app.py
from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    page.goto("http://localhost:3000")

    # Use a specific CSS selector and wait for the element to be visible
    keyword_input = page.locator('#keyword')
    keyword_input.wait_for(state='visible')
    keyword_input.fill("fashion")

    # Click the scrape button
    page.get_by_role("button", name="🚀 Start Scraping").click()

    # Wait for the results to appear
    page.wait_for_selector(".results-table")

    # Switch to dark mode
    page.locator(".theme-toggle").click()

    # Take a screenshot
    page.screenshot(path="jules-scratch/verification/verification.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
