# -*- coding: utf-8 -*-
"""技术文章（新闻资讯）：列表页（分页）、详情页与卡片组件。"""
import json as _json
import math
import os as _os

import site_core as C
import templates as T
from zh_blog_data1 import POSTS as P1
from zh_blog_data2 import POSTS as P2

POSTS = sorted(P1 + P2, key=lambda p: p['date'], reverse=True)
CATS = [('all', '全部'), ('selection', '选型指南'), ('process', '工艺技术'), ('app', '应用知识'), ('ops', '运维排查')]
PER_PAGE = 60

# 每日自动发布：由 daily_publish.py 追加到 posts_extra.json 的文章，在这里并入全站
_EXTRA = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'posts_extra.json')
if _os.path.exists(_EXTRA):
    _key2cat = {'selection': '选型指南', 'process': '工艺技术', 'app': '应用知识', 'ops': '运维排查'}
    for _e in _json.load(open(_EXTRA, encoding='utf-8')):
        _e.setdefault('rel', 'blog/%s/' % _e['key'])
        _e.setdefault('cat_key', 'process')
        _e.setdefault('cat', _key2cat.get(_e['cat_key'], '工艺技术'))
        _e.setdefault('crumb', _e.get('title', '')[:22])
        _e.setdefault('seo_title', (_e.get('title', '') + '_济南能华机电')[:34])
        _e.setdefault('read', '约 6 分钟')
        _e.setdefault('cover', 'assets/img/products/model-50.webp')
        _e.setdefault('banner_sub', _e.get('excerpt', ''))
        _e.setdefault('related', [])
        _e.setdefault('product', 'products/')
        if not _e.get('date'):
            continue
        POSTS.append(_e)
    POSTS.sort(key=lambda p: p['date'], reverse=True)

# 微弧氧化电源 10,000 篇标题文章（由 gen_bulk_articles.py 从标题表生成）
_BULK = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'posts_titles.json')
if _os.path.exists(_BULK):
    _key2cat = {'selection': '选型指南', 'process': '工艺技术', 'app': '应用知识', 'ops': '运维排查'}
    for _e in _json.load(open(_BULK, encoding='utf-8')):
        _e.setdefault('rel', 'blog/%s/' % _e['key'])
        _e.setdefault('cat_key', 'process')
        _e.setdefault('cat', _key2cat.get(_e['cat_key'], '工艺技术'))
        _e.setdefault('crumb', _e.get('title', '')[:22])
        _e.setdefault('seo_title', (_e.get('title', '') + '_济南能华机电')[:34])
        _e.setdefault('read', '约 6 分钟')
        _e.setdefault('cover', 'assets/img/products/model-50.webp')
        _e.setdefault('banner_sub', _e.get('excerpt', ''))
        _e.setdefault('related', [])
        _e.setdefault('product', 'products/')
        if not _e.get('date'):
            continue
        POSTS.append(_e)
    POSTS.sort(key=lambda p: p['date'], reverse=True)

BY_KEY = {p['key']: p for p in POSTS}
BULK_POSTS = [p for p in POSTS if p['key'].startswith('mao-bulk-')]


def _date_parts(d):
    return d[5:], d[:4]


def news_card(post):
    md, y = _date_parts(post['date'])
    return (f'<article class="news-card">'
            f'<div class="nc-date"><b>{md}</b><span>{y}</span><span class="nc-cat">{post["cat"]}</span></div>'
            f'<h3 class="nc-title"><a href="{{{{{post["rel"]}}}}}">{post["title"]}</a></h3>'
            f'<a class="nc-cover" href="{{{{{post["rel"]}}}}}" aria-label="{post["title"]}"><img src="{{{{{post["cover"]}}}}}" alt="{post["title"]}" loading="lazy"></a>'
            f'<p class="nc-excerpt">{post["excerpt"]}</p>'
            f'<div class="nc-foot"><a class="news-more" href="{{{{{post["rel"]}}}}}">查看详情{'{icon}'}</a></div>'
            f'</article>').replace('{icon}', T.icon('arrow', 'ico ico-xs'))


