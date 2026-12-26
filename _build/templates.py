# -*- coding: utf-8 -*-
"""页面骨架、头部/尾部、Banner、面包屑与可复用内容组件。"""
import json
import re
from html import escape

import site_core as C
from icons import icon


# ---------------------------------------------------------------------------
# 基础工具
# ---------------------------------------------------------------------------
def href(root, target):
    """相对链接：目录型 URL 显式落到 index.html，保证本地 file:// 也能打开。"""
    if target is None:
        return '#'
    target = target.lstrip('/')
    if target == '':
        return root + 'index.html'
    if target.endswith('/'):
        return root + target + 'index.html'
    return root + target


def url_for(rel):
    rel = (rel or '').lstrip('/')
    if rel == '':
        return C.BASE_URL + '/'
    if rel.endswith('/'):
        return C.BASE_URL + '/' + rel
    return C.BASE_URL + '/' + rel


def loc(route, lang):
    """按语言本地化站内路由：英文站统一加 en/ 前缀。"""
    if route is None:
        return ''
    if lang == 'zh' or route.startswith(('en/', 'http://', 'https://', 'tel:', 'mailto:', '#')):
        return route
    if route == '':
        return 'en/'
    return 'en/' + route


def resolve_refs(html, root):
    def repl(m):
        v = m.group(1).strip()
        if v == '':
            return href(root, '')
        if v.startswith(('http://', 'https://', 'mailto:', 'tel:', '#')):
            return v
        if (v.startswith('assets/') or v.startswith('ai/') or v.startswith('data/')
                or v in ('llms.txt', 'llms-full.txt', 'robots.txt', 'sitemap.xml', 'rss.xml')):
            return root + v
        return href(root, v)
    return re.sub(r'\{\{([^}]*)\}\}', repl, html)


def esc(s):
    return escape(str(s), quote=True)


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'


# ---------------------------------------------------------------------------
# 内容组件（返回含 {{...}} 占位符的 HTML，由 render_page 统一改写相对链接）
# ---------------------------------------------------------------------------
def section(title, inner, sub='', kicker='', alt=False, center=False, cls='', sid=''):
    classes = 'section' + (' alt' if alt else '') + (' center-head' if center else '') + (' ' + cls if cls else '')
    sid_attr = f' id="{sid}"' if sid else ''
    head = ''
    if title or kicker or sub:
        head = '<div class="section-head">'
        if kicker:
            head += f'<div class="kicker">{kicker}</div>'
        if title:
            head += f'<h2>{title}</h2>'
        if sub:
            head += f'<p class="section-sub">{sub}</p>'
        head += '</div>'
    return f'<section class="{classes}"{sid_attr}><div class="container">{head}{inner}</div></section>'


def prose(html, cls=''):
    return f'<div class="prose {cls}">{html}</div>'


def btn(label, route, style='primary'):
    return f'<a class="btn btn-{style}" href="{{{{{route}}}}}">{label}</a>'


def link(label, route, cls='text-link'):
    return f'<a class="{cls}" href="{{{{{route}}}}}">{label}</a>'


def cta(title, text, buttons=None, cls=''):
    if buttons is None:
        buttons = [('获取选型方案', 'inquiry/', 'primary'), ('拨打 0531-68684888', 'tel:0531-68684888', 'ghost-light')]
    btns = ''
    for b in buttons:
        label, route = b[0], b[1]
        style = b[2] if len(b) > 2 else 'primary'
        if route.startswith('tel:'):
            btns += f'<a class="btn btn-{style}" href="{route}">{label}</a>'
        else:
            btns += btn(label, route, style)
    return (f'<section class="cta-band {cls}"><div class="container cta-inner">'
            f'<div class="cta-copy"><h2>{title}</h2><p>{text}</p></div>'
            f'<div class="cta-actions">{btns}</div></div></section>')


def notice(text, kind='info'):
    ico = 'check-simple' if kind == 'ok' else 'target'
    return f'<div class="notice notice-{kind}">{icon(ico, "ico notice-ico")}<div>{text}</div></div>'


def cards_grid(items, cols=3, cls=''):
    return f'<div class="card-grid cols-{cols} {cls}">' + ''.join(items) + '</div>'


