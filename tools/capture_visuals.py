"""Capture real recruiter-facing views and fail obvious responsive/privacy regressions."""

from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "http://127.0.0.1:8000/"


def capture(page, width: int, height: int, output: Path) -> None:
    page.set_viewport_size({"width": width, "height": height})
    response = page.goto(BASE_URL, wait_until="networkidle")
    assert response and response.ok, f"landing page returned {response.status if response else 'no response'}"
    assert page.locator("h1").count() == 1, "landing page must have one primary heading"
    assert page.get_by_text("Education, not diagnosis.").count() == 1
    overflow = page.evaluate(
        "document.documentElement.scrollWidth > document.documentElement.clientWidth"
    )
    assert not overflow, f"horizontal overflow at {width}x{height}"
    page.screenshot(path=output, full_page=True)


def main() -> None:
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    external_requests: list[str] = []
    console_errors: list[str] = []

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()
        page.on("request", lambda request: external_requests.append(request.url)
                if urlparse(request.url).hostname not in {"127.0.0.1", None} else None)
        page.on("console", lambda message: console_errors.append(message.text)
                if message.type == "error" else None)
        capture(page, 1440, 1000, assets / "clearpath-home.png")
        capture(page, 390, 844, assets / "clearpath-home-mobile.png")
        browser.close()

    assert not external_requests, f"unexpected outbound requests: {external_requests}"
    assert not console_errors, f"browser console errors: {console_errors}"
    print("Captured desktop and mobile views; no overflow, outbound requests, or console errors.")


if __name__ == "__main__":
    main()

