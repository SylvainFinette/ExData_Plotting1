from playwright.sync_api import sync_playwright

def verify_snake_game():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load the game from the file
        page.goto("file:///app/snake_game/index.html")

        # Wait for the canvas to be visible
        page.wait_for_selector("#gameCanvas")

        # Wait a bit for the game loop to render a few frames
        page.wait_for_timeout(500)

        # Take a screenshot
        screenshot_path = "/app/verification/snake_game.png"
        page.screenshot(path=screenshot_path)
        print(f"Screenshot saved to {screenshot_path}")

        browser.close()

if __name__ == "__main__":
    verify_snake_game()
