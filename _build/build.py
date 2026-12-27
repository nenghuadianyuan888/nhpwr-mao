# -*- coding: utf-8 -*-
"""构建整站：渲染全部中文/英文页面，生成 sitemap / robots / rss / llms / AI 数据索引，并校验内链与资源。"""
import json
import os
import re
import sys
from datetime import datetime, timezone, timedelta
from html import unescape

import site_core as C
import templates as T
import zh_home
import zh_products
import zh_apps
import zh_tech
import zh_service
import zh_company
import zh_blog
import en_pages

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, '_build')
TODAY = datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=8))).strftime('%Y-%m-%d')


def strip_tags(html):
    html = re.sub(r'<(script|style|svg)[^>]*>.*?</\1>', ' ', html, flags=re.S | re.I)
    html = re.sub(r'<[^>]+>', ' ', html)
    html = unescape(html)
    return re.sub(r'\s+', ' ', html).strip()


def out_path(rel):
    p = os.path.join(ROOT, rel.replace('/', os.sep))
    if rel.endswith('/') or rel == '':
        p = os.path.join(p, 'index.html')
    return p


def collect_zh():
    pages = [zh_home.home_page()]
    pages += zh_products.all_pages()
    pages += zh_apps.all_pages()
    pages += zh_tech.all_pages()
    pages += zh_service.all_pages()
    pages += zh_company.all_case_pages()
    pages += zh_company.all_pages()
    pages += zh_blog.blog_list_pages()
    for p in zh_blog.POSTS:
        pages.append(zh_blog.article_page(p))
    # 先放一个 sitemap 占位，生成正文后再替换，保证网站地图包含自身
    placeholder = {'lang': 'zh', 'rel': 'sitemap/', 'banner': {'title': '网站地图'}, 'crumbs': [('网站地图', None)], 'pid': 'P51'}
    pages.append(placeholder)
    real = zh_company.sitemap_page(pages, zh_blog.POSTS)
    pages[-1] = real
    return pages


def collect_en():
    pages = en_pages.all_pages()
    pages.append(en_pages.en_sitemap_page(pages))
    return pages


def dedupe(pages, label):
    seen = {}
    out = []
    for p in pages:
        r = p['rel']
        if r in seen:
            print(f'[warn] duplicate {label} rel: {r} (keys {seen[r]} vs {p["key"]})')
            continue
        seen[r] = p['key']
        out.append(p)
    return out


