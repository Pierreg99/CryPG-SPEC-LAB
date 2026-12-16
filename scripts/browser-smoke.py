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
        # Scoped accessibility gates on actual rendered controls and table.
        assert page.locator("html").get_attribute("lang") in ("en","de")
        assert page.get_by_role("main").count() == 1
        expect(page.get_by_role("heading",level=1)).to_have_count(1)
        validate_button=page.get_by_role("button",name="Validate",exact=True)
        validate_button.focus()
        expect(validate_button).to_be_focused()
        page.keyboard.press("Enter")
        expect(page.get_by_role("status")).to_contain_text('"readyForReview": false')
        contrast=validate_button.evaluate("""e => {
          function lum(s) {
            const c=s.match(/[\\d.]+/g).slice(0,3).map(Number).map(v=>{
              v/=255;return v<=0.04045?v/12.92:((v+0.055)/1.055)**2.4
            });return c[0]*0.2126+c[1]*0.7152+c[2]*0.0722
          }
          const s=getComputedStyle(e),a=lum(s.color),b=lum(s.backgroundColor);
          return (Math.max(a,b)+0.05)/(Math.min(a,b)+0.05)
        }""")
        assert contrast>=4.5,contrast
        print("Scoped accessibility: language, main landmark, heading, keyboard activation, button contrast passed")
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
