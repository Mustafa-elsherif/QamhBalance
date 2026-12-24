"""Exercise the public build on desktop and mobile, without external services."""

import os
import shutil
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import sync_playwright


def exercise(page, width):
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.set_default_timeout(12000)
    page.goto(f"http://127.0.0.1:{http.server_port}/",wait_until="networkidle")
    page.wait_for_selector("article b")
    assert page.locator("article").count()==4
    page.locator('select').first.select_option(index=1)
    page.wait_for_function("location.hash.startsWith('#1-')")
    page.reload(wait_until="networkidle")
    page.wait_for_selector("tbody tr")
    assert page.locator("select").first.evaluate("el=>el.selectedIndex")==1
    page.fill("#search","no-matches-123456")
    assert page.locator("tbody tr").count()==0
    page.fill("#search","")
    with page.expect_download() as download:
        page.click("#export")
    assert download.value.suggested_filename.endswith(".csv")
    page.click("#reset")
    page.wait_for_function("document.querySelector('select').selectedIndex===0")
    page.evaluate("window.scrollTo(0,0)")
    assert page.evaluate("document.documentElement.scrollWidth") <= width
    assert not errors, errors
    assert page.locator("html").get_attribute("lang") == "ar"
    page.locator("thead button").first.click()
    values = page.locator("article b").all_text_contents()
    page.click("#language")
    assert page.locator("html").get_attribute("dir") == "ltr"
    assert "?lang=en" in page.url
    assert page.locator("article b").all_text_contents() == values
    assert page.locator("thead th").first.get_attribute("aria-sort") == "ascending"
    assert page.evaluate("document.documentElement.scrollWidth") <= width
    query = page.locator("tbody td").first.inner_text()
    page.fill("#search", query)
    with page.expect_download() as export:
        page.click("#export")
    assert query in export.value.path().read_text(encoding="utf-8-sig")
    page.click("#language")
    assert page.locator("tbody tr").count() > 0
    assert page.locator("#search").input_value() == query
    page.click("#reset")
    page.evaluate("window.scrollTo(0,0)")
    assert not errors, errors
    if os.getenv("CAPTURE") and width == 1280:
        page.screenshot(path="docs/images/live.png",full_page=True)


    page.goto(f"http://127.0.0.1:{http.server_port}/harvest.html",wait_until="networkidle")
    page.wait_for_selector("tbody tr")
    assert page.inner_text("#delta")=="5.92%"
    assert page.evaluate("document.documentElement.scrollWidth") <= width
    assert page.locator("img").evaluate("e=>e.naturalWidth>0")
    page.select_option("#region",index=1)
    assert page.locator("tbody tr").count()==13
    page.select_option("#shock","30")

    page.click("#language")
    assert page.locator("html").get_attribute("lang") == "en"
    assert page.evaluate("document.documentElement.scrollWidth") <= width

    assert page.locator("tbody tr").count() == 13
    assert page.locator("#shock").input_value() == "30"
    assert "Lower Egypt" in page.locator("#region option:checked").inner_text()
    page.click("#language")
    with page.expect_download():
        page.click("#save")
    page.click("#reset")
    assert page.locator("tbody tr").count()==27
    assert not errors,errors
    if os.getenv("CAPTURE"):
        page.evaluate("scrollTo(0,0)")
        page.screenshot(path=f"docs/images/harvest-{width}.jpg",quality=82,full_page=True)


if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory="_site")
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as http:
        Thread(target=http.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(
                    executable_path=os.getenv("CHROME_BIN") or shutil.which("google-chrome")
                )
                for size in [(390,844),(1280,900)]:
                    tab=browser.new_page(viewport=dict(zip(("width","height"),size,strict=True)))
                    exercise(tab,size[0])
                    print("Passed",size)
                    tab.close()
                browser.close()
        finally:
            http.shutdown()
