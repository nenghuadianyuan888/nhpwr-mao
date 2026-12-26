import sys, os
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '_build', 'shots')
os.makedirs(OUT, exist_ok=True)

def warm(pg):
    h = pg.evaluate('document.body.scrollHeight')
    y = 0
    while y < h:
        pg.evaluate(f'window.scrollTo(0,{y})')
        pg.wait_for_timeout(120)
        y += 700
    pg.evaluate('window.scrollTo(0,0)')
    pg.wait_for_timeout(500)

jobs = [
    ('index.html', 'home_1440', 1440, 900, True),
    ('products/bipolar/index.html', 'bipolar_1440', 1440, 900, True),
    ('technology/principle/index.html', 'principle_1440', 1440, 900, True),
    ('selection/calculator/index.html', 'calc_1440', 1440, 900, True),
    ('en/index.html', 'en_home_1440', 1440, 900, False),
    ('cases/sample-magnesium-casting/index.html', 'case_1440', 1440, 900, False),
    ('contact/index.html', 'contact_1440', 1440, 900, False),
    ('blog/aluminum-alloy-mao-process-parameters/index.html', 'article_1440', 1440, 900, False),
    ('products/index.html', 'products_1440', 1440, 900, False),
    ('service/acceptance/index.html', 'acceptance_1440', 1440, 900, False),
    ('about/index.html', 'about_1440', 1440, 900, False),
    ('sitemap/index.html', 'sitemap_1440', 1440, 900, False),
    ('inquiry/index.html', 'inquiry_1440', 1440, 900, False),
    ('downloads/index.html', 'downloads_1440', 1440, 900, False),
]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/local/bin/chromium', args=['--no-sandbox', '--disable-gpu', '--allow-file-access-from-files'])
    for rel, name, w, h, full in jobs:
        ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1)
        pg = ctx.new_page()
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + os.path.join(ROOT, rel), wait_until='load')
        warm(pg)
        pg.screenshot(path=os.path.join(OUT, name + '.png'), full_page=full)
        print(name, 'errors:', errs[:4], 'height:', pg.evaluate('document.body.scrollHeight'))
        ctx.close()
    # 移动端分段截图
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.goto('file://' + os.path.join(ROOT, 'index.html'), wait_until='load')
    warm(pg)
    for i, y in enumerate([0, 844, 1688, 2532]):
        pg.evaluate(f'window.scrollTo(0,{y})')
        pg.wait_for_timeout(350)
        pg.screenshot(path=os.path.join(OUT, f'home_m{i+1}.png'))
    # 打开移动端菜单
    pg.evaluate('window.scrollTo(0,0)')
    pg.click('#navToggle')
    pg.wait_for_timeout(400)
    pg.screenshot(path=os.path.join(OUT, 'home_m_menu.png'))
    ctx.close()
    b.close()
