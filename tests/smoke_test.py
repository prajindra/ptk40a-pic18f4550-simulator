"""
Smoke test for the PTK40A / PIC18F4550 simulator.

Runs every lesson (C and assembly) and every lab program in a headless browser
and checks that each one compiles/assembles, runs without errors, and that the
key outputs (LEDs, LCD, UART) behave as expected.

    pip install playwright && python -m playwright install chromium
    python tests/smoke_test.py
"""
import asyncio, json, pathlib, sys
from playwright.async_api import async_playwright

PAGE = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri()

STATE = """() => ({
  cls: document.getElementById('status').className,
  st:  document.getElementById('stxt').innerText.slice(0,120),
  leds: [...Array(8)].map((_,b)=>(+document.getElementById('led'+b).getAttribute('opacity')>0.5)?1:0).reverse().join(''),
  lcd: [0,1].map(r=>[...Array(16)].map((_,c)=>document.getElementById(`lc${r}_${c}`).textContent||' ').join('')),
  ser: document.getElementById('ser').innerText.slice(-80)
})"""

# outputs we expect after a couple of simulated seconds (lesson id -> check)
EXPECT = {
    "lcd-16x2":      lambda s: "Hello, UNITEN!" in s["lcd"][0],
    "voltmeter-lcd": lambda s: "2.50 V" in " ".join(s["lcd"]),
    "uart-printf":   lambda s: s["ser"].strip() != "",
}

async def main():
    failures, runs, errors = [], 0, []
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1440, "height": 900})
        page.on("pageerror", lambda e: errors.append(str(e)))
        await page.goto(PAGE); await page.wait_for_timeout(1000)

        # 1. lessons, both languages (lessons auto-run when opened)
        ids = await page.evaluate("LESSONS.map(l=>l.id)")
        for lang in ("c", "asm"):
            await page.click(f"#langSeg [data-lang={lang}]"); await page.wait_for_timeout(300)
            for lid in ids:
                await page.evaluate(f"location.hash='{lid}'"); await page.wait_for_timeout(1800)
                s = await page.evaluate(STATE); runs += 1
                ok = "err" not in s["cls"] and EXPECT.get(lid, lambda s: True)(s)
                print(("PASS" if ok else "FAIL"), lang, lid, json.dumps(s["lcd"]), s["leds"])
                if not ok: failures.append((lang, lid, s))

        # 2. every program of every lab experiment
        labs = await page.evaluate("LABS.map(l=>[l.id,l.parts.length])")
        for lid, n in labs:
            await page.evaluate(f"location.hash='{lid}'"); await page.wait_for_timeout(500)
            for k in range(n):
                await page.select_option("#progSel", str(k)); await page.wait_for_timeout(400)
                await page.click("#runBtn"); await page.wait_for_timeout(1500)
                s = await page.evaluate(STATE); runs += 1
                ok = "err" not in s["cls"]
                print(("PASS" if ok else "FAIL"), lid, k, s["st"][:60])
                if not ok: failures.append((lid, k, s))
        await browser.close()

    print(f"\n{runs} programs run, {len(failures)} failed, {len(errors)} page errors")
    for e in errors: print("page error:", e)
    sys.exit(1 if failures or errors else 0)

asyncio.run(main())