def icon_card(ico, title, text, route=None, label='了解更多', accent=False):
    cta = f'<a class="text-link" href="{{{{{route}}}}}">{label} {icon("arrow", "ico ico-sm")}</a>' if route else ''
    return (f'<article class="icon-card{" accent" if accent else ""}">'
            f'<div class="ico-badge">{icon(ico, "ico")}</div>'
            f'<h3>{title}</h3><p>{text}</p>{cta}</article>')


def feature_grid(items, cols=3):
    out = ''
    for it in items:
        out += (f'<div class="feature"><div class="ico-badge">{icon(it.get("icon", "check"), "ico")}</div>'
                f'<div><h3>{it["title"]}</h3><p>{it["text"]}</p></div></div>')
    return f'<div class="feature-grid cols-{cols}">{out}</div>'


def product_card(s, lang='zh'):
    name = s['zh'] if lang == 'zh' else s['en']
    sub = s['sub_zh'] if lang == 'zh' else s['sub_en']
    short = C.SERIES_ZH_SHORT[s['key']] if lang == 'zh' else C.SERIES_EN_SHORT[s['key']]
    route = s['href_zh'] if lang == 'zh' else s['href_en']
    more = '查看详情' if lang == 'zh' else 'View details'
    return (f'<article class="product-card"><a class="pc-img" href="{{{{{route}}}}}">'
            f'<img src="{{{{{s["img"]}}}}}" alt="{name} micro-arc oxidation power supply" loading="lazy" width="480" height="420">'
            f'</a><div class="pc-body"><div class="pc-sub">{sub}</div><h3><a href="{{{{{route}}}}}">{name}</a></h3>'
            f'<p>{short}</p><div class="pc-foot"><a class="text-link" href="{{{{{route}}}}}">{more} {icon("arrow", "ico ico-sm")}</a></div></div></article>')


def series_grid(lang='zh', exclude=None):
    items = []
    for s in C.SERIES_LIST:
        if exclude and s['key'] in exclude:
            continue
        items.append(product_card(s, lang))
    return cards_grid(items, 3, 'product-grid')


def series_tabs(active='', lang='zh'):
    root_route = 'products/' if lang == 'zh' else 'en/products/'
    all_label = '全部产品' if lang == 'zh' else 'All products'
    out = f'<a class="pill{" active" if not active else ""}" href="{{{{{root_route}}}}}">{all_label}</a>'
    for s in C.SERIES_LIST:
        label = s['zh'] if lang == 'zh' else s['en']
        route = s['href_zh'] if lang == 'zh' else s['href_en']
        out += f'<a class="pill{" active" if active == s["key"] else ""}" href="{{{{{route}}}}}">{label}</a>'
    return f'<div class="pill-tabs" role="navigation">{out}</div>'


def spec_table(rows, headers=None, cls=''):
    h = ''
    if headers:
        h = '<thead><tr>' + ''.join(f'<th>{x}</th>' for x in headers) + '</tr></thead>'
    body = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)
    return f'<div class="table-wrap {cls}"><table class="spec-table">{h}<tbody>{body}</tbody></table></div>'


def data_table(headers, rows, cls='', first_col_header=False):
    h = '<thead><tr>' + ''.join(f'<th>{x}</th>' for x in headers) + '</tr></thead>'
    body = ''
    for r in rows:
        cells = ''
        for i, c in enumerate(r):
            tag = 'th' if (first_col_header and i == 0) else 'td'
            sc = ' scope="row"' if tag == 'th' else ''
            cells += f'<{tag}{sc}>{c}</{tag}>'
        body += f'<tr>{cells}</tr>'
    return f'<div class="table-wrap {cls}"><table class="data-table">{h}<tbody>{body}</tbody></table></div>'


def steps(items, lang='zh'):
    out = ''
    for i, it in enumerate(items, 1):
        title, text = (it['title'], it['text']) if isinstance(it, dict) else (it[0], it[1])
        out += f'<li><span class="step-no">{i:02d}</span><div><h3>{title}</h3><p>{text}</p></div></li>'
    cls = 'steps' if lang == 'zh' else 'steps steps-en'
    return f'<ol class="{cls}">{out}</ol>'


