"""Run with python tests/browser_metrics.py http://127.0.0.1:8000 [preview.png]."""
import os
import sys
from playwright.sync_api import sync_playwright, expect

base = sys.argv[1].rstrip("/")
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(channel=os.getenv("BROWSER_CHANNEL"))
    page = browser.new_page(viewport={"width": 1080, "height": 880})
    page.goto(base + "/")
    expect(page.locator(".challenge-item")).to_have_count(12)
    page.locator('a[href="/metrics.html"]').click()
    expect(page.locator("#precision")).to_have_text("60.0%")
    expect(page.locator("#recall")).to_have_text("75.0%")
    if len(sys.argv) > 2:
        page.screenshot(path=sys.argv[2], full_page=True)
    # A late order scored exactly 33. Crossing that score changes recall
    # without changing the number of false alarms.
    cutoff = page.locator("#cutoff")
    cutoff.fill("34")
    expect(page.locator("#recall")).to_have_text("75.0%")
    expect(page.locator("#fp")).to_have_text("4")
    cutoff.press("ArrowLeft")
    expect(cutoff).to_have_value("33")
    expect(page.locator("#tp")).to_have_text("4")
    expect(page.locator("#fp")).to_have_text("4")
    expect(page.locator("#fn")).to_have_text("0")
    expect(page.locator("#tn")).to_have_text("4")
    expect(page.locator("#precision")).to_have_text("50.0%")
    expect(page.locator("#recall")).to_have_text("100.0%")
    cutoff.press("End")
    expect(page.locator("#precision")).to_have_text("N/A")
    page.locator("#cutoff").press("Home")
    expect(page.locator("#recall")).to_have_text("100.0%")
    for width, name in [(1080, "confusion_counts"), (390, "precision_recall")]:
        page.set_viewport_size({"width": width, "height": 844})
        page.goto(base + "/metrics.html")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.locator(f'a[href="/?exercise={name}"]').click()
        page.wait_for_function("name => document.querySelector('#code-editor').value.includes(name)", arg=name)
        expect(page.locator("#top-track-code")).to_contain_text("ML-10")
    browser.close()
print("Passed slider, rates, desktop and mobile exercise links")
