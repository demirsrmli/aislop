"""Exercise the local demo with Playwright and Chromium."""

import os
from pathlib import Path

from playwright.sync_api import sync_playwright

DEMO = (Path(__file__).resolve().parents[1] / "demo/index.html").as_uri()


def check(page):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(DEMO)
    assert page.locator("header img").evaluate("img => img.naturalWidth > 0")
    title = page.locator("h2")
    progress = page.locator("output")
    field = page.locator("form input")
    assert progress.inner_text() == "1 of 3 done"
    field.fill("   ")
    field.press("Enter")
    assert page.locator("li").count() == 3
    text = "<b>Test</b>" + "a" * 84
    field.fill(text)
    field.press("Enter")
    assert page.locator("li b").count() == 0
    assert page.locator("li").last.inner_text().startswith(text)
    page.locator("li input").last.check()
    assert progress.inner_text() == "2 of 4 done"
    for width in (320, 390, 768, 1280):
        page.set_viewport_size({"width": width, "height": 800})
        page.get_by_text("Original", exact=True).click()
        assert page.locator("#palette").is_disabled()
        assert page.locator("main").get_attribute("data-slop") is None
        original = title.evaluate("el => getComputedStyle(el).fontSize")
        for level in ("1", "2", "3"):
            page.locator(f'fieldset label:has(input[value="{level}"])').click()
            assert page.locator("main").get_attribute("data-level") == level
            for palette in ("aurora", "candy", "eclipse"):
                page.select_option("#palette", palette)
                assert page.locator("main").get_attribute("data-slop") == palette
                assert progress.inner_text() == "2 of 4 done"
                assert title.evaluate("el => getComputedStyle(el).fontSize") != original
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, level, palette)
                assert page.locator(".slop-accent").evaluate(
                    "el => getComputedStyle(el).backgroundImage.includes('gradient')"
                )
                assert page.locator(".slop-panel").first.evaluate(
                    "el => getComputedStyle(el).boxShadow !== 'none'"
                ) == (level == "3")
    page.emulate_media(reduced_motion="reduce")
    assert page.locator(".slop-spark").evaluate("el => getComputedStyle(el).animationName") == "none"
    page.emulate_media(forced_colors="active")
    assert page.locator(".slop-accent").evaluate(
        "el => getComputedStyle(el).color !== 'rgba(0, 0, 0, 0)'"
    )
    for _ in range(4):
        page.locator("li button").first.press("Enter")
    assert progress.inner_text() == "0 of 0 done"
    assert field.evaluate("el => document.activeElement === el")
    assert not errors, errors


if __name__ == "__main__":
    with sync_playwright() as engine:
        browser = engine.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        check(browser.new_page())
        browser.close()
    print("Passed all 36 theme, level and viewport combinations and interaction checks.")