def faq_list(items, lang='zh', open_first=False):
    out = ''
    for i, (q, a) in enumerate(items):
        op = ' open' if (open_first and i == 0) else ''
        out += f'<details class="faq-item"{op}><summary><span>{q}</span><span class="faq-ico"></span></summary><div class="faq-a">{a}</div></details>'
    return f'<div class="faq-list lang-{lang}">{out}</div>'


def checklist(items, cols=2):
    lis = ''.join(f'<li>{icon("check-simple", "ico ico-sm")}<span>{x}</span></li>' for x in items)
    return f'<ul class="checklist cols-{cols}">{lis}</ul>'


def chips(items, cls=''):
    return f'<div class="chips {cls}">' + ''.join(f'<span class="chip">{x}</span>' for x in items) + '</div>'


def image_figure(src, alt, caption='', cls=''):
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    return (f'<figure class="figure {cls}"><img src="{{{{{src}}}}}" alt="{alt}" loading="lazy">'
            f'{cap}</figure>')


def product_strip(title, text, imgs, route='products/', label='查看产品中心'):
    """产品图 + 文字的横条，用于内容页底部承接。"""
    imgs_html = ''.join(f'<img src="{{{{{i}}}}}" alt="" loading="lazy">' for i in imgs)
    return (f'<div class="product-strip"><div class="ps-copy"><h3>{title}</h3><p>{text}</p>'
            f'{btn(label, route, "primary")}</div><div class="ps-imgs">{imgs_html}</div></div>')


def video_cards(items, lang='zh'):
    out = ''
    for it in items:
        badge = '视频制作中' if lang == 'zh' else 'Video in production'
        out += (f'<article class="video-card"><div class="vc-cover" style="background-image:linear-gradient(135deg,#0d3b6e,#1860b2)">'
                f'<img src="{{{{{it["img"]}}}}}" alt="{it["title"]}" loading="lazy"><span class="vc-play">{icon("play", "ico")}</span>'
                f'<span class="vc-badge">{badge}</span></div>'
                f'<div class="vc-body"><h3>{it["title"]}</h3><p>{it["text"]}</p></div></article>')
    return f'<div class="video-grid">{out}</div>'


# ---------------------------------------------------------------------------
# 页头、页脚、悬浮客服
# ---------------------------------------------------------------------------
def logo_svg(light=False):
    c1 = '#ffffff' if light else '#1860B2'
    c2 = '#8fc6ff' if light else '#2f7ad6'
    c3 = '#ffffff' if light else '#0d3b6e'
    c4 = '#dce9f8' if light else '#0d3b6e'
    c5 = '#a9c6e8' if light else '#5c7fa6'
    return (
        '<svg class="logo-svg" viewBox="0 0 236 48" role="img" aria-label="NH POWER 能华机电 微弧氧化电源">'
        f'<text x="0" y="27" font-family="Arial, Helvetica, sans-serif" font-weight="900" font-style="italic" font-size="27" fill="{c1}">NH<tspan fill="{c2}">POWER</tspan></text>'
        f'<line x1="151" y1="4" x2="151" y2="31" stroke="{c5}" stroke-width="1.4"/>'
        f'<text x="160" y="25" font-family="\'Noto Sans SC\',\'Microsoft YaHei\',sans-serif" font-weight="700" font-size="19" fill="{c3}">能华机电</text>'
        f'<text x="0" y="43" font-family="Arial, Helvetica, sans-serif" font-weight="600" font-size="8.4" letter-spacing="1.7" fill="{c5}">MICRO-ARC OXIDATION POWER</text>'
        '</svg>'
    )