def blog_card(post):
    return (f'<article class="blog-card" data-cat="{post["cat_key"]}">'
            f'<a class="bc-cover" href="{{{{{post["rel"]}}}}}" aria-label="{post["title"]}">'
            f'<img src="{{{{{post["cover"]}}}}}" alt="{post["title"]}" loading="lazy" width="480" height="270"></a>'
            f'<div class="bc-body"><div class="bc-meta"><span class="bc-cat">{post["cat"]}</span><time datetime="{post["date"]}">{post["date"]}</time></div>'
            f'<h3><a href="{{{{{post["rel"]}}}}}">{post["title"]}</a></h3>'
            f'<p>{post["excerpt"]}</p>'
            f'<a class="text-link" href="{{{{{post["rel"]}}}}}">阅读全文 {T.icon("arrow", "ico ico-sm")}</a></div></article>')


def article_schema(post):
    s = {
        '@context': 'https://schema.org', '@type': 'Article',
        'headline': post['title'], 'description': post['desc'],
        'datePublished': post['date'], 'dateModified': post['date'],
        'inLanguage': 'zh-CN',
        'author': {'@type': 'Organization', 'name': C.COMPANY_ZH, 'url': C.BASE_URL + '/'},
        'publisher': {'@type': 'Organization', '@id': C.BASE_URL + '/#organization'},
        'mainEntityOfPage': {'@type': 'WebPage', '@id': T.url_for(post['rel'])},
        'image': C.BASE_URL + '/' + post['cover'],
        'keywords': post['keywords'],
        'articleSection': post['cat'],
        'isAccessibleForFree': True,
    }
    if post.get('about'):
        s['about'] = [{'@type': 'Thing', 'name': x} for x in post['about']]
    kws = [k.strip() for k in str(post.get('keywords', '')).split(',') if k.strip()][:8]
    if kws:
        s['mentions'] = [{'@type': 'Thing', 'name': k} for k in kws]
    if post.get('word_count'):
        s['wordCount'] = post['word_count']
    if post.get('sources'):
        s['citation'] = [C.BASE_URL + '/' + r for r in post['sources']]
    return s


def faq_schema(post):
    faqs = post.get('faqs') or []
    if not faqs:
        return None
    return {
        '@context': 'https://schema.org', '@type': 'FAQPage',
        'mainEntity': [{
            '@type': 'Question', 'name': f.get('q', ''),
            'acceptedAnswer': {'@type': 'Answer', 'text': f.get('a', '')},
        } for f in faqs if f.get('q') and f.get('a')],
    }


