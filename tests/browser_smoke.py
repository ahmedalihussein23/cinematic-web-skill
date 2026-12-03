"""Optional Chromium visual smoke checks for the three generated examples."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted((ROOT / "demo" / "examples").glob("*.html"))


def main() -> int:
    if len(PAGES) != 3:
        raise SystemExit(f"expected 3 generated examples; found {len(PAGES)}")
    shots = ROOT / "docs" / "screenshots"
    shots.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for path in PAGES:
            errors = []
            page = browser.new_page(viewport={"width": 1440, "height": 900})
            page.on("pageerror", lambda err: errors.append(str(err)))
            page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
            page.goto(path.as_uri(), wait_until="load")
            assert page.locator("main h2").count() == 3, path.name
            assert page.locator(".skip").get_attribute("href") == "#story"
            page.screenshot(path=str(shots / f"{path.stem}-desktop.png"), full_page=True)
            page.set_viewport_size({"width": 390, "height": 844})
            assert page.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"), path.name
            page.emulate_media(reduced_motion="reduce")
            assert page.locator(".scene").first.is_visible(), path.name
            assert page.evaluate("getComputedStyle(document.documentElement).scrollBehavior") == "auto", path.name
            assert not errors, f"{path.name}: {errors}"
            print(f"PASS {path.name}: desktop, mobile 390px, reduced motion, no console errors")
            page.close()
        browser.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
