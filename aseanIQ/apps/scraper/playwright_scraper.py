from playwright.sync_api import sync_playwright


def scrape_dynamic_page(url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)

        html = page.content()

        browser.close()

        return html