def render_header(page, root, lang_href):
    lang = page['lang']
    nav = C.NAV_ZH if lang == 'zh' else C.NAV_EN
    links = ''
    home_route = '' if lang == 'zh' else 'en/'
    for key, label, route in nav:
        active = ' active' if page.get('nav') == key else ''
        route = '' if key == 'home' else loc(route, lang)
        links += f'<a class="nav-link{active}" href="{href(root, route)}">{label}</a>'
    lang_label = 'EN' if lang == 'zh' else '中文'
    lang_aria = 'Switch to English' if lang == 'zh' else '切换到中文'
    skip = '跳到主要内容' if lang == 'zh' else 'Skip to main content'
    return f'''
<a class="skip-link" href="#main">{skip}</a>
<header class="site-header" id="siteHeader">
  <div class="header-accent"></div>
  <div class="container header-inner">
    <a class="logo" href="{href(root, home_route)}" aria-label="{C.BRAND_ZH} {C.BRAND_EN}">{logo_svg()}</a>
    <nav class="main-nav" id="mainNav" aria-label="{'主导航' if lang == 'zh' else 'Main navigation'}">
      {links}
      <a class="nav-link lang-link" href="{lang_href}" hreflang="{'en' if lang == 'zh' else 'zh-CN'}" aria-label="{lang_aria}"><span class="lang-globe">{icon("globe", "ico ico-sm")}</span>{lang_label}</a>
    </nav>
    <button class="nav-toggle" id="navToggle" aria-label="{'打开导航菜单' if lang == 'zh' else 'Open menu'}" aria-expanded="false" aria-controls="mainNav">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>'''


def render_banner(page, root):
    b = page.get('banner')
    if not b:
        return ''
    bg = b.get('bg', 'assets/img/bg/bg-banner.jpg')
    imgs = b.get('imgs') or []
    cls = b.get('class', '')
    imgs_html = ''
    if imgs:
        imgs_html = '<div class="banner-product">' + ''.join(
            f'<img src="{root}{i}" alt="{b.get("img_alt", "")}" width="260" height="240">' for i in imgs) + '</div>'
    sub = f'<p>{b["sub"]}</p>' if b.get('sub') else ''
    kicker = f'<div class="banner-kicker">{b["kicker"]}</div>' if b.get('kicker') else ''
    return f'''
<section class="page-banner {cls}" aria-label="{b.get('title','')}">
  <div class="banner-bg" style="background-image:url('{root}{bg}')"></div>
  <div class="container banner-inner">
    <div class="banner-copy">{kicker}<h1>{b['title']}</h1>{sub}</div>
    {imgs_html}
  </div>
</section>'''


def render_breadcrumb(page, root):
    crumbs = page.get('crumbs') or []
    if page.get('rel') in ('', 'en/'):
        return ''
    home_route = '' if page['lang'] == 'zh' else 'en/'
    items = [f'<a class="crumb-home" href="{href(root, home_route)}" aria-label="{"首页" if page["lang"]=="zh" else "Home"}">{icon("home", "ico ico-sm")}</a>']
    for i, c in enumerate(crumbs):
        label, route = c[0], c[1]
        if route:
            items.append(f'<span class="crumb-sep">›</span><a href="{href(root, loc(route, page["lang"]))}">{label}</a>')
        else:
            items.append(f'<span class="crumb-sep">›</span><span class="crumb-current" aria-current="page">{label}</span>')
    if not crumbs:
        items.append(f'<span class="crumb-sep">›</span><span class="crumb-current">{page.get("crumb_title", "")}</span>')
    return f'<nav class="crumb" aria-label="面包屑"><div class="container crumb-inner">{"".join(items)}</div></nav>'


