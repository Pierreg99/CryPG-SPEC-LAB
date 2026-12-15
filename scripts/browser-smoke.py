from playwright.sync_api import sync_playwright, expect
import contextlib
import http.server
import threading
from functools import partial
from pathlib import Path
root=Path(__file__).resolve().parents[1]
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),partial(http.server.SimpleHTTPRequestHandler,directory=str(root)))
thread=threading.Thread(target=server.serve_forever,daemon=True)
thread.start()
base=f"http://127.0.0.1:{server.server_port}"
try:
    with sync_playwright() as p:
        browser=p.chromium.launch()
        page=browser.new_page(viewport={"width":1100,"height":800})
        errors=[]
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.route("**/*",lambda route: route.continue_() if route.request.url.startswith(base+"/") else route.abort())
        page.goto(base+"/studio/")
        page.get_by_role("button",name="Validate").click()
        expect(page.get_by_role("status")).to_contain_text('"valid": true')
        page.locator("#input").fill("{}")
        page.get_by_role("button",name="Validate").click()
        expect(page.get_by_role("status")).to_contain_text('"valid": false')
        page.goto(base+"/studio-next/dist/")
        expect(page.locator("#spec-editor .monaco-editor")).to_be_visible(timeout=20000)
        expect(page.locator("#input-editor .monaco-editor")).to_be_visible(timeout=20000)
        page.get_by_role("button",name="Validate").click()
        expect(page.get_by_role("status")).to_contain_text('"valid": true')
        # Use the product's visible new-input action instead of clicking a blank
        # part of Monaco and relying on browser-level Ctrl+A selection.
        page.get_by_role("button",name="New JSON input").click()
        expect(page.get_by_role("status")).to_contain_text("Input replaced")
        page.get_by_role("button",name="Validate").click()
        expect(page.get_by_role("status")).to_contain_text('"valid": false')
        expect(page.get_by_role("status")).to_contain_text("missing name")
        # Keyboard editing of the actual text line must still work.
        page.locator("#input-editor .view-line").first.click()
        page.keyboard.press("Home")
        page.keyboard.press("Delete")
        page.get_by_role("button",name="Validate").click()
        expect(page.get_by_role("status")).to_contain_text("Error:")
        # Restore a real valid input through the public UI and validate again.
        page.get_by_role("button",name="Restore example input").click()
        page.get_by_role("button",name="Validate").click()
        expect(page.get_by_role("status")).to_contain_text('"valid": true')
        page.get_by_role("button",name="Generate TypeScript").click()
        expect(page.get_by_role("status")).to_contain_text("export type Contract")
        page.set_viewport_size({"width":390,"height":844})
        # Monaco's ResizeObserver relayout is asynchronous. Require the actual
        # viewport width invariant after layout settles, never hide overflow.
        try:
            page.wait_for_function("document.documentElement.scrollWidth <= window.innerWidth", timeout=5000)
        except Exception:
            print("Viewport overflow diagnostics:", page.evaluate("""() => ({
              viewport: window.innerWidth,
              scrollWidth: document.documentElement.scrollWidth,
              overflowing: Array.from(document.querySelectorAll('main, .editors, .editors section, .editor, select, button, pre'))
                .map(e => ({tag:e.tagName,cls:e.className,width:e.getBoundingClientRect().width,right:e.getBoundingClientRect().right}))
                .filter(e=>e.right>window.innerWidth)
            })"""))
            raise
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
        assert not errors,errors
        browser.close()
        print("Browser smoke: static and React/Monaco positive/negative validation, keyboard edit, restore, code generation, mobile viewport passed")
finally:
    server.shutdown()
    server.server_close()
