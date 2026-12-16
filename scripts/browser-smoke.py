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
        external=[]
        page.on("pageerror",lambda e: errors.append(str(e)))
        def local_only(route):
            if route.request.url.startswith(base+"/"):
                route.continue_()
            else:
                if route.request.url.startswith(("http://","https://")):
                    external.append(route.request.url)
                route.abort()
        page.route("**/*",local_only)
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
        page.get_by_label("Mode / Modus").select_option("acceptance")
        page.get_by_role("button",name="Load acceptance example").focus()
        expect(page.get_by_role("button",name="Load acceptance example")).to_be_focused()
        page.keyboard.press("Enter")
        page.get_by_role("button",name="Validate",exact=True).click()
        table=page.get_by_role("table",name="Requirement status at selected revision")
        expect(table.get_by_role("row").filter(has_text="REQ-1")).to_contain_text("PASS")
        expect(table.get_by_role("row").filter(has_text="REQ-2")).to_contain_text("PASS")
        expect(page.get_by_role("status")).to_contain_text('"readyForReview": true')
        page.get_by_role("button",name="Load stale evidence example").click()
        page.get_by_role("button",name="Validate",exact=True).click()
        expect(table.get_by_role("row").filter(has_text="REQ-1")).to_contain_text("NOT_RUN")
        expect(table.get_by_role("row").filter(has_text="REQ-2")).to_contain_text("BLOCKED")
        expect(page.get_by_role("status")).to_contain_text('"readyForReview": false')
        expect(table.get_by_role("columnheader",name="Status")).to_be_visible()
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
        page.goto(base+"/studio-next/dist-desktop/")
        expect(page.locator("#spec-editor .monaco-editor")).to_be_visible(timeout=20000)
        page.get_by_role("button",name="Validate",exact=True).click()
        expect(page.get_by_role("status")).to_contain_text('"valid": true')
        assert not external,external
        assert not errors,errors
        browser.close()
        print("Acceptance dashboard: current/stale evidence, keyboard activation, semantic table, desktop-relative asset smoke and no external HTTP requests passed")
        print("Browser smoke: static and React/Monaco positive/negative validation, keyboard edit, restore, code generation, mobile viewport passed")
finally:
    server.shutdown()
    server.server_close()