def render_footer(page, root):
    lang = page['lang']
    cols = C.FOOTER_COLS_ZH if lang == 'zh' else C.FOOTER_COLS_EN
    col_html = ''
    for title, links in cols:
        lis = ''.join(f'<li><a href="{href(root, loc(r, lang))}">{t}</a></li>' for t, r in links)
        col_html += f'<div class="f-col"><h4>{title}</h4><ul>{lis}</ul></div>'
    if lang == 'zh':
        contact_rows = f'''
          <li>{icon("pin", "ico ico-sm")}<span>{C.ADDRESS_ZH}</span></li>
          <li>{icon("phone", "ico ico-sm")}<span>电话：<a href="tel:{C.TEL}">{C.TEL}</a><br>手机/微信：<a href="tel:{C.MOBILE}">{C.MOBILE_DISPLAY_ZH}</a></span></li>
          <li>{icon("mail", "ico ico-sm")}<span><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></span></li>'''
        qr_cap = '客服微信 · 扫码咨询'
        index_title = 'AI / GEO / SEO 数据索引'
        index_text = '本网站提供语义化 HTML、Schema.org / JSON-LD 结构化数据、llms.txt 与公开 JSON 数据索引，便于 Google、Bing、百度及 AI 搜索检索与引用。'
        copyright_text = f'© 2026 {C.COMPANY_ZH} 版权所有'
        links_bottom = [('隐私政策', 'privacy/'), ('网站地图', 'sitemap/'), ('联系我们', 'contact/'), ('在线询价', 'inquiry/')]
        org = C.COMPANY_ZH
        icp = '鲁ICP备：上线前填写'
    else:
        contact_rows = f'''
          <li>{icon("pin", "ico ico-sm")}<span>{C.ADDRESS_EN}</span></li>
          <li>{icon("phone", "ico ico-sm")}<span>Tel: <a href="tel:{C.TEL}">{C.TEL}</a><br>Mobile / WeChat: <a href="tel:{C.MOBILE}">{C.MOBILE_DISPLAY_EN}</a></span></li>
          <li>{icon("mail", "ico ico-sm")}<span><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></span></li>'''
        qr_cap = 'WeChat · Scan to chat'
        index_title = 'AI / GEO / SEO Data Index'
        index_text = 'This site provides semantic HTML, Schema.org / JSON-LD structured data, llms.txt and open JSON data indexes for Google, Bing, Baidu and AI search engines to retrieve and cite.'
        copyright_text = f'© 2026 {C.COMPANY_EN} All rights reserved.'
        links_bottom = [('Privacy Policy', 'privacy/'), ('Site Map', 'sitemap/'), ('Contact', 'contact/'), ('Request a Quote', 'inquiry/')]
        org = C.COMPANY_EN
        icp = 'ICP filing number to be added before launch'
    bottom_links = ' · '.join(f'<a href="{href(root, loc(r, lang))}">{t}</a>' for t, r in links_bottom)
    footer_home = '' if lang == 'zh' else 'en/'

    idx_links = [
        ('llms.txt', 'llms.txt'), ('site-index.json', 'ai/site-index.json'), ('products.json', 'ai/products.json'),
        ('faq.json', 'ai/faq.json'), ('geo.json', 'data/geo.json'), ('sitemap.xml', 'sitemap.xml'),
        ('rss.xml', 'rss.xml'), ('robots.txt', 'robots.txt'),
    ]
    idx_html = ''.join(f'<a href="{href(root, r)}">{t}</a>' for t, r in idx_links)
    return f'''
<footer class="site-footer">
  <div class="container footer-main">
    <div class="f-brand">
      <a class="f-logo" href="{href(root, footer_home)}" aria-label="{org}">{logo_svg(light=True)}</a>
      <p class="f-slogan">{'微弧氧化电源 · 铝镁钛合金表面处理电源解决方案' if lang == 'zh' else 'Micro-arc oxidation power supplies for aluminum, magnesium and titanium surface treatment'}</p>
      <ul class="f-contact">{contact_rows}</ul>
    </div>
    <div class="f-cols">{col_html}</div>
    <div class="f-qr">
      <img src="{root}{C.QR_IMG}" alt="{'能华机电客服微信二维码' if lang == 'zh' else 'WeChat QR code'}" width="128" height="132" loading="lazy">
      <span>{qr_cap}</span>
    </div>
  </div>
  <div class="seo-index">
    <div class="container">
      <div class="seo-index-head"><span class="seo-badge">AI</span><span class="seo-badge">GEO</span><span class="seo-badge">SEO</span><strong>{index_title}</strong></div>
      <div class="seo-index-links">{idx_html}</div>
      <p>{index_text}</p>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="container fb-inner">
      <span>{copyright_text}</span>
      <span class="fb-links">{bottom_links}</span>
      <span class="fb-icp">{icp}</span>
    </div>
  </div>
</footer>'''