def article_page(post):
    related = [BY_KEY[k] for k in post.get('related', []) if k in BY_KEY][:3]
    rel_posts = ''.join(
        f'<a class="related-post" href="{{{{{p["rel"]}}}}}"><span>{p["cat"]}</span><strong>{p["title"]}</strong></a>' for p in related)
    # 只取顶部候选，避免 10,000 篇文章下对每篇文章全量遍历
    top = POSTS[:8]
    recent_list = [q for q in top if q['key'] != post['key']][:4]
    if len(recent_list) < 4:
        for q in POSTS[8:18]:
            if q['key'] != post['key'] and q not in recent_list:
                recent_list.append(q)
            if len(recent_list) >= 4:
                break
    recent = ''.join(
        f'<li><a class="text-link" href="{{{{{p["rel"]}}}}}">{p["title"]}</a></li>'
        for p in recent_list)
    content = f'''
<section class="section">
  <div class="container">
    <div class="article-layout">
      <article class="article-body">
        <div class="article-meta">
          <span class="am-cat">{post["cat"]}</span>
          <time datetime="{post["date"]}">发表于 {post["date"]}</time>
          <span>阅读{post["read"].replace("约 ", "约 ")}</span>
          <span>济南能华机电 · 微弧氧化电源技术团队</span>
        </div>
        <div class="prose">{post["body"]}</div>
        <div class="article-cta">
          <h3>需要把文章里的方法用到您的工件上？</h3>
          <p>告诉我们材质、尺寸与目标膜厚，工程师会给出电源配置建议；也可以先申请免费打样，用实际膜层说话。</p>
          <a class="btn btn-white" href="{{{{inquiry/}}}}">在线询价</a>
          <a class="btn btn-ghost-light" href="{{{{service/sample/}}}}">免费打样</a>
        </div>
      </article>
      <aside class="article-aside">
        <div class="side-card">
          <h3>相关产品与工具</h3>
          <ul class="aside-links">
            <li><a class="text-link" href="{{{{products/}}}}">微弧氧化电源产品中心</a></li>
            <li><a class="text-link" href="{{{{{post["product"]}}}}}">查看推荐机型</a></li>
            <li><a class="text-link" href="{{{{selection/calculator/}}}}">在线选型计算器</a></li>
            <li><a class="text-link" href="{{{{faq/}}}}">常见问题 FAQ</a></li>
          </ul>
        </div>
        <div class="side-card blue">
          <h3>工艺顾问 1 对 1</h3>
          <p>电话：<a href="tel:{C.TEL}">{C.TEL}</a><br>手机/微信：<a href="tel:{C.MOBILE}">{C.MOBILE_DISPLAY_ZH}</a></p>
          <div class="aside-contact">
            <img src="{{{{assets/img/wechat-qr.png}}}}" alt="能华机电客服微信二维码" width="88" height="91" loading="lazy">
            <span>扫码加微信<b>{C.MOBILE_DISPLAY_ZH}</b>发工件照片，快速评估</span>
          </div>
        </div>
        <div class="side-card">
          <h3>延伸阅读</h3>
          <ul class="aside-links">{recent}</ul>
        </div>
      </aside>
    </div>
    <div class="related-posts">
      <h2>相关文章</h2>
      <div class="related-grid">{rel_posts}</div>
    </div>
  </div>
</section>'''
    schemas = [article_schema(post)]
    fs = faq_schema(post)
    if fs:
        schemas.append(fs)
    return {
        'lang': 'zh', 'rel': post['rel'], 'key': 'blog-' + post['key'], 'nav': 'blog', 'pid': 'P42',
        'title': post['seo_title'], 'desc': post['desc'], 'keywords': post['keywords'],
        'banner': {'kicker': post['cat'], 'title': post['title'], 'sub': post['banner_sub'], 'class': 'compact',
                   'bg': 'assets/img/bg/bg-banner.jpg'},
        'crumbs': [('新闻资讯', 'blog/'), (post['crumb'], None)],
        'content': content,
        'schema': schemas,
        'og_type': 'article', 'og_image': post['cover'],
        'priority': '0.7', 'changefreq': 'monthly',
        'pair': None,
    }


def _page_rel(n):
    return 'blog/' if n == 1 else 'blog/page/%d/' % n


def _pagination_html(page, total_pages):
    if total_pages <= 1:
        return ''
    nums = sorted(set([1, total_pages, page - 1, page, page + 1]) & set(range(1, total_pages + 1)))
    parts = []
    last = 0
    for n in nums:
        if last and n - last > 1:
            parts.append('<span class="page-gap">…</span>')
        if n == page:
            parts.append(f'<span class="page-current" aria-current="page">{n}</span>')
        else:
            parts.append(f'<a class="page-link" href="{{{{{_page_rel(n)}}}}}">{n}</a>')
        last = n
    prev = ''
    nxt = ''
    if page > 1:
        prev = f'<a class="page-link page-prev" href="{{{{{_page_rel(page - 1)}}}}}">上一页</a>'
    if page < total_pages:
        nxt = f'<a class="page-link page-next" href="{{{{{_page_rel(page + 1)}}}}}">下一页</a>'
    return (f'<nav class="pagination" aria-label="文章分页" style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin-top:28px">'
            f'{prev}{"".join(parts)}{nxt}</nav>')


