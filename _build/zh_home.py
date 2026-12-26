# -*- coding: utf-8 -*-
"""中文首页（P01）。"""
import site_core as C
import templates as T
from icons import icon
import zh_blog


def _slide(active, bg, kicker, h1, sub, ctas, products, alt=''):
    ctas_html = ''
    for label, route, style in ctas:
        ctas_html += f'<a class="btn btn-{style}" href="{{{{{route}}}}}">{label}</a>'
    prods = ''.join(f'<img src="{{{{{p}}}}}" alt="{alt}" loading="lazy">' for p in products)
    return f'''
      <div class="hero-slide{' active' if active else ''}" aria-hidden="{'false' if active else 'true'}">
        <div class="hero-bg" style="background-image:url('{{{{{bg}}}}}')"></div>
        <div class="container hero-copy">
          <div class="hero-kicker">{kicker}</div>
          <h1>{h1}</h1>
          <p class="hero-sub">{sub}</p>
          <div class="hero-cta">{ctas_html}</div>
        </div>
        <div class="hero-products">{prods}</div>
      </div>'''


def home_page():
    slides = (
        _slide(True, 'assets/img/bg/bg-hero-1.jpg', 'MICRO-ARC OXIDATION POWER SUPPLY',
               '微弧氧化电源 20–300kW',
               '正向 0–750V / 反向 0–250V 连续可调，频率 30Hz–3kHz，恒压 / 恒流 / 恒功率，适配从实验室研发到量产线的铝、镁、钛合金表面处理。',
               [('查看产品中心', 'products/', 'primary'), ('获取选型方案', 'inquiry/', 'ghost-light')],
               ['assets/img/products/model-50.webp', 'assets/img/products/model-100.webp', 'assets/img/products/bipolar.webp'], '微弧氧化电源产品') +
        _slide(False, 'assets/img/bg/bg-hero-2.jpg', 'PRODUCTION LINE · BIPOLAR PULSE',
               '标准生产型 + 双极性定制，按工艺配电源',
               'NHWYDM750-20/30/50/100 四款标准机型，20–300kW 双极性脉冲正负独立可调、正负脉冲比 1:1–15:1，复杂件与镁合金也能均匀致密。',
               [('双极性脉冲定制', 'products/bipolar/', 'primary'), ('参数对比表', 'products/compare/', 'ghost-light')],
               ['assets/img/products/production.webp', 'assets/img/products/model-30.webp', 'assets/img/products/lab.webp'], '标准生产型微弧氧化电源') +
        _slide(False, 'assets/img/bg/bg-banner.jpg', 'FREE SAMPLING · CALCULATOR · TURNKEY',
               '先打样，再选型，成套交付',
               '寄 2–3 件工件免费打样看真实膜层；在线选型计算器 3 秒估算峰值电流、功率与机型；电源 + 槽体 + 冷却 + 培训一体化交付。',
               [('申请免费打样', 'service/sample/', 'primary'), ('打开选型计算器', 'selection/calculator/', 'ghost-light')],
               ['assets/img/products/turnkey.webp', 'assets/img/products/custom.webp', 'assets/img/products/model-20.webp'], '微弧氧化成套设备')
    )
    hero = f'''
<section class="hero" id="hero" aria-label="微弧氧化电源产品展示">
  {slides}
  <button class="hero-arrow hero-prev" type="button" data-hero-prev aria-label="上一张">{icon("arrow", "ico")}</button>
  <button class="hero-arrow hero-next" type="button" data-hero-next aria-label="下一张">{icon("arrow", "ico")}</button>
  <div class="hero-dots" role="tablist" aria-label="轮播指示">
    <button class="hero-dot active" type="button" aria-label="第 1 张" aria-current="true"></button>
    <button class="hero-dot" type="button" aria-label="第 2 张" aria-current="false"></button>
    <button class="hero-dot" type="button" aria-label="第 3 张" aria-current="false"></button>
  </div>
</section>'''

    services = f'''
<section class="home-services">
  <div class="container">
    <div class="hs-head">
      <div class="kicker">PRODUCTS & SOLUTIONS</div>
      <h2>微弧氧化电源产品及服务</h2>
      <p class="hs-sub">从一台电源到一个完整工段：按功率、波形与工艺选产品，按工件、材质与产能选方案，按打样结果定配置。</p>
    </div>
    <div class="service-cols">
      <div class="service-col">
        <div class="sc-icon">{icon("bolt", "ico")}</div>
        <h3>微弧氧化电源</h3>
        <div class="sc-arrow">{icon("chev-down", "ico")}</div>
        <ul>
          <li><a href="{{{{products/lab/}}}}">实验室研发型 20–30kW</a></li>
          <li><a href="{{{{products/production/}}}}">标准生产型 20–100kW</a></li>
          <li><a href="{{{{products/high-power/}}}}">大功率产线型 120–300kW</a></li>
          <li><a href="{{{{products/bipolar/}}}}">双极性脉冲定制型</a></li>
        </ul>
      </div>
      <div class="service-col">
        <div class="sc-icon">{icon("layers", "ico")}</div>
        <h3>应用领域</h3>
        <div class="sc-arrow">{icon("chev-down", "ico")}</div>
        <ul>
          <li><a href="{{{{applications/aluminum/}}}}">铝合金微弧氧化</a></li>
          <li><a href="{{{{applications/magnesium/}}}}">镁合金微弧氧化</a></li>
          <li><a href="{{{{applications/titanium/}}}}">钛合金微弧氧化</a></li>
          <li><a href="{{{{applications/}}}}">查看全部应用行业</a></li>
        </ul>
      </div>
      <div class="service-col">
        <div class="sc-icon">{icon("target", "ico")}</div>
        <h3>技术与选型</h3>
        <div class="sc-arrow">{icon("chev-down", "ico")}</div>
        <ul>
          <li><a href="{{{{technology/principle/}}}}">微弧氧化工作原理</a></li>
          <li><a href="{{{{selection/guide/}}}}">5 步选型指南</a></li>
          <li><a href="{{{{selection/calculator/}}}}">在线选型计算器</a></li>
          <li><a href="{{{{technology/process-reference/}}}}">工艺参数参考</a></li>
        </ul>
      </div>
      <div class="service-col">
        <div class="sc-icon">{icon("headset", "ico")}</div>
        <h3>服务与支持</h3>
        <div class="sc-arrow">{icon("chev-down", "ico")}</div>
        <ul>
          <li><a href="{{{{service/sample/}}}}">免费打样与工艺评估</a></li>
          <li><a href="{{{{service/acceptance/}}}}">交付与验收</a></li>
          <li><a href="{{{{service/installation/}}}}">安装调试与培训</a></li>
          <li><a href="{{{{service/support/}}}}">售后与备件</a></li>
        </ul>
      </div>
    </div>
  </div>
</section>'''

    products = f'''
<section class="section" id="home-products">
  <div class="container">
    <div class="section-head center-head" style="text-align:center;margin-left:auto;margin-right:auto">
      <div class="kicker">PRODUCT CENTER</div>
      <h2>微弧氧化电源产品中心</h2>
      <p class="section-sub">六大产品系列覆盖研发、生产、大功率与定制需求；所有机型均为正向 0–750V / 反向 0–250V，实际供货以技术协议为准。</p>
    </div>
    {T.series_tabs()}
    {T.series_grid()}
    <div style="text-align:center;margin-top:26px"><a class="btn btn-ghost" href="{{{{products/compare/}}}}">查看四款标准机型参数对比</a></div>
  </div>
</section>'''

    apps = ''.join(
        f'<a class="app-item" href="{{{{{a["href_zh"]}}}}}"><span class="ai-ico">{icon(a["icon"], "ico")}</span>'
        f'<span><strong>{a["zh"]}</strong><span>{a["desc_zh"]}</span></span></a>'
        for a in C.APPLICATIONS_LIST)
    home_apps = f'''
<section class="home-apps">
  <div class="container">
    <div class="section-head">
      <div class="kicker">APPLICATIONS</div>
      <h2>应用领域</h2>
      <p class="section-sub">铝、镁、钛合金及航空航天、汽车新能源、3C 电子、医疗器械等行业，按材质与工件结构提供针对性电源配置。</p>
    </div>
    <div class="app-strip">{apps}</div>
  </div>
</section>'''

    about = f'''
<section class="about-band">
  <div class="about-band-bg" style="background-image:url('{{{{assets/img/bg/bg-about.jpg}}}}')"></div>
  <div class="container">
    <div class="about-head">
      <div class="kicker">ABOUT NH POWER</div>
      <h2>关于能华机电</h2>
      <div class="about-line"></div>
      <p class="about-text">{C.COMPANY_ZH}专注微弧氧化电源、双极性脉冲电源与成套表面处理设备，提供 20–300kW 功率覆盖、非标定制、免费打样与全周期服务。我们坚持“先看工件与工艺，再定电源配置”，用电源 + 工艺的双重视角陪客户把产线稳定跑起来。</p>
    </div>
    <div class="about-stats">
      <div class="about-stat"><b>20–300kW</b><span>功率覆盖范围</span></div>
      <div class="about-stat"><b>6 大系列</b><span>研发 / 生产 / 大功率 / 双极 / 成套 / 定制</span></div>
      <div class="about-stat"><b>12 个月</b><span>标准机型整机质保（以合同为准）</span></div>
      <div class="about-stat"><b>1 个工作日</b><span>选型与报价响应</span></div>
    </div>
    <div class="about-links">
      <a href="{{{{about/}}}}"><span class="al-icon">{icon("users", "ico")}</span>关于我们</a>
      <a href="{{{{products/}}}}"><span class="al-icon">{icon("bolt", "ico")}</span>产品中心</a>
      <a href="{{{{service/sample/}}}}"><span class="al-icon">{icon("flask", "ico")}</span>免费打样</a>
      <a href="{{{{blog/}}}}"><span class="al-icon">{icon("book", "ico")}</span>技术文章</a>
      <a href="{{{{inquiry/}}}}"><span class="al-icon">{icon("chat", "ico")}</span>在线询价</a>
    </div>
  </div>
</section>'''

    news_cards = ''.join(zh_blog.news_card(p) for p in zh_blog.POSTS[:3])
    news = f'''
<section class="home-news">
  <div class="container">
    <div class="news-head">
      <div class="news-title"><span class="nt-big">NEWS</span><span class="nt-cn">新闻资讯</span><span class="nt-en">Latest articles &amp; guides</span></div>
      <a class="btn btn-ghost btn-sm" href="{{{{blog/}}}}">查看全部文章 {icon("arrow", "ico ico-sm")}</a>
    </div>
    <div class="news-grid">{news_cards}</div>
  </div>
</section>'''

    content = hero + services + products + home_apps + about + news + T.cta(
        '不确定该选多大功率？', '把工件材质、尺寸、挂具数量与目标膜厚告诉我们，工程师 1 个工作日内给出选型与配置建议；也可先申请免费打样。',
        [('在线询价', 'inquiry/', 'primary'), ('拨打 0531-68684888', 'tel:0531-68684888', 'ghost-light')])

    org_extra = {
        '@context': 'https://schema.org', '@type': 'WebPage', 'name': '微弧氧化电源_济南能华机电设备有限公司', 'url': C.BASE_URL + '/',
        'isPartOf': {'@id': C.BASE_URL + '/#website'}, 'about': {'@id': C.BASE_URL + '/#organization'},
        'primaryImageOfPage': C.BASE_URL + '/assets/img/og-cover.jpg',
        'description': '微弧氧化电源 20–300kW，正向 0–750V / 反向 0–250V，标准生产型、双极性脉冲型、大功率产线型与成套设备。',
    }
    return {
        'lang': 'zh', 'rel': '', 'key': 'home', 'nav': 'home', 'pid': 'P01',
        'title': '微弧氧化电源_20–300kW 双极性脉冲电源与成套设备_济南能华机电',
        'desc': f'{C.COMPANY_ZH}专业提供微弧氧化电源：20–300kW，正向 0–750V / 反向 0–250V，频率 30Hz–3kHz，支持恒压/恒流/恒功率与双极性脉冲定制，提供免费打样、选型计算器与成套交付。咨询 {C.TEL}。',
        'keywords': '微弧氧化电源,微弧氧化电源厂家,双极性微弧氧化电源,铝合金微弧氧化电源,镁合金微弧氧化电源,微弧氧化成套设备,济南能华机电',
        'banner': None, 'crumbs': [], 'content': content,
        'schema': [org_extra], 'og_image': 'assets/img/og-cover.jpg',
        'priority': '1.0', 'changefreq': 'daily', 'pair': 'en/',
    }