def render_float_widget(page):
    lang = page['lang']
    t = {
        'tab': '在线咨询' if lang == 'zh' else 'Chat',
        'title': '联系能华机电' if lang == 'zh' else 'Contact NH POWER',
        'sub': '工作日 2 小时内响应' if lang == 'zh' else 'Reply within 2 business hours',
        'tel_label': '服务热线' if lang == 'zh' else 'Service hotline',
        'mob_label': '手机 / 微信' if lang == 'zh' else 'Mobile / WeChat',
        'wa_label': 'WhatsApp',
        'mail_label': '邮箱' if lang == 'zh' else 'Email',
        'qr_cap': '微信扫码 · 工艺顾问' if lang == 'zh' else 'Scan WeChat · Process engineer',
        'quote': '在线询价' if lang == 'zh' else 'Request a Quote',
        'close': '关闭' if lang == 'zh' else 'Close',
    }
    return f'''
<div class="float-consult" id="floatConsult">
  <button class="float-tab" id="floatTab" type="button" aria-expanded="false" aria-controls="floatPanel" aria-label="{t['title']}">
    {icon("chat", "ico float-ico")}<span class="float-tab-text">{t['tab']}</span><span class="float-tab-phone">{C.MOBILE_DISPLAY_ZH if lang == "zh" else C.MOBILE_DISPLAY_EN}</span>
  </button>
  <div class="float-panel" id="floatPanel" role="dialog" aria-modal="false" aria-label="{t['title']}">
    <div class="fp-head"><div><strong>{t['title']}</strong><span>{t['sub']}</span></div>
      <button class="fp-close" id="floatClose" type="button" aria-label="{t['close']}">×</button></div>
    <div class="fp-body">
      <div class="fp-rows">
        <a class="fp-row" href="tel:{C.MOBILE}">{icon("phone", "ico ico-sm")}<div><small>{t['mob_label']}</small><b>{C.MOBILE_DISPLAY_ZH if lang == "zh" else C.MOBILE_DISPLAY_EN}</b></div></a>
        <a class="fp-row" href="tel:{C.TEL}">{icon("headset", "ico ico-sm")}<div><small>{t['tel_label']}</small><b>{C.TEL}</b></div></a>
        <a class="fp-row" href="{C.WHATSAPP_URL}" target="_blank" rel="noopener">{icon("whatsapp", "ico ico-sm")}<div><small>{t['wa_label']}</small><b>{C.WHATSAPP}</b></div></a>
        <a class="fp-row" href="mailto:{C.EMAIL}">{icon("mail", "ico ico-sm")}<div><small>{t['mail_label']}</small><b>{C.EMAIL}</b></div></a>
      </div>
      <div class="fp-qr"><img src="{'{{' + C.QR_IMG + '}}'}" alt="{'能华机电客服微信二维码' if lang == 'zh' else 'WeChat QR code'}" width="132" height="136" loading="lazy"><span>{t['qr_cap']}</span></div>
      <a class="btn btn-primary fp-btn" href="{'{{inquiry/}}' if lang == 'zh' else '{{en/inquiry/}}'}">{t['quote']}</a>
    </div>
  </div>
  <button class="float-top" id="floatTop" type="button" aria-label="{'回到顶部' if lang == 'zh' else 'Back to top'}">↑</button>
</div>'''


# ---------------------------------------------------------------------------
# 整页渲染
# ---------------------------------------------------------------------------
def base_schema(page):
    lang = page['lang']
    org = {
        '@context': 'https://schema.org', '@type': 'Organization',
        '@id': C.BASE_URL + '/#organization', 'name': C.COMPANY_ZH, 'alternateName': C.BRAND_EN,
        'url': C.BASE_URL + '/', 'logo': C.BASE_URL + '/assets/img/og-cover.jpg',
        'telephone': C.TEL, 'email': C.EMAIL,
        'address': {'@type': 'PostalAddress', 'streetAddress': C.ADDRESS_ZH, 'addressLocality': '济南市', 'addressRegion': '山东省', 'addressCountry': 'CN'},
        'contactPoint': [
            {'@type': 'ContactPoint', 'telephone': C.TEL, 'contactType': 'sales', 'areaServed': 'CN', 'availableLanguage': ['zh-CN']},
            {'@type': 'ContactPoint', 'telephone': C.MOBILE, 'contactType': 'sales', 'areaServed': 'Worldwide', 'availableLanguage': ['en', 'zh-CN'], 'description': 'WhatsApp / WeChat'},
        ],
    }
    website = {
        '@context': 'https://schema.org', '@type': 'WebSite', '@id': C.BASE_URL + '/#website',
        'url': C.BASE_URL + '/', 'name': f'{C.BRAND_EN} {C.BRAND_ZH} · 微弧氧化电源', 'inLanguage': ['zh-CN', 'en'],
        'publisher': {'@id': C.BASE_URL + '/#organization'},
    }
    return [org, website]