def blog_list_page(page=1, per_page=PER_PAGE):
    total = len(POSTS)
    total_pages = max(1, math.ceil(total / per_page))
    page = min(max(1, int(page)), total_pages)
    chunk = POSTS[(page - 1) * per_page:page * per_page]
    cards = ''.join(blog_card(p) for p in chunk)
    if page == 1:
        filters = ''.join(f'<button class="pill filter-btn{" active" if k == "all" else ""}" type="button" data-filter="{k}">{label}</button>' for k, label in CATS)
        toolbar_tabs = f'<div class="pill-tabs" role="group" aria-label="文章分类">{filters}</div>'
    else:
        toolbar_tabs = '<div class="pill-tabs" role="group" aria-label="文章分页"><a class="pill" href="{{blog/}}">返回第 1 页</a></div>'
    pagination = _pagination_html(page, total_pages)
    page_label = f'第 {page} / {total_pages} 页' if total_pages > 1 else ''
    cta = T.cta('没找到您需要的工艺答案？', '把材质、工件尺寸与目标膜厚告诉我们，工程师会给出针对性的电源配置与工艺建议。', [('在线咨询工程师', 'inquiry/', 'primary'), ('申请免费打样', 'service/sample/', 'ghost')])
    content = f'''
<section class="section">
  <div class="container">
    <div class="blog-toolbar">
      {toolbar_tabs}
      <span class="table-note" style="margin:0">共 {total} 篇技术文章{(' · ' + page_label) if page_label else ''} · 持续更新</span>
    </div>
    <div class="blog-grid">{cards}</div>
    <p id="blogEmpty" class="notice" style="display:none">该分类文章正在整理中，欢迎先查看其他分类或直接咨询工程师。</p>
    {pagination}
    {cta}
  </div>
</section>'''
    itemlist = {
        '@context': 'https://schema.org', '@type': 'ItemList',
        'name': '微弧氧化电源技术文章' + ('（第%d页）' % page if page > 1 else ''),
        'numberOfItems': len(chunk),
        'itemListElement': [
            {'@type': 'ListItem', 'position': (page - 1) * per_page + i + 1, 'url': T.url_for(p['rel']), 'name': p['title']} for i, p in enumerate(chunk)
        ],
    }
    if page == 1:
        data = {
            'rel': 'blog/', 'key': 'blog',
            'title': '微弧氧化电源技术文章_选型指南与工艺知识_济南能华机电',
            'desc': '微弧氧化电源选型、功率计算、工艺参数、双极性与单极性对比、常见故障排查等技术文章，由济南能华机电技术团队持续更新。',
            'banner': {'kicker': 'NEWS & ARTICLES', 'title': '新闻资讯与技术文章', 'sub': '电源选型、工艺参数、应用知识与现场排查——把微弧氧化的经验写成可执行的方法。',
                       'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-50.webp']},
            'crumbs': [('新闻资讯', None)],
            'priority': '0.9', 'pair': 'en/blog/',
        }
    else:
        data = {
            'rel': _page_rel(page), 'key': 'blog-page-%d' % page,
            'title': '微弧氧化电源技术文章_第%d页_选型指南与工艺知识_济南能华机电' % page,
            'desc': '微弧氧化电源技术文章第 %d 页（共 %d 页）：选型指南、工艺参数、应用知识、故障排查与报价采购问答，由济南能华机电技术团队整理。' % (page, total_pages),
            'banner': {'kicker': 'NEWS & ARTICLES', 'title': '新闻资讯与技术文章（第 %d 页）' % page, 'sub': '电源选型、工艺参数、应用知识与现场排查——按页浏览全部技术文章。',
                       'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-50.webp']},
            'crumbs': [('新闻资讯', 'blog/'), ('第 %d 页' % page, None)],
            'priority': '0.3', 'pair': None,
        }
    return {
        'lang': 'zh', 'nav': 'blog', 'pid': 'P41',
        **data,
        'keywords': '微弧氧化电源选型,微弧氧化工艺参数,双极性脉冲微弧氧化,微弧氧化电源知识',
        'content': content, 'schema': [itemlist],
        'changefreq': 'weekly',
    }


def blog_list_pages(per_page=PER_PAGE):
    total_pages = max(1, math.ceil(len(POSTS) / per_page))
    return [blog_list_page(i, per_page) for i in range(1, total_pages + 1)]