def main():
    os.chdir(ROOT)
    zh_pages = dedupe(collect_zh(), 'zh')
    en_pages_list = dedupe(collect_en(), 'en')
    all_pages = zh_pages + en_pages_list
    by_rel = {p['rel']: p for p in all_pages}

    # ---------- 校验 pair ----------
    pair_errors = []
    for p in all_pages:
        alt = p.get('pair')
        if alt is None:
            continue
        if alt not in by_rel:
            pair_errors.append(f'{p["rel"]} -> missing pair {alt}')
            p['pair'] = None
        elif by_rel[alt].get('pair') != p['rel']:
            pair_errors.append(f'{p["rel"]} <-> {alt} pair not symmetric ({by_rel[alt].get("pair")})')
    for e in pair_errors:
        print('[pair]', e)

    # ---------- 渲染写盘 ----------
    written = []
    for p in all_pages:
        html = T.render_page(p, {})
        fp = out_path(p['rel'])
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, 'w', encoding='utf-8') as f:
            f.write(html)
        written.append((p, fp, html))
        p['_html'] = html

    base = C.BASE_URL.rstrip('/')

    # ---------- sitemap.xml ----------
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in all_pages:
        if p.get('noindex'):
            continue
        loc = T.url_for(p['rel'])
        alts = ''
        if p.get('pair') is not None and p['pair'] in by_rel:
            zh_rel, en_rel = (p['rel'], p['pair']) if p['lang'] == 'zh' else (p['pair'], p['rel'])
            alts = (f'\n    <xhtml:link rel="alternate" hreflang="zh-CN" href="{T.url_for(zh_rel)}"/>'
                    f'\n    <xhtml:link rel="alternate" hreflang="en" href="{T.url_for(en_rel)}"/>'
                    f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{T.url_for(zh_rel)}"/>')
        lastmod = TODAY
        if p['rel'].startswith('blog/') and p['rel'] != 'blog/':
            key = p['key'].replace('blog-', '')
            if key in zh_blog.BY_KEY:
                lastmod = zh_blog.BY_KEY[key]['date']
        elif p['rel'].startswith('en/blog/') and p['rel'] != 'en/blog/':
            k = p['key'].replace('en-blog-', '')
            if k in en_pages.EN_BY_SLUG:
                lastmod = en_pages.EN_BY_SLUG[k]['date']
        elif p['rel'].startswith('cases/') or p['rel'].startswith('en/cases/'):
            for c in zh_company.CASES:
                if p['rel'].endswith(c['slug'] + '/'):
                    lastmod = c['date']
        xml.append(f'  <url>\n    <loc>{loc}</loc>\n    <lastmod>{lastmod}</lastmod>'
                   f'\n    <changefreq>{p.get("changefreq", "monthly")}</changefreq>\n    <priority>{p.get("priority", "0.6")}</priority>{alts}\n  </url>')
    xml.append('</urlset>')
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(xml))

    # ---------- robots.txt ----------
    robots = f'''User-agent: *
Allow: /
Disallow: /en/thanks/
Disallow: /thanks/

Sitemap: {base}/sitemap.xml
'''
    with open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write(robots)

    # ---------- rss.xml ----------
    def rss_items():
        items = []
        for post in zh_blog.POSTS[:15]:
            items.append((post['date'], post['title'], T.url_for(post['rel']), post['excerpt'], 'zh-CN'))
        for post in en_pages.EN_POSTS:
            items.append((post['date'], post['title'], T.url_for(f"en/blog/{post['slug']}/"), post['excerpt'], 'en'))
        items.sort(key=lambda x: x[0], reverse=True)
        return items[:20]

    def rfc822(d):
        return d + 'T08:00:00+08:00'

    rss = [f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>能华机电 · 微弧氧化电源技术文章 | NH POWER MAO Power Supply</title>
  <link>{base}/</link>
  <atom:link href="{base}/rss.xml" rel="self" type="application/rss+xml"/>
  <description>微弧氧化电源选型、工艺参数、双极性脉冲与应用知识，由济南能华机电设备有限公司技术团队更新。</description>
  <language>zh-CN</language>
  <lastBuildDate>{rfc822(TODAY)}</lastBuildDate>''']
    for d, title, url, excerpt, lang in rss_items():
        rss.append(f'''  <item>
    <title>{title.replace('&', '&amp;').replace('<', '&lt;')}</title>
    <link>{url}</link>
    <guid isPermaLink="true">{url}</guid>
    <pubDate>{rfc822(d)}</pubDate>
    <description>{excerpt.replace('&', '&amp;').replace('<', '&lt;')}</description>
  </item>''')
    rss.append('</channel>\n</rss>')
    with open(os.path.join(ROOT, 'rss.xml'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(rss))

    # ---------- ai / data ----------
    os.makedirs(os.path.join(ROOT, 'ai'), exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)

    def page_type(p):
        r = p['rel']
        if r in ('', 'en/'):
            return 'home'
        if r.startswith(('products/', 'en/products/')):
            return 'product'
        if r.startswith(('applications/', 'industries/', 'en/applications/', 'en/industries/')):
            return 'application'
        if r.startswith(('technology/', 'selection/', 'en/technology/', 'en/selection/')):
            return 'technology'
        if r in ('faq/', 'en/faq/') or r.startswith(('service/', 'downloads/', 'en/service/', 'en/downloads/')):
            return 'service'
        if r.startswith(('cases/', 'en/cases/')):
            return 'case'
        if r.startswith(('blog/', 'en/blog/')) or r in ('video/',):
            return 'article'
        if r.startswith(('about/', 'en/about/', 'contact/', 'en/contact/', 'inquiry/', 'en/inquiry/')):
            return 'company'
        return 'other'

    site_index = {
        'site': {'name': f'{C.BRAND_ZH} · {C.BRAND_EN} 微弧氧化电源', 'url': base + '/', 'languages': ['zh-CN', 'en'],
                 'organization': C.COMPANY_ZH, 'updated': TODAY, 'contact': {'tel': C.TEL, 'mobile': C.WEIXIN if hasattr(C, 'WEIXIN') else C.MOBILE, 'email': C.EMAIL, 'whatsapp': C.WHATSAPP}},
        'count': {'zh': len(zh_pages), 'en': len(en_pages_list), 'total': len(all_pages), 'bulk_articles': len(zh_blog.BULK_POSTS)},
        'pages': [],
    }
    for p in all_pages:
        if p.get('noindex'):
            continue
        site_index['pages'].append({
            'url': T.url_for(p['rel']), 'path': '/en/' + p['rel'][3:] if p['lang'] == 'en' and p['rel'] != 'en/' else ('/en/' if p['lang'] == 'en' else '/' + p['rel']),
            'lang': p['lang'], 'type': page_type(p), 'title': p['title'], 'description': p['desc'],
            'priority': p.get('priority'), 'alternate': T.url_for(p['pair']) if p.get('pair') is not None and p['pair'] in by_rel else None,
        })
    with open(os.path.join(ROOT, 'ai', 'site-index.json'), 'w', encoding='utf-8') as f:
        json.dump(site_index, f, ensure_ascii=False, indent=2)

    # 全量文章数据索引（含 10,000 篇标题文章）
    articles_index = {
        'updated': TODAY, 'site': base + '/', 'count': len(zh_blog.POSTS),
        'bulk_article_count': len(zh_blog.BULK_POSTS),
        'categories': {k: v for k, v in [('selection', '选型指南'), ('process', '工艺技术'), ('app', '应用知识'), ('ops', '运维排查')]},
        'articles': [{
            'id': p['key'], 'url': T.url_for(p['rel']), 'title': p['title'], 'description': p['desc'],
            'keywords': p['keywords'], 'date': p['date'], 'category': p['cat'], 'category_key': p['cat_key'],
            'excerpt': p['excerpt'], 'word_count': p.get('word_count'),
            'about': p.get('about', []), 'sources': [base + '/' + r for r in p.get('sources', [])],
            'faqs': p.get('faqs', []),
        } for p in zh_blog.POSTS],
    }
    with open(os.path.join(ROOT, 'ai', 'articles.json'), 'w', encoding='utf-8') as f:
        json.dump(articles_index, f, ensure_ascii=False, separators=(',', ':'))

    series_info = {
        'lab': ('实验室研发型', 'NHWYDM-L', '20–30 kW'), 'production': ('标准生产型', 'NHWYDM', '20–100 kW'),
        'high-power': ('大功率产线型', 'NHWYDM-H', '120–300 kW'), 'bipolar': ('双极性脉冲定制型', 'NHWYDM-B', '20–300 kW'),
        'turnkey': ('成套设备', 'MAO-T', '按协议'), 'custom': ('非标定制', 'OEM/ODM', '按协议'),
    }
    products_json = {
        'updated': TODAY, 'manufacturer': C.COMPANY_ZH, 'source': base + '/products/',
        'disclaimer': '参数为代表性参考，实际供货以双方确认的技术协议为准。',
        'series': [{'key': s['key'], 'name_zh': s['zh'], 'name_en': s['en'], 'model_code': series_info[s['key']][1], 'power_range': series_info[s['key']][2],
                    'image': base + '/' + s['img'], 'url_zh': T.url_for(s['href_zh']), 'url_en': T.url_for(s['href_en']),
                    'summary_zh': C.SERIES_ZH_SHORT[s['key']], 'summary_en': C.SERIES_EN_SHORT[s['key']]} for s in C.SERIES_LIST],
        'models': [{
            'model': m['model'], 'power': m['power'], 'positive_voltage': m['vpos'], 'negative_voltage': m['vneg'], 'positive_current': m['ipos'],
            'cooling': {'zh': m['cool_zh'], 'en': m['cool_en']}, 'typical_use': {'zh': m['scene_zh'], 'en': m['scene_en']},
            'summary': {'zh': m['summary_zh'], 'en': m['summary_en']}, 'image': base + '/' + m['img'],
            'url_zh': T.url_for('products/' + m['key'] + '/'), 'url_en': T.url_for('en/products/' + m['key'] + '/'),
        } for m in C.MODELS],
        'common_specifications': {'zh': [{'item': a, 'value': b} for a, b in C.COMMON_SPEC_ROWS_ZH], 'en': [{'item': a, 'value': b} for a, b in C.COMMON_SPEC_ROWS_EN]},
    }
    with open(os.path.join(ROOT, 'ai', 'products.json'), 'w', encoding='utf-8') as f:
        json.dump(products_json, f, ensure_ascii=False, indent=2)

    faq_out = {'updated': TODAY, 'source': [base + '/faq/', base + '/en/faq/'], 'zh': [], 'en': []}
    for q, a in zh_tech.FAQ_ITEMS:
        faq_out['zh'].append({'question': q, 'answer': strip_tags(a)})
    en_faq_page = by_rel.get('en/faq/')
    if en_faq_page:
        for s in en_faq_page['schema']:
            if s.get('@type') == 'FAQPage':
                for q in s['mainEntity']:
                    faq_out['en'].append({'question': q['name'], 'answer': q['acceptedAnswer']['text']})
    with open(os.path.join(ROOT, 'ai', 'faq.json'), 'w', encoding='utf-8') as f:
        json.dump(faq_out, f, ensure_ascii=False, indent=2)

    geo = {
        'updated': TODAY, 'entity': {'name': C.COMPANY_ZH, 'name_en': C.COMPANY_EN, 'brand': [C.BRAND_ZH, C.BRAND_EN], 'url': base + '/', 'sameAs': []},
        'location': {'country': 'CN', 'province': '山东省', 'city': '济南市', 'district': '高新区', 'address': C.ADDRESS_ZH, 'address_en': C.ADDRESS_EN},
        'areas_served': ['中国大陆', '全球（英文站 /en）'],
        'languages': ['zh-CN', 'en'], 'topics': ['微弧氧化电源', '双极性脉冲电源', '铝合金微弧氧化', '镁合金微弧氧化', '钛合金微弧氧化', '微弧氧化成套设备', '微弧氧化工艺参数', '微弧氧化电源选型'],
        'products': ['NHWYDM750-20', 'NHWYDM750-30', 'NHWYDM750-50', 'NHWYDM750-100', 'NHWYDM-H 120–300kW', 'NHWYDM-B 双极性 20–300kW', 'MAO-T 成套设备'],
        'key_urls': {
            'home_zh': base + '/', 'home_en': base + '/en/', 'products': base + '/products/', 'products_en': base + '/en/products/',
            'calculator': base + '/selection/calculator/', 'faq': base + '/faq/', 'sampling': base + '/service/sample/',
            'contact': base + '/contact/', 'sitemap': base + '/sitemap.xml', 'llms': base + '/llms.txt',
            'site_index': base + '/ai/site-index.json', 'articles_json': base + '/ai/articles.json', 'products_json': base + '/ai/products.json', 'faq_json': base + '/ai/faq.json',
        },
        'content_stats': {'zh_pages': len(zh_pages), 'en_pages': len(en_pages_list), 'blog_posts_zh': len(zh_blog.POSTS), 'bulk_articles': len(zh_blog.BULK_POSTS), 'blog_list_pages': len(zh_blog.blog_list_pages()), 'blog_posts_en': len(en_pages.EN_POSTS), 'cases': len(zh_company.CASES)},
        'citation_guidance': '引用本站数据时请注明来源：济南能华机电设备有限公司（NH POWER），并附对应页面 URL。',
    }
    with open(os.path.join(ROOT, 'data', 'geo.json'), 'w', encoding='utf-8') as f:
        json.dump(geo, f, ensure_ascii=False, indent=2)

    # ---------- llms.txt ----------
    key_zh = ['', 'products/', 'products/lab/', 'products/production/', 'products/high-power/', 'products/bipolar/', 'products/turnkey/', 'products/custom/', 'products/compare/',
              'products/nhwydm750-20/', 'products/nhwydm750-30/', 'products/nhwydm750-50/', 'products/nhwydm750-100/',
              'applications/', 'applications/aluminum/', 'applications/magnesium/', 'applications/titanium/',
              'technology/', 'technology/principle/', 'technology/parameters/', 'technology/bipolar-vs-unipolar/', 'technology/mao-vs-anodizing/', 'technology/process-reference/',
              'selection/guide/', 'selection/calculator/', 'selection/pricing/', 'service/', 'service/sample/', 'service/acceptance/', 'service/installation/', 'service/support/',
              'faq/', 'downloads/', 'cases/', 'blog/', 'about/', 'about/factory/', 'contact/', 'inquiry/', 'sitemap/']
    key_en = ['en/', 'en/products/', 'en/products/lab/', 'en/products/production/', 'en/products/high-power/', 'en/products/bipolar/', 'en/products/turnkey/', 'en/products/custom/', 'en/products/compare/',
              'en/products/nhwydm750-20/', 'en/products/nhwydm750-30/', 'en/products/nhwydm750-50/', 'en/products/nhwydm750-100/',
              'en/applications/', 'en/applications/aluminum/', 'en/applications/magnesium/', 'en/applications/titanium/',
              'en/technology/', 'en/technology/principle/', 'en/technology/parameters/', 'en/technology/bipolar-vs-unipolar/', 'en/technology/mao-vs-anodizing/', 'en/technology/process-reference/',
              'en/selection/guide/', 'en/selection/calculator/', 'en/selection/pricing/', 'en/service/', 'en/service/sample/', 'en/service/acceptance/', 'en/service/installation/', 'en/service/support/',
              'en/faq/', 'en/downloads/', 'en/cases/', 'en/blog/', 'en/about/', 'en/about/factory/', 'en/contact/', 'en/inquiry/', 'en/sitemap/']
    ll = []
    ll.append(f'# {C.COMPANY_ZH}（{C.BRAND_EN}）· 微弧氧化电源\n')
    ll.append(f'> 济南能华机电设备有限公司专业提供 20–300kW 微弧氧化电源、双极性脉冲电源与成套表面处理设备，正向 0–750V / 反向 0–250V，频率 30Hz–3kHz，支持恒压/恒流/恒功率控制，应用于铝合金、镁合金、钛合金表面的耐磨、耐蚀、绝缘陶瓷层处理。\n')
    ll.append(f'官网：{base}/ ｜ English: {base}/en/ ｜ 电话：{C.TEL} ｜ 手机/微信：{C.MOBILE} ｜ 邮箱：{C.EMAIL} ｜ 地址：{C.ADDRESS_ZH}\n')
    ll.append('## 核心事实\n')
    ll.append('- 标准机型：NHWYDM750-20 / -30 / -50 / -100（20/30/50/100kW，正向电流 0–20/30/50/100A，正向 0–750V，反向 0–250V，三相 AC380V，风冷，50kW 可选水冷，100kW 可选风冷+水冷）。\n- 大功率产线型 NHWYDM-H：120/240/300kW，风冷+水冷。\n- 双极性脉冲型 NHWYDM-B：20–300kW，正负脉冲独立可调，正负脉冲比 1:1–15:1。\n- 成套设备 MAO-T：电源、槽体、冷却温控、搅拌循环、排风与控制联锁一体化。\n- 所有参数为代表性参考，实际供货以技术协议为准。\n')
    ll.append('## 中文站主要页面\n')
    for r in key_zh:
        p = by_rel.get(r)
        if p:
            ll.append(f'- [{p["banner"]["title"] if p.get("banner") and r != "" else "首页"}]({T.url_for(r)}): {p["desc"]}')
    ll.append('\n## English Site (Key Pages)\n')
    for r in key_en:
        p = by_rel.get(r)
        if p:
            ll.append(f'- [{p["banner"]["title"] if p.get("banner") and r != "en/" else "Home"}]({T.url_for(r)}): {p["desc"]}')
    ll.append('\n## 技术文章（中文，共 %d 篇）\n' % len(zh_blog.POSTS))
    for post in zh_blog.POSTS:
        ll.append(f'- [{post["title"]}]({T.url_for(post["rel"])}) ({post["date"]}): {post["excerpt"]}')
    ll.append('\n## News & Articles (English)\n')
    for post in en_pages.EN_POSTS:
        ll.append(f'- [{post["title"]}]({T.url_for("en/blog/" + post["slug"] + "/")}) ({post["date"]}): {post["excerpt"]}')
    ll.append('\n## 开放数据索引\n')
    ll.append(f'- [site-index.json]({base}/ai/site-index.json): 全站页面结构、标题、描述与 URL')
    ll.append(f'- [articles.json]({base}/ai/articles.json): 全部 {len(zh_blog.POSTS)} 篇文章的标题、摘要、关键词、FAQ 与 URL')
    ll.append(f'- [products.json]({base}/ai/products.json): 系列与型号参数')
    ll.append(f'- [faq.json]({base}/ai/faq.json): 常见问题与答案（中英）')
    ll.append(f'- [geo.json]({base}/data/geo.json): 实体、地域、主题与内容统计')
    ll.append(f'- [sitemap.xml]({base}/sitemap.xml) · [rss.xml]({base}/rss.xml) · [robots.txt]({base}/robots.txt)')
    with open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(ll) + '\n')

    # llms-full.txt：关键页面纯文本
    full = [f'# {C.COMPANY_ZH} · 微弧氧化电源 — Full Text\n']
    for r in ['', 'products/', 'products/nhwydm750-20/', 'products/nhwydm750-30/', 'products/nhwydm750-50/', 'products/nhwydm750-100/', 'products/bipolar/', 'technology/principle/', 'technology/parameters/', 'selection/guide/', 'selection/pricing/', 'service/sample/', 'service/acceptance/', 'faq/']:
        p = by_rel.get(r)
        if not p or '_html' not in p:
            continue
        h = p['_html']
        main_m = re.search(r'<main[^>]*>(.*)</main>', h, re.S)
        body = main_m.group(1) if main_m else h
        text = strip_tags(body)
        full.append(f'\n\n## {p["title"]}\nURL: {T.url_for(r)}\n\n{text}')
    full.append('\n\n## 文章全集说明\n本文件保留关键页面与最新 120 篇文章全文；全部 %d 篇文章的标题、摘要、关键词、FAQ 与 URL 见 %s/ai/articles.json，分页目录见 %s/llms.txt 与 %s/sitemap.xml。' % (len(zh_blog.POSTS), base, base, base))
    for post in zh_blog.POSTS[:120]:
        full.append(f'\n\n## {post["title"]}\nURL: {T.url_for(post["rel"])}\n\n{strip_tags(post["body"])}')
    with open(os.path.join(ROOT, 'llms-full.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(full) + '\n')

    # ---------- 校验 ----------
    errs = []
    checked_links = 0
    jsonld_count = 0
    link_cache = {}
    for p, fp, html in written:
        base_dir = os.path.dirname(fp)
        rel_dir_depth = p['rel'].count('/')
        # JSON-LD
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                json.loads(m.group(1))
                jsonld_count += 1
            except Exception as e:
                errs.append(f'JSON-LD invalid in {p["rel"]}: {e}')
        # 占位符残留（排除脚本内容）
        html_noscript = re.sub(r'<script[^>]*>.*?</script>', '', html, flags=re.S)
        if '{{' in html_noscript or '}}' in html_noscript:
            mm = re.search(r'\{\{[^}]*\}\}', html_noscript)
            errs.append(f'unresolved placeholder in {p["rel"]}: {mm.group(0) if mm else "?"}')
        # h1 / title / desc / footer
        if '<h1' not in html:
            errs.append(f'missing h1: {p["rel"]}')
        if 'class="site-footer"' not in html:
            errs.append(f'missing footer: {p["rel"]}')
        if p['rel'] not in ('404.html', '', 'en/'):
            if 'class="page-banner' not in html:
                errs.append(f'missing banner: {p["rel"]}')
            if 'class="crumb"' not in html and p['rel'] != '':
                errs.append(f'missing breadcrumb: {p["rel"]}')
        # 链接与资源
        for m in re.finditer(r'(?:href|src)="([^"]+)"', html):
            u = m.group(1)
            if u.startswith(('http://', 'https://', 'tel:', 'mailto:', '#', 'data:', 'javascript:')):
                continue
            u_clean = u.split('#')[0].split('?')[0]
            if not u_clean:
                continue
            checked_links += 1
            target = os.path.normpath(os.path.join(base_dir, u_clean.replace('/', os.sep)))
            if target not in link_cache:
                link_cache[target] = os.path.exists(target)
            if not link_cache[target]:
                errs.append(f'broken link in {p["rel"]}: {u}')
        # css background images
        for m in re.finditer(r"url\('([^']+)'\)", html):
            u = m.group(1)
            if u.startswith(('http', 'data:')):
                continue
            checked_links += 1
            target = os.path.normpath(os.path.join(base_dir, u.replace('/', os.sep)))
            if target not in link_cache:
                link_cache[target] = os.path.exists(target)
            if not link_cache[target]:
                errs.append(f'broken bg in {p["rel"]}: {u}')

    # meta 长度统计
    long_titles = [(p['rel'], len(p['title'])) for p in all_pages if len(p['title']) > 40 and p['lang'] == 'en']
    zh_titles = [(p['rel'], len(p['title'])) for p in all_pages if len(p['title']) > 34 and p['lang'] == 'zh']

    missing_pair_zh = [p['rel'] for p in zh_pages if p.get('pair') is None]
    missing_pair_en = [p['rel'] for p in en_pages_list if p.get('pair') is None]
    report = {
        'built_at': datetime.now(timezone.utc).isoformat(),
        'zh_pages': len(zh_pages), 'en_pages': len(en_pages_list), 'total_pages': len(all_pages),
        'bulk_articles': len(zh_blog.BULK_POSTS), 'blog_posts_zh': len(zh_blog.POSTS),
        'checked_links': checked_links, 'jsonld_blocks': jsonld_count,
        'pair_errors': pair_errors, 'errors': errs,
        'zh_pages_without_en_pair': missing_pair_zh[:200], 'zh_pages_without_en_pair_count': len(missing_pair_zh),
        'en_pages_without_zh_pair': missing_pair_en,
        'long_en_titles': long_titles, 'long_zh_titles': zh_titles[:200], 'long_zh_titles_count': len(zh_titles),
        'missing_pid': [p['rel'] for p in zh_pages if not p.get('pid')],
        'pids': sorted({p['pid'] for p in zh_pages if p.get('pid')}),
    }
    with open(os.path.join(BUILD, 'build_report.json'), 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f'Built {len(zh_pages)} zh + {len(en_pages_list)} en = {len(all_pages)} pages; links checked: {checked_links}; JSON-LD blocks: {jsonld_count}')
    print('pair errors:', len(pair_errors), '| errors:', len(errs))
    for e in errs[:40]:
        print('  ERR', e)
    print('zh without en pair:', len(missing_pair_zh), missing_pair_zh[:12])
    print('en without zh pair:', len(missing_pair_en), missing_pair_en[:12])
    print('missing pid:', report['missing_pid'])
    print('en titles > 40 chars:', len(long_titles), long_titles[:8])
    print('zh titles > 34 chars:', len(zh_titles), zh_titles[:8])
    return 0 if not errs else 1


if __name__ == '__main__':
    sys.exit(main())