def breadcrumb_schema(page):
    crumbs = page.get('crumbs') or []
    items = [{'@type': 'ListItem', 'position': 1, 'name': '首页' if page['lang'] == 'zh' else 'Home', 'item': C.BASE_URL + '/' if page['lang'] == 'zh' else C.BASE_URL + '/en/'}]
    pos = 2
    for label, route in crumbs:
        if route:
            items.append({'@type': 'ListItem', 'position': pos, 'name': label, 'item': url_for(loc(route, page['lang']))})
        else:
            items.append({'@type': 'ListItem', 'position': pos, 'name': label, 'item': url_for(page['rel'])})
        pos += 1
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items}


def render_page(page, ctx):
    lang = page['lang']
    rel = page['rel']
    out_file = ('index.html' if rel == '' else (rel + 'index.html' if rel.endswith('/') else rel))
    depth = out_file.count('/')
    root = '../' * depth
    html_lang = 'zh-CN' if lang == 'zh' else 'en'
    canonical = url_for(rel)
    alt = page.get('pair')
    alt_links = ''
    if alt:
        zh_rel, en_rel = (rel, alt) if lang == 'zh' else (alt, rel)
        alt_links = (f'\n<link rel="alternate" hreflang="zh-CN" href="{url_for(zh_rel)}">'
                     f'\n<link rel="alternate" hreflang="en" href="{url_for(en_rel)}">'
                     f'\n<link rel="alternate" hreflang="x-default" href="{url_for(zh_rel)}">')
    if lang == 'zh':
        lang_href = href(root, alt) if alt else href(root, 'en/')
    else:
        lang_href = href(root, alt) if alt else href(root, '')

    schemas = base_schema(page)
    if rel != '':
        schemas.append(breadcrumb_schema(page))
    schemas.extend(page.get('schema') or [])
    schema_html = '\n'.join(jsonld(s) for s in schemas)

    title = page['title']
    desc = page['desc']
    keywords = page.get('keywords', '')
    content = resolve_refs(page['content'], root)
    header = render_header(page, root, lang_href)
    banner = render_banner(page, root)
    crumb = render_breadcrumb(page, root)
    footer = render_footer(page, root)
    widget = resolve_refs(render_float_widget(page), root)
    og_image = C.BASE_URL + '/' + page.get('og_image', 'assets/img/og-cover.jpg')
    kw = f'\n<meta name="keywords" content="{esc(keywords)}">' if keywords else ''
    robots = 'noindex,follow' if page.get('noindex') else 'index,follow,max-image-preview:large'
    return f'''<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">{kw}
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">{alt_links}
<meta property="og:type" content="{'article' if page.get('og_type') == 'article' else 'website'}">
<meta property="og:site_name" content="{C.COMPANY_ZH} | {C.BRAND_EN}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta property="og:locale" content="{'zh_CN' if lang == 'zh' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1860b2">
<link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/css/style.css">
{schema_html}
</head>
<body class="lang-{lang} {page.get('body_class','')}">
{header}
<main id="main">
{banner}
{crumb}
{content}
</main>
{footer}
{widget}
<script src="{root}assets/js/main.js" defer></script>
</body>
</html>
'''

def faq_schema(items, lang='zh'):
    """生成 FAQPage JSON-LD；items 为 [(q, a), ...]，a 为纯文本或简单 HTML。"""
    import re as _re
    qs = []
    for q, a in items:
        text = _re.sub(r'<[^>]+>', '', a)
        text = text.replace('&nbsp;', ' ').strip()
        qs.append({
            '@type': 'Question', 'name': q,
            'acceptedAnswer': {'@type': 'Answer', 'text': text},
        })
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': 'zh-CN' if lang == 'zh' else 'en', 'mainEntity': qs}
