import asyncio, os, sys
from playwright.async_api import async_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/local/bin/chromium', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 900})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        # calculator
        await pg.goto('file://' + ROOT + '/selection/calculator/index.html')
        for k, v in (('#calcArea', '1.5'), ('#calcJ', '12'), ('#calcV', '600')):
            await pg.fill(k, v)
        await pg.wait_for_timeout(300)
        print('calc:', await pg.eval_on_selector_all('#calcCurrent,#calcPower,#calcRecPower,#calcModel', 'els => els.map(e => e.textContent).join(" | ")'))
        await pg.fill('#calcArea', ''); await pg.wait_for_timeout(200)
        print('calc empty:', await pg.eval_on_selector_all('#calcCurrent,#calcModel', 'els => els.map(e => e.textContent).join(" | ")'))
        await pg.goto('file://' + ROOT + '/en/selection/calculator/index.html')
        for k, v in (('#calcArea', '1.5'), ('#calcJ', '12'), ('#calcV', '600')):
            await pg.fill(k, v)
        await pg.wait_for_timeout(200)
        print('en calc:', await pg.eval_on_selector_all('#calcCurrent,#calcPower,#calcRecPower,#calcModel,#calcHint', 'els => els.map(e => e.textContent).join(" | ")'))
        await pg.goto('file://' + ROOT + '/en/inquiry/index.html')
        await pg.click('button[type=submit]'); await pg.wait_for_timeout(300)
        print('en form err:', await pg.inner_text('#formMessage'))
        await pg.screenshot(path='shots/en_inquiry_1440.png')
        await pg.goto('file://' + ROOT + '/en/selection/calculator/index.html'); await pg.wait_for_timeout(500)
        await pg.fill('#calcArea','1.5'); await pg.fill('#calcJ','12'); await pg.fill('#calcV','600'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='shots/en_calc_1440.png', full_page=False)
        # blog filter
        await pg.goto('file://' + ROOT + '/blog/index.html')
        btns = await pg.query_selector_all('[data-filter]')
        if btns:
            await btns[-1].click(); await pg.wait_for_timeout(200)
            vis = await pg.eval_on_selector_all('[data-cat]', 'els => els.filter(e => getComputedStyle(e).display !== "none").length')
            print('blog filter total/visible:', len(await pg.query_selector_all('[data-cat]')), vis)
        # form validation
        await pg.goto('file://' + ROOT + '/inquiry/index.html')
        await pg.click('button[type=submit]'); await pg.wait_for_timeout(300)
        print('form err:', await pg.inner_text('#formMessage'))
        # mobile menu
        m = await b.new_page(viewport={'width': 390, 'height': 844})
        await m.goto('file://' + ROOT + '/index.html')
        await m.click('#navToggle'); await m.wait_for_timeout(400)
        print('menu open class:', await m.evaluate('document.getElementById("siteHeader").className'))
        print('errors:', errs[:6])
        await b.close()
asyncio.run(main())
