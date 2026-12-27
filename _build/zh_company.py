# -*- coding: utf-8 -*-
"""案例中心、关于我们、联系我们、询价、感谢、隐私政策、网站地图、404。"""
import site_core as C
import templates as T
from icons import icon
from zh_products import model_card


# ===========================================================================
# 案例中心（示例内容，上线前替换为真实项目档案）
# ===========================================================================
CASES = [
    {
        'slug': 'aluminum-heatsink-line', 'pid': 'P38', 'kind': '典型方案（示例）', 'kind_en': 'Solution example',
        'title_en': 'Aluminum Heat Sink Line: 50 kW Standard Production Configuration Review', 'crumb_en': 'Aluminum heat sink line',
        'sub_en': 'Starting from 2 parts per rack and a 25-minute cycle: how to size a 50 kW power supply, tank cooling and recipe.',
        'meta_en': ['Aluminum 6063', 'Heat sinks', 'NHWYDM750-50', 'Standard production type'],
        'excerpt_en': 'A worked example of deriving power and cooling from coating area and current density for aluminum heat sinks (illustrative, anonymised data).',
        'title': '铝合金散热器批量产线：50kW 标准生产型配置复盘',
        'crumb': '铝合金散热器产线方案',
        'date': '2026-11-28',
        'img': 'assets/img/products/production.webp',
        'sub': '从“单挂 2 件、节拍 25 分钟”出发，如何确定 50kW 电源、槽体冷却与工艺曲线。',
        'meta': ['铝合金 6063', '散热器', 'NHWYDM750-50', '标准生产型'],
        'excerpt': '以铝合金散热器为例，演示从成膜面积、电流密度到功率与冷却配置的完整推导过程（示例数据，已脱敏）。',
        'body': (
            '<h2>项目背景（示例）</h2><p>某铝加工企业计划新上一条铝合金散热器微弧氧化线，单件尺寸 300 × 120 × 40 mm，双面成膜；计划单挂 2 件、单槽节拍约 25 分钟，目标膜厚 25–35 μm，外观灰白均匀。</p>'
            '<h2>需求拆解</h2>'
            + T.data_table(['项目', '参数（示例）', '说明'], [
                ['材质', '6063 铝合金', '挤压型材，散热器结构，带翅片'], ['单件成膜面积', '约 2.8 dm²', '按双面及翅片有效表面估算'],
                ['单挂面积', '约 5.6 dm²（2 件）', '挂具接触点不计'], ['目标膜厚', '25–35 μm', '中性盐雾与外观要求'],
                ['节拍', '约 25 min/槽', '含上下料与漂洗'],
            ], first_col_header=True)
            + '<h2>电源配置推导</h2><p>取电流密度 10 A/dm²、工艺电压 650V：峰值电流 I = 5.6 × 10 = 56A；功率 P = 650 × 56 ÷ 1000 = 36.4kW；考虑 25% 余量及未来增加挂数，最终选择 <strong>NHWYDM750-100（100kW，0–100A）</strong> 并降载运行；若严格按单挂 5.6 dm² 且不扩产，50kW 机型也需控制面积在 4 dm² 以内。实际项目中通过优化挂具，将单挂面积控制在 4.0 dm²，匹配 <strong>NHWYDM750-50</strong>。</p>'
            '<h2>配套与工艺</h2><ul><li>槽体：PP 槽，配板式换热与空气搅拌；</li><li>冷却：按平均功率约 18–22kW 热负荷选型，槽温控制 15–30℃；</li><li>工艺曲线：起弧 9 A/dm² 恒流 2min → 分段升压至 650V → 恒压生长 18min → 分段降流熄弧；</li><li>保护：槽温超限与循环泵故障信号接入电源联锁。</li></ul>'
            '<h2>结果与启示（示例）</h2><p>按上述配置，批次膜厚差控制在可接受范围，边角无明显烧蚀。启示：① 散热器翅片有效面积容易被低估，必须展开计算；② 冷却与搅拌对膜层均匀性的影响不亚于电源；③ 若后续挂数增加，应提前按 100kW 预留扩容。</p>'
            + T.notice('本页为示例方案（已脱敏、数据为演示用），用于说明方案结构与推导方法，不代表特定客户的验收结果。上线前请替换为真实项目档案。', 'warn')
        ),
        'product': 'products/nhwydm750-50/',
    },
    {
        'slug': 'sample-magnesium-casting', 'pid': 'P39', 'kind': '打样实录（示例）', 'kind_en': 'Sampling record',
        'title_en': 'Magnesium Die Casting Sampling Record: From Incoming Parts to Coating Check', 'crumb_en': 'Magnesium die casting sampling',
        'sub_en': 'Thin-wall magnesium casting burning at ignition? See how low-current start, staged voltage rise and bipolar configuration were set.',
        'meta_en': ['Magnesium AZ91D', 'Die casting', 'NHWYDM750-30', 'Bipolar configuration'],
        'excerpt_en': 'A free sampling record for thin-wall AZ91D magnesium die castings: pre-treatment, staged voltage rise, bipolar ratio and coating check (example).',
        'title': '镁合金压铸件免费打样实录：从寄样到膜层检查',
        'crumb': '镁合金压铸件打样实录',
        'date': '2026-11-20',
        'img': 'assets/img/products/bipolar.webp',
        'sub': '薄壁镁合金压铸件起弧易烧蚀？看一次打样如何确定低电流起弧、分段升压与双极性配置。',
        'meta': ['镁合金 AZ91D', '压铸件', 'NHWYDM750-30', '双极性配置'],
        'excerpt': '薄壁镁合金压铸件的免费打样记录：前处理、分段升压、正负脉冲比与膜层检查过程（示例）。',
        'body': (
            '<h2>来样信息（示例）</h2><p>客户寄来 3 件 AZ91D 镁合金压铸件，尺寸约 160 × 90 × 12 mm，壁厚 1.8–2.5 mm，带两个 M4 螺孔与局部尖角；目标外观银灰、膜层致密，耐蚀要求较高。</p>'
            '<h2>打样步骤</h2>'
            + T.steps([
                ('样品检查与前处理', '确认无油污、无严重氧化皮；碱性脱脂 5min，弱酸活化 30s，纯水漂洗 2 次。'),
                ('低电流起弧', 'NHWYDM750-30 双极性配置，5 A/dm²、频率 200Hz、占空比 15%、软启动 1s，起弧 90s。'),
                ('分段升压', '每 30s 升压 15V 至 380V，观察火花由密集细点转为均匀微弧，无明显局部亮斑。'),
                ('生长与致密化', '380V 恒压生长 12min，加入正负比 2:1 的负脉冲 4min；槽温维持 22–26℃。'),
                ('熄弧与检查', '分段降流 60s 熄弧；纯水洗、干燥，检查外观、膜厚与烧蚀情况。'),
            ])
            + '<h2>打样结果（示例）</h2>'
            + T.data_table(['检查项', '结果（示例）', '备注'], [
                ['外观', '银灰色，整体均匀；螺孔边缘无烧蚀', '局部流挂痕迹来自槽液带出'], ['膜厚（参考）', '约 12–16 μm', '视条件测量'],
                ['结合力', '划格/弯折无剥落', '现场初查'], ['结论', '工艺可行，推荐 30kW 双极性配置', '量产建议先做 3 批验证'],
            ], first_col_header=True)
            + '<h2>给类似工件的建议</h2><ul><li>薄壁镁件优先低电流起弧（5–8 A/dm²），避免局部温升；</li><li>分段升压比“一步到位”更稳，且便于观察火花状态；</li><li>负脉冲（正负比 1:1–3:1）有助于抑制尖角烧蚀；</li><li>槽液温度控制在 15–30℃，并保证搅拌与循环。</li></ul>'
            + T.notice('本页为示例打样记录（数据脱敏、结果仅用于演示），不代表任何特定客户的验收结论；实际打样结果以书面报告为准。', 'warn')
        ),
        'product': 'products/nhwydm750-30/',
    },
    {
        'slug': 'bipolar-ti-medical', 'pid': 'P38', 'kind': '典型方案（示例）', 'kind_en': 'Solution example',
        'title_en': 'Titanium Medical Parts: Bipolar Pulse Power Supply Configuration', 'crumb_en': 'Titanium medical bipolar solution',
        'sub_en': 'Porous structures, thin walls and curved surfaces: uniform coating with bipolar pulses and multi-stage recipes.',
        'meta_en': ['Titanium TC4', 'Medical devices', 'NHWYDM-B 50 kW', 'Bipolar pulse'],
        'excerpt_en': 'Bipolar pulse configuration for TC4 titanium medical parts: recipe, process window and traceability requirements (example).',
        'title': '钛合金医疗器械零件：双极性脉冲电源配置方案',
        'crumb': '钛合金医疗件双极性方案',
        'date': '2026-11-12',
        'img': 'assets/img/products/bipolar.webp',
        'sub': '多孔结构、薄壁与复杂曲面：用双极性脉冲与多段曲线实现均匀成膜。',
        'meta': ['钛合金 TC4', '医疗器械', 'NHWYDM-B 50kW', '双极性脉冲'],
        'excerpt': '面向钛合金医疗器械零件的双极性脉冲配置：工艺曲线、参数窗口与记录追溯要求（示例）。',
        'body': (
            '<h2>背景与难点（示例）</h2><p>某医疗器械企业试制 TC4 钛合金手术器械零件，形状细长、带曲面与孔槽，要求表面形成均匀的陶瓷层并保持尺寸，且需记录工艺参数用于验证。</p>'
            '<h2>电源配置</h2>'
            + T.data_table(['配置项', '选型（示例）', '理由'], [
                ['机型', 'NHWYDM-B 50kW 双极性', '单挂面积约 3.2 dm²，预留余量'],
                ['正 / 负电压', '0–750V / 0–250V', '覆盖钛合金工艺并留余量'],
                ['正负脉冲比', '1:1–5:1 可调', '均匀电场、促进致密化'],
                ['控制与记录', 'DSP+PLC+触摸屏；RS485；工艺曲线存储', '满足工艺追溯需求'],
                ['冷却', '强制风冷（可选水冷）', '车间环境与槽液热负荷评估'],
            ], first_col_header=True)
            + '<h2>工艺曲线思路</h2><ul><li>起弧：8 A/dm² 恒流，频率 400Hz，占空比 20%；</li><li>生长：分段升压至 520V，保持恒压 12min；</li><li>致密化：正负比 3:1，负脉冲 5min；</li><li>熄弧：60s 降流，纯水洗、干燥。</li></ul>'
            '<h2>实施要点</h2><ul><li>挂具采用钛制多点接触，避免局部电流集中；</li><li>工件入槽前充分润湿，避免孔槽内气泡残留；</li><li>记录每批的电压、电流、槽温与时间，按曲线存档。</li></ul>'
            + T.notice('本页为示例方案，涉及医疗器械用途的工艺验证与注册合规由客户按相关法规完成；我们提供电源、打样与记录支持。', 'warn')
        ),
        'product': 'products/bipolar/',
    },
    {
        'slug': 'delivery-100kw', 'pid': 'P40', 'kind': '交付纪实（示例）', 'kind_en': 'Delivery record',
        'title_en': 'NHWYDM750-100 Delivery & Acceptance Record: From FAT to On-Part Trial', 'crumb_en': '100 kW delivery record',
        'sub_en': 'From insulation and dielectric tests to no-load/load tests and on-part trial: what a 100 kW power supply goes through before delivery.',
        'meta_en': ['NHWYDM750-100', 'Factory acceptance test', 'Site acceptance test', 'Standard production type'],
        'excerpt_en': 'Delivery record of an NHWYDM750-100: FAT items, packing and shipping, site installation, commissioning and acceptance checklist (example).',
        'title': 'NHWYDM750-100 交付与验收纪实：出厂测试到带料试机',
        'crumb': '100kW 交付与验收纪实',
        'date': '2026-11-05',
        'img': 'assets/img/products/model-100.webp',
        'sub': '从绝缘耐压、空载/带载测试到现场带料试机，一台 100kW 电源交付前要过哪些关？',
        'meta': ['NHWYDM750-100', '出厂测试 FAT', '现场验收 SAT', '标准生产型'],
        'excerpt': '一台 NHWYDM750-100 的交付纪实：FAT 测试项目、包装发运、现场安装调试与验收清单（示例）。',
        'body': (
            '<h2>订单概况（示例）</h2><p>华东地区某铝加工企业采购一台 NHWYDM750-100（100kW）用于铝合金工件批量生产，配套现场既有槽体与冷却系统改造，要求完成现场带料试机后验收。</p>'
            '<h2>出厂测试（FAT）</h2>'
            + T.data_table(['测试项目', '测试内容', '结果（示例）'], [
                ['外观与结构', '机柜、标识、接线、附件', '通过'], ['绝缘与耐压', '主回路对地绝缘、工频耐压', '通过'],
                ['空载电压', '正向 0–750V、反向 0–250V', '调节范围符合'], ['恒流 / 恒压精度', '设定值与实测偏差', '≤ 1%'],
                ['保护动作', '过流、过压、过热、短路模拟', '逐项动作正常'], ['连续带载', '带载运行 4h，温升稳定', '通过'],
            ], first_col_header=True)
            + '<h2>现场安装与调试</h2><ul><li>核对进线容量与相序，接地电阻符合要求；</li><li>更换匹配截面的输出电缆，检查槽体阴极与母排连接；</li><li>接入槽温度传感器与循环泵状态信号，验证联锁；</li><li>空载启动、软启动 1s、急停与报警测试正常。</li></ul>'
            '<h2>带料试机与验收</h2><p>使用客户实际铝合金工件试机，调用三段工艺曲线；首件检查外观、膜厚与边角情况，记录电压、电流、槽温与时间。双方按技术协议逐项核对后签署验收单，设备进入质保期。</p>'
            + T.notice('本页为示例交付纪实，用于展示交付与验收流程，具体项目信息已脱敏；验收项目与标准以双方技术协议为准。', 'warn')
        ),
        'product': 'products/nhwydm750-100/',
    },
]
CASE_BY_SLUG = {c['slug']: c for c in CASES}


def case_detail_page(c):
    rel = 'cases/' + c['slug'] + '/'
    chips = ''.join(f'<span class="chip">{x}</span>' for x in c['meta'])
    rec = None
    for m in C.MODELS:
        if c['product'].endswith(m['key'] + '/'):
            rec = m
    rec_html = ''
    if rec:
        rec_html = f'<div class="product-strip"><div class="ps-copy"><h3>文中推荐：{rec["model"]}（{rec["power"]}）</h3><p>{rec["summary_zh"]}</p><a class="btn btn-primary" href="{{{{{c["product"]}}}}}">查看产品详情</a> <a class="btn btn-ghost" href="{{{{inquiry/}}}}">获取报价</a></div><div class="ps-imgs"><img src="{{{{{rec["img"]}}}}}" alt="{rec["model"]}" loading="lazy"></div></div>'
    related_cases = ''.join(
        f'<a class="related-post" href="{{{{cases/{x["slug"]}/}}}}"><span>{x["kind"]}</span><strong>{x["title"]}</strong></a>'
        for x in CASES if x['slug'] != c['slug'])
    content = f'''
<section class="section">
  <div class="container">
    <div class="article-layout">
      <article class="article-body">
        <div class="article-meta"><span class="am-cat">{c["kind"]}</span><span>{c["date"]}</span><span>济南能华机电 · 应用工程部</span></div>
        <div class="chips" style="margin-bottom:22px">{chips}</div>
        <div class="prose">{c["body"]}</div>
        {rec_html}
      </article>
      <aside class="article-aside">
        <div class="side-card blue">
          <h3>类似项目需要评估？</h3>
          <p>把工件、材质与产能告诉我们，工程师会给出电源配置与工艺建议。</p>
          <p style="margin-top:10px">电话：<a href="tel:{C.TEL}">{C.TEL}</a></p>
          <div style="margin-top:12px"><a class="btn btn-white btn-sm" href="{{{{inquiry/}}}}">在线咨询</a></div>
        </div>
        <div class="side-card">
          <h3>其他案例与纪实</h3>
          <ul class="aside-links">{related_cases}</ul>
        </div>
      </aside>
    </div>
  </div>
</section>
{T.cta('想验证您的工件是否适合微弧氧化？', '先寄 2–3 件样品做免费打样，拿到真实膜层结果后再决定电源配置。', [('申请免费打样', 'service/sample/', 'primary'), ('查看全部案例', 'cases/', 'ghost')])}'''
    i = CASES.index(c)
    return {
        'lang': 'zh', 'rel': rel, 'key': 'case-' + c['slug'], 'nav': 'cases', 'pid': c['pid'],
        'title': c['title'] + '_微弧氧化电源应用案例_济南能华机电',
        'desc': c['excerpt'],
        'keywords': '微弧氧化电源案例,' + ','.join(c['meta'][:3]),
        'banner': {'kicker': c['kind'] + ' · CASE STUDY', 'title': c['title'], 'sub': c['sub'], 'class': 'compact',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': [c['img']]},
        'crumbs': [('案例中心', 'cases/'), (c['crumb'], None)],
        'content': content,
        'schema': [{
            '@context': 'https://schema.org', '@type': 'Article', 'headline': c['title'], 'description': c['excerpt'],
            'datePublished': c['date'], 'dateModified': c['date'], 'inLanguage': 'zh-CN',
            'author': {'@type': 'Organization', 'name': C.COMPANY_ZH}, 'publisher': {'@id': C.BASE_URL + '/#organization'},
            'mainEntityOfPage': T.url_for(rel), 'image': C.BASE_URL + '/' + c['img'],
        }],
        'og_type': 'article', 'og_image': c['img'],
        'priority': '0.65', 'changefreq': 'monthly', 'pair': 'en/cases/' + c['slug'] + '/',
    }


def cases_overview():
    cards = ''
    for c in CASES:
        cards += (f'<article class="case-card"><a class="cc-cover" href="{{{{cases/{c["slug"]}/}}}}" aria-label="{c["title"]}">'
                  f'<img src="{{{{{c["img"]}}}}}" alt="{c["title"]}" loading="lazy"></a>'
                  f'<div class="cc-body"><div class="cc-tag">{c["kind"]}</div><h3><a href="{{{{cases/{c["slug"]}/}}}}">{c["title"]}</a></h3>'
                  f'<p>{c["excerpt"]}</p><a class="text-link" href="{{{{cases/{c["slug"]}/}}}}">查看详情 {icon("arrow", "ico ico-sm")}</a></div></article>')
    content = f'''
<section class="section">
  <div class="container">
    {T.notice('说明：以下案例与纪实为<strong>示例内容</strong>（已脱敏、数据仅用于展示方案推导与写作口径），不代表特定客户的验收结论。正式上线前请由业务团队替换为真实项目档案，并取得客户授权。', 'warn')}
    <div class="case-grid" style="margin-top:24px">{cards}</div>
  </div>
</section>
{T.cta('想看与您工艺相近的案例？', '告诉我们材质、工件与产能，我们可以提供更有针对性的方案说明（可签署保密协议）。', [('联系工程师', 'inquiry/', 'primary'), ('查看产品中心', 'products/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'cases/', 'key': 'cases', 'nav': 'cases', 'pid': 'P37',
        'title': '微弧氧化电源案例中心_应用方案/打样实录/交付纪实_济南能华机电',
        'desc': '微弧氧化电源应用案例与项目纪实：铝合金散热器产线配置、镁合金压铸件打样、钛合金医疗件双极性方案、100kW 电源交付验收（示例内容，上线前替换真实项目）。',
        'keywords': '微弧氧化电源案例,微弧氧化应用案例,微弧氧化电力案例,微弧氧化项目',
        'banner': {'kicker': 'CASES & RECORDS', 'title': '案例中心', 'sub': '应用方案、打样实录与交付纪实——看电源配置如何从工件与工艺推导出来。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/production.webp', 'assets/img/products/model-100.webp']},
        'crumbs': [('案例中心', None)],
        'content': content,
        'schema': [{'@context': 'https://schema.org', '@type': 'ItemList', 'name': '微弧氧化电源案例',
                    'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': c['title'], 'url': T.url_for('cases/' + c['slug'] + '/')} for i, c in enumerate(CASES)]}],
        'priority': '0.85', 'changefreq': 'monthly', 'pair': 'en/cases/',
    }


def all_case_pages():
    return [cases_overview()] + [case_detail_page(c) for c in CASES]


# ===========================================================================
# 关于我们
# ===========================================================================
def about_page():
    content = f'''
<section class="section">
  <div class="container">
    <div class="about-intro-grid">
      <div>
        <div class="kicker">ABOUT NH POWER</div>
        <h2 style="font-size:30px;margin:8px 0 16px">专注微弧氧化电源与成套表面处理设备</h2>
        <div class="prose" style="max-width:620px">
          <p>{C.COMPANY_ZH}位于{C.ADDRESS_ZH}，是一家专注于微弧氧化电源、双极性脉冲电源及成套表面处理设备的研发、制造与服务型企业。</p>
          <p>我们围绕铝、镁、钛合金等轻金属的表面处理需求，提供从 20kW 到 300kW 的功率配置、从实验室研发到量产线的工艺适配，以及非标定制与交钥匙交付。我们相信，一台好电源不仅要“参数漂亮”，更要在客户的槽体、工件与班次里长期稳定运行。</p>
          <p>我们的团队由电源电气、PLC 控制与表面处理工艺人员组成，能够用“电源 + 工艺”的双重视角与客户沟通：先理解工件与膜层目标，再决定电源配置，而不是把标准机硬塞给客户。</p>
        </div>
        <div class="about-tag-grid">
          <div class="about-tag"><strong>20–300kW</strong><span>功率覆盖范围</span></div>
          <div class="about-tag"><strong>6 大产品系列</strong><span>研发 / 生产 / 大功率 / 双极 / 成套 / 定制</span></div>
          <div class="about-tag"><strong>1 对 1</strong><span>工艺顾问与选型支持</span></div>
        </div>
      </div>
      <div class="about-photo"><img src="{{{{assets/img/scenes/scene-workshop.webp}}}}" alt="能华机电微弧氧化电源装配现场" width="864" height="864" loading="lazy"></div>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head center-head" style="text-align:center;margin-left:auto;margin-right:auto"><div class="kicker">WHAT WE DO</div><h2>我们提供的核心能力</h2></div>
    {T.cards_grid([
        T.icon_card('bolt', '微弧氧化电源', 'NHWYDM 系列 20–100kW 标准机型与 120–300kW 大功率机型，正向 0–750V / 反向 0–250V。', 'products/production/', '查看产品'),
        T.icon_card('pulse', '双极性脉冲定制', '正负脉冲独立可调、正负比 1:1–15:1，面向复杂件、镁合金、钛合金与致密化需求。', 'products/bipolar/', '查看双极性'),
        T.icon_card('layers', '成套设备交钥匙', '电源、槽体、冷却温控、搅拌循环、排风与控制联锁一体化集成与调试。', 'products/turnkey/', '查看成套设备'),
        T.icon_card('flask', '打样与工艺支持', '免费打样、工艺曲线建议、产线放大与操作培训，帮助新工艺更快落地。', 'service/sample/', '申请打样'),
        T.icon_card('wrench', '非标与老线改造', '特殊电压、电流、波形、通讯与既有槽体对接，按协议设计与改造。', 'products/custom/', '查看非标定制'),
        T.icon_card('headset', '售后与备件', '质保、响应、远程诊断、备件供应与现场服务，覆盖设备全生命周期。', 'service/support/', '查看售后'),
    ], 3)}
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head center-head" style="text-align:center;margin-left:auto;margin-right:auto"><div class="kicker">HOW WE WORK</div><h2>我们的工作方式</h2></div>
    {T.steps([
        ('先看工件与工艺', '先了解材质、工件结构与膜层目标，再谈电源配置，避免“只看功率”的选型。'),
        ('用数据说话', '条件允许时先打样，用膜层结果与工艺曲线验证可行性，再放大到产线。'),
        ('把边界写清楚', '技术协议写清参数、配置、验收、交付文件与售后范围，减少后期争议。'),
        ('长期陪跑', '从安装培训到日常点检、备件与工艺优化，做客户长期的电源伙伴。'),
    ])}
    <div style="margin-top:30px;display:flex;gap:12px;flex-wrap:wrap">
      <a class="btn btn-primary" href="{{{{about/factory/}}}}">查看工厂与检测设备</a>
      <a class="btn btn-ghost" href="{{{{about/certificates/}}}}">资质与质量承诺</a>
      <a class="btn btn-ghost" href="{{{{contact/}}}}">联系我们</a>
    </div>
  </div>
</section>
{T.cta('想更了解我们的产品与团队？', '欢迎来电或到厂参观；也可以先寄样打样，体验我们的响应速度与工艺支持。', [('预约沟通', 'contact/', 'primary'), ('免费打样', 'service/sample/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'about/', 'key': 'about', 'nav': 'about', 'pid': 'P44',
        'title': '关于我们_济南能华机电设备有限公司_微弧氧化电源厂家',
        'desc': '济南能华机电设备有限公司专注微弧氧化电源、双极性脉冲电源及成套表面处理设备，提供 20–300kW 功率覆盖、非标定制、免费打样与全周期服务。',
        'keywords': '济南能华机电,微弧氧化电源厂家,微弧氧化电源公司,NH POWER',
        'banner': {'kicker': 'ABOUT US', 'title': '关于能华机电', 'sub': '专注微弧氧化电源与成套表面处理设备：用电源 + 工艺的双重视角，陪客户把产线稳定跑起来。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/turnkey.webp']},
        'crumbs': [('关于我们', None)],
        'content': content,
        'schema': [{'@context': 'https://schema.org', '@type': 'AboutPage', 'name': '关于济南能华机电设备有限公司', 'url': T.url_for('about/'), 'mainEntity': {'@id': C.BASE_URL + '/#organization'}}],
        'priority': '0.8', 'changefreq': 'monthly', 'pair': 'en/about/',
    }


def factory_page():
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">我们把生产与检测分为“装配布线—电气调试—出厂测试—包装发运”四个环节。下面的实拍来自我们提供的产品与现场素材，展示了机柜装配、内部布线、成排待发机柜与生产区域。</p>
    <div class="gallery">
      <figure><img src="{{{{assets/img/scenes/scene-row.webp}}}}" alt="成排装配完成的微弧氧化电源机柜" loading="lazy"><figcaption><b>成排待发机柜</b> · 标准化机柜装配与出厂前通电视检</figcaption></figure>
      <figure><img src="{{{{assets/img/scenes/scene-cabinet.webp}}}}" alt="微弧氧化电源机柜内部接线与功率单元" loading="lazy"><figcaption><b>机柜内部</b> · 功率单元、控制板与电气布线</figcaption></figure>
      <figure><img src="{{{{assets/img/scenes/scene-workshop.webp}}}}" alt="能华机电生产车间现场" loading="lazy"><figcaption><b>生产现场</b> · 机柜就位与出厂前检查</figcaption></figure>
      <figure><img src="{{{{assets/img/scenes/scene-montage.webp}}}}" alt="微弧氧化电源生产与装配区域" loading="lazy"><figcaption><b>装配区域</b> · 多台机柜联调与出厂测试</figcaption></figure>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">QUALITY CONTROL</div><h2>从装配到出厂的检测流程</h2></div>
    {T.steps([
        ('来料与器件检验', '功率模块、变压器、风机、控制器等关键器件按清单核对型号与合格证明。'),
        ('装配与布线检查', '检查母排、端子、接地、线号与走线，确保高压与弱电分离、紧固可靠。'),
        ('电气调试', '上电前绝缘检查；核对控制逻辑、采样校准、软启动与保护阈值。'),
        ('出厂测试（FAT）', '空载、负载、恒流/恒压精度、保护动作、连续带载与通讯联调，并记录数据。'),
        ('包装与发运', '随机文件、附件清单核对，按合同约定包装并安排发运。'),
    ])}
    <div class="notice">{icon("target", "ico notice-ico")}<div>关于营业执照、体系认证、产品检测报告与专利等资质文件，请查看 <a href="{{{{about/certificates/}}}}">资质与质量承诺</a> 页面；目前部分扫描件正在整理，正式上线前由市场部补充。</div></div>
  </div>
</section>
{T.cta('欢迎到厂参观或视频验厂', '可预约现场或线上视频看机，直观了解装配、布线、测试与出厂验收流程。', [('预约参观 / 看机', 'contact/', 'primary'), ('查看交付与验收', 'service/acceptance/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'about/factory/', 'key': 'about-factory', 'nav': 'about', 'pid': 'P45',
        'title': '工厂与检测设备_微弧氧化电源装配与出厂测试_济南能华机电',
        'desc': '济南能华机电工厂与检测：机柜装配布线、电气调试、出厂测试（FAT）、连续带载与包装发运；支持预约到厂参观或视频验厂。',
        'keywords': '能华机电工厂,微弧氧化电源生产,微弧氧化电源检测,微弧氧化电源出厂测试',
        'banner': {'kicker': 'FACTORY & EQUIPMENT', 'title': '工厂与检测设备', 'sub': '装配布线、电气调试、出厂测试与包装发运——一台电源出厂前要过的关。',
                   'bg': 'assets/img/scenes/scene-row.webp', 'class': 'workshop', 'imgs': ['assets/img/products/high-power.webp']},
        'crumbs': [('关于我们', 'about/'), ('工厂与检测设备', None)],
        'content': content, 'schema': [], 'priority': '0.7', 'changefreq': 'monthly', 'pair': 'en/about/factory/',
    }


def certificates_page():
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:880px">
      <p class="page-lead">资质证书是 B 端客户审核与合作的基础。本页用于展示营业执照、管理体系认证、产品检测报告与知识产权等文件；目前部分扫描件正在整理，正式上线前由市场部补全。</p>
    </div>
    {T.notice('以下为资料占位：请仅上传真实、在有效期内的文件，并核对证号与认证范围；未取得或未核实的认证请勿对外展示。', 'warn')}
    {T.cards_grid([
        T.icon_card('award', '营业执照', '公司主体资质扫描件与统一社会信用代码（待补充）。', None, ''),
        T.icon_card('shield', '管理体系认证', '如 ISO 9001 等体系认证（如已取得，请补充证书编号与颜色扫描件）。', None, ''),
        T.icon_card('doc', '产品检测报告', '微弧氧化电源的出厂检验报告 / 第三方检测报告（待补充）。', None, ''),
        T.icon_card('book', '知识产权与软著', '专利证书、软件著作权等（待补充）。', None, ''),
    ], 4)}
    <div class="section-head" style="margin-top:48px"><div class="kicker">QUALITY COMMITMENT</div><h2>我们的质量承诺</h2></div>
    {T.checklist(['关键器件按清单核对型号与合格证明，不用来路不明的“替代件”；', '出厂前完成绝缘耐压、空载、负载、精度、保护与连续带载等测试；', '随机提供合格证、操作手册、电气图、出厂检验报告与装箱单；', '整机质保 12 个月（以合同为准），工作时间 2 小时内响应；', '技术参数与选型建议如实说明边界，不夸大、不虚标功率；', '对客户工件与工艺信息严格保密，可按需签署保密协议。'], cols=2)}
  </div>
</section>
{T.cta('需要盖章版资质文件用于投标或审核？', '请联系我们，提供公司名称与所需文件清单，市场部会按流程准备。', [('联系市场部', 'contact/', 'primary'), ('查看工厂与检测设备', 'about/factory/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'about/certificates/', 'key': 'about-certificates', 'nav': 'about', 'pid': 'P46',
        'title': '资质证书与质量承诺_济南能华机电设备有限公司',
        'desc': '济南能华机电资质证书与质量承诺：营业执照、体系认证、检测报告与知识产权（部分待补充），以及关键器件、出厂测试与质保承诺。',
        'keywords': '能华机电资质,微弧氧化电源资质,微弧氧化电源质量,济南能华机电证书',
        'banner': {'kicker': 'QUALIFICATIONS & QUALITY', 'title': '资质证书与质量承诺', 'sub': '真实、可核对、在有效期内——资质信息持续整理中，质量承诺公开透明。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/production.webp']},
        'crumbs': [('关于我们', 'about/'), ('资质证书', None)],
        'content': content, 'schema': [],
        'priority': '0.6', 'changefreq': 'monthly', 'pair': None,
    }


# ===========================================================================
# 联系我们 / 询价 / 感谢
# ===========================================================================
def contact_page():
    content = f'''
<section class="section">
  <div class="container">
    <div class="contact-grid">
      <div>
        <div class="contact-cards">
          <div class="contact-card"><div class="ico-badge">{icon("pin", "ico")}</div><div><h3>公司地址</h3><p>{C.ADDRESS_ZH}</p></div></div>
          <div class="contact-card"><div class="ico-badge">{icon("headset", "ico")}</div><div><h3>服务热线</h3><a href="tel:{C.TEL}">{C.TEL}</a><p>{C.HOURS_ZH}</p></div></div>
          <div class="contact-card"><div class="ico-badge">{icon("phone", "ico")}</div><div><h3>手机 / 微信</h3><a href="tel:{C.MOBILE}">{C.MOBILE_DISPLAY_ZH}</a><p>添加微信发送工件照片，快速评估</p></div></div>
          <div class="contact-card"><div class="ico-badge">{icon("mail", "ico")}</div><div><h3>电子邮箱</h3><a href="mailto:{C.EMAIL}">{C.EMAIL}</a><p>技术资料、报价与项目沟通</p></div></div>
          <div class="contact-card"><div class="ico-badge">{icon("whatsapp", "ico")}</div><div><h3>WhatsApp</h3><a href="{C.WHATSAPP_URL}" target="_blank" rel="noopener">{C.WHATSAPP}</a><p>海外客户与外贸沟通</p></div></div>
          <div class="contact-card"><div class="ico-badge">{icon("doc", "ico")}</div><div><h3>在线询价</h3><a href="{{{{inquiry/}}}}">填写询价表单 →</a><p>1 个工作日内回复配置与报价</p></div></div>
        </div>
        <div class="section-head" style="margin-top:40px"><div class="kicker">COMPANY</div><h2 style="font-size:23px">{C.COMPANY_ZH}</h2></div>
        <div class="prose">
          <p>公司地址：{C.ADDRESS_ZH}<br>服务热线：{C.TEL}　手机/微信：{C.MOBILE_DISPLAY_ZH}<br>邮箱：{C.EMAIL}　WhatsApp：{C.WHATSAPP}</p>
          <p>如需到厂参观、视频验厂或安排工程师上门勘查，请提前电话或微信预约，我们会根据您的项目安排相应人员。</p>
        </div>
      </div>
      <div class="qr-panel">
        <img src="{{{{assets/img/wechat-qr.png}}}}" alt="能华机电客服微信二维码" width="196" height="202" loading="lazy">
        <h3>微信扫码 · 工艺顾问</h3>
        <p>添加时请备注“微弧氧化电源 + 公司名称”，方便我们更快对接。</p>
        <div style="margin-top:14px;display:grid;gap:10px">
          <a class="btn btn-primary" href="{{{{inquiry/}}}}">在线询价</a>
          <a class="btn btn-ghost" href="tel:{C.MOBILE}">电话咨询 {C.MOBILE_DISPLAY_ZH}</a>
        </div>
      </div>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">LET'S TALK</div><h2>沟通前准备这些，效率更高</h2></div>
    {T.checklist(['工件材质与牌号（铝合金 / 镁合金 / 钛合金等）；', '单件尺寸或图纸，成膜面积（dm²）；', '目标膜厚、外观与性能要求；', '单挂件数、节拍或日产能；', '现场电源、冷却与场地条件；', '是否需要双极性、成套设备与上门安装。'], cols=3)}
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'contact/', 'key': 'contact', 'nav': 'contact', 'pid': 'P47',
        'title': '联系我们_济南能华机电设备有限公司_0531-68684888',
        'desc': f'{C.COMPANY_ZH}联系方式：地址{C.ADDRESS_ZH}；电话 {C.TEL}；手机/微信 {C.MOBILE_DISPLAY_ZH}；邮箱 {C.EMAIL}；WhatsApp {C.WHATSAPP}。支持在线询价与免费打样。',
        'keywords': '济南能华机电联系方式,微弧氧化电源厂家电话,能华机电 电话,微弧氧化电源咨询',
        'banner': {'kicker': 'CONTACT US', 'title': '联系我们', 'sub': '电话、微信、邮箱或在线询价——工作日 1 个工作日内回复选型与报价。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-50.webp']},
        'crumbs': [('联系我们', None)],
        'content': content,
        'schema': [{'@context': 'https://schema.org', '@type': 'ContactPage', 'name': '联系济南能华机电设备有限公司', 'url': T.url_for('contact/')}],
        'priority': '0.8', 'changefreq': 'monthly', 'pair': 'en/contact/',
    }


def inquiry_page():
    product_opts = ['尚未确定 / 需要工程师推荐', '实验室研发型（20–30kW）', '标准生产型（50–100kW）', '大功率产线型（120–300kW）', '双极性脉冲定制型', '成套设备 / 交钥匙', '非标定制 / 老线改造', '配件 / 维修 / 其他']
    app_opts = ['铝合金', '镁合金', '钛合金', '其他材质 / 尚未确定']
    opts = ''.join(f'<option value="{x}">{x}</option>' for x in product_opts)
    app_opts_html = ''.join(f'<option value="{x}">{x}</option>' for x in app_opts)
    content = f'''
<section class="section">
  <div class="container">
    <div class="contact-grid">
      <div class="form-card">
        <h2>在线询价</h2>
        <p class="form-sub">请尽量填写工件材质、面积与产能，工程师会在 1 个工作日内给出配置建议与分项报价。带 <span style="color:#d04545">*</span> 为必填项。</p>
        <form id="inquiryForm" class="form-grid" action="mailto:{C.EMAIL}" method="post" enctype="text/plain" data-thanks="../thanks/index.html" novalidate>
          <div class="form-field"><label for="f-name">您的称呼<span class="req">*</span></label><input id="f-name" name="name" type="text" placeholder="如：王先生 / 李工" autocomplete="name" required></div>
          <div class="form-field"><label for="f-company">公司 / 单位</label><input id="f-company" name="company" type="text" placeholder="公司或院校名称" autocomplete="organization"></div>
          <div class="form-field"><label for="f-phone">联系电话<span class="req">*</span></label><input id="f-phone" name="phone" type="tel" placeholder="手机或座机" autocomplete="tel" required></div>
          <div class="form-field"><label for="f-email">电子邮箱</label><input id="f-email" name="email" type="email" placeholder="用于接收报价与资料" autocomplete="email"></div>
          <div class="form-field"><label for="f-im">微信 / WhatsApp</label><input id="f-im" name="im" type="text" placeholder="方便快速沟通（选填）"></div>
          <div class="form-field"><label for="f-product">感兴趣的产品</label><select id="f-product" name="product">{opts}</select></div>
          <div class="form-field"><label for="f-application">应用材质</label><select id="f-application" name="application">{app_opts_html}</select></div>
          <div class="form-field"><label for="f-capacity">工件面积 / 产能（选填）</label><input id="f-capacity" name="capacity" type="text" placeholder="如：单件 2 dm²，1 挂 4 件，日产 20 槽"></div>
          <div class="form-field full"><label for="f-message">需求说明<span class="req">*</span></label><textarea id="f-message" name="message" placeholder="请描述工件材质与牌号、尺寸、目标膜厚/性能、现有设备与现场条件等。" required></textarea></div>
          <label class="form-consent"><input type="checkbox" name="consent" required><span>我已阅读并同意<a href="{{{{privacy/}}}}" style="color:var(--blue)">《隐私政策》</a>，同意贵司将上述信息用于本次询价沟通，不用于其他用途。</span></label>
          <div class="form-message" id="formMessage" role="alert"></div>
          <div class="form-actions">
            <button class="btn btn-primary" type="submit">提交询价</button>
            <span class="form-hint">提交后将调用您的邮件客户端发送至 {C.EMAIL}；也可直接致电 {C.TEL} 或加微信 {C.MOBILE_DISPLAY_ZH}。</span>
          </div>
        </form>
      </div>
      <aside class="qr-panel">
        <img src="{{{{assets/img/wechat-qr.png}}}}" alt="能华机电客服微信二维码" width="196" height="202" loading="lazy">
        <h3>更快的方式：直接加微信</h3>
        <p>扫码添加客服微信，发工件照片与尺寸，工程师在线评估。</p>
        <div style="margin-top:14px;display:grid;gap:10px">
          <a class="btn btn-primary" href="tel:{C.MOBILE}">拨打 {C.MOBILE_DISPLAY_ZH}</a>
          <a class="btn btn-ghost" href="tel:{C.TEL}">服务热线 {C.TEL}</a>
        </div>
        <p style="margin-top:14px;font-size:12px">工作时间：{C.HOURS_ZH}<br>邮箱：{C.EMAIL}</p>
      </aside>
    </div>
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'inquiry/', 'key': 'inquiry', 'nav': 'contact', 'pid': 'P48',
        'title': '在线询价_微弧氧化电源选型与报价_济南能华机电',
        'desc': '在线提交微弧氧化电源询价：填写工件材质、面积、目标膜厚与产能，工程师 1 个工作日内回复配置建议与分项报价。也可电话 0531-68684888 或微信 18766446695。',
        'keywords': '微弧氧化电源询价,微弧氧化电源报价,微弧氧化电源选型咨询',
        'banner': {'kicker': 'REQUEST A QUOTE', 'title': '在线询价', 'sub': '填写工件与工艺需求，1 个工作日内获得配置建议与分项报价。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-50.webp']},
        'crumbs': [('联系我们', 'contact/'), ('在线询价', None)],
        'content': content, 'schema': [],
        'priority': '0.85', 'changefreq': 'monthly', 'pair': 'en/inquiry/',
    }


def thanks_page():
    content = f'''
<section class="section">
  <div class="container" style="max-width:860px">
    <div class="notfound" style="background:none;padding:20px 0 10px">
      <div style="font-size:64px;line-height:1;color:var(--blue)">{icon("check", "ico")}</div>
      <h2 style="font-size:30px;margin:16px 0 10px">感谢您的询价！</h2>
      <p>我们已收到您的询价请求（如通过邮件客户端发送，请确认邮件已发出）。工程师会在 <strong>1 个工作日内</strong>与您联系，提供选型建议与分项报价。</p>
      <div class="nf-actions" style="margin-top:22px">
        <a class="btn btn-primary" href="{{{{blog/}}}}">阅读技术文章</a>
        <a class="btn btn-ghost" href="{{{{products/}}}}">查看产品中心</a>
        <a class="btn btn-ghost" href="{{{{service/sample/}}}}">申请免费打样</a>
      </div>
    </div>
    <div class="side-card blue" style="margin-top:16px">
      <h3>需要更快响应？</h3>
      <p>电话：<a href="tel:{C.TEL}">{C.TEL}</a>　手机/微信：<a href="tel:{C.MOBILE}">{C.MOBILE_DISPLAY_ZH}</a><br>邮箱：<a href="mailto:{C.EMAIL}">{C.EMAIL}</a>　工作时间：{C.HOURS_ZH}</p>
    </div>
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'thanks/', 'key': 'thanks', 'nav': 'contact', 'pid': 'P49',
        'title': '感谢您的询价_济南能华机电',
        'desc': '感谢您提交微弧氧化电源询价，工程师将在 1 个工作日内与您联系。',
        'keywords': '', 'noindex': True,
        'banner': {'kicker': 'THANK YOU', 'title': '提交成功', 'sub': '感谢您的信任，我们会尽快与您联系。', 'class': 'compact', 'bg': 'assets/img/bg/bg-banner.jpg'},
        'crumbs': [('联系我们', 'contact/'), ('在线询价', 'inquiry/'), ('提交成功', None)],
        'content': content, 'schema': [],
        'priority': '0.2', 'changefreq': 'yearly', 'pair': 'en/thanks/',
    }


# ===========================================================================
# 隐私政策
# ===========================================================================
def privacy_page():
    body = '''
<p>生效日期：2026 年 12 月 26 日</p>
<p>济南能华机电设备有限公司（以下简称“我们”）重视您的个人信息与隐私保护。本政策说明您在使用本网站（包括在线询价、电话、微信、邮件等方式与我们联系）时，我们如何收集、使用、保存与保护您的信息。</p>
<h2>一、我们收集哪些信息</h2>
<ul><li><strong>您主动提供的信息：</strong>姓名/称呼、公司或单位、联系电话、邮箱、微信/WhatsApp、工件与工艺需求等（主要来自在线询价表单、电话、微信或邮件沟通）；</li><li><strong>访问与设备信息：</strong>为了保障网站安全与稳定，服务器可能自动记录访问日志（IP 地址、浏览器类型、访问时间与页面等）；本站目前不主动使用第三方广告跟踪 Cookie。</li></ul>
<h2>二、我们如何使用信息</h2>
<ul><li>回复您的询价、提供选型建议、报价、打样与售后支持；</li><li>在您同意的情况下，发送与您项目相关的技术资料或产品信息；</li><li>改进网站内容与用户体验，保障网站与交易安全；</li><li>履行法律法规要求的义务。</li></ul>
<h2>三、信息共享与披露</h2>
<p>我们不会出售您的个人信息。除非为完成您的请求所必需（例如物流、第三方检测机构，且限于必要信息），或法律法规、司法机关要求，我们不会向无关第三方提供您的信息。涉及第三方服务时，我们会要求其遵守保密义务。</p>
<h2>四、信息保存与安全</h2>
<p>我们会在实现处理目的所需的最短期限内保存您的信息，并采取合理的技术与管理措施防止信息泄露、毁损或丢失。互联网传输并非绝对安全，请您避免在公开渠道发送敏感商业机密；如需签署保密协议（NDA），请提前告知。</p>
<h2>五、您的权利</h2>
<p>您有权查询、更正或删除您的个人信息，或撤回此前作出的同意。请通过以下方式联系我们，我们会在合理期限内处理。请注意，删除信息可能影响我们继续为您提供报价、打样或售后支持。</p>
<h2>六、Cookie 与第三方链接</h2>
<p>本网站以静态页面为主，仅在必要范围内使用本地存储；页面中可能包含指向第三方网站（如 WhatsApp、地图服务）的链接，其信息处理适用该第三方的隐私政策，我们不承担责任。</p>
<h2>七、政策更新</h2>
<p>我们可能根据业务或法规变化更新本政策，并在本页面公布最新版本与生效日期。重大变更时，我们会以显著方式提示。</p>
<h2>八、联系我们</h2>
<p>济南能华机电设备有限公司<br>地址：''' + C.ADDRESS_ZH + '<br>电话：' + C.TEL + '　手机/微信：' + C.MOBILE_DISPLAY_ZH + '<br>邮箱：' + C.EMAIL + '</p>'
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose narrow">{body}</div>
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'privacy/', 'key': 'privacy', 'nav': None, 'pid': 'P50',
        'title': '隐私政策_济南能华机电设备有限公司',
        'desc': '济南能华机电设备有限公司隐私政策：说明网站在线询价与沟通中收集的信息、使用目的、共享、保存安全与您的权利。',
        'keywords': '隐私政策,济南能华机电,个人信息保护',
        'banner': {'kicker': 'PRIVACY POLICY', 'title': '隐私政策', 'sub': '我们如何使用与保护您在询价与沟通中提供的个人信息。',
                   'bg': 'assets/img/bg/bg-banner.jpg'},
        'crumbs': [('隐私政策', None)],
        'content': content, 'schema': [],
        'priority': '0.3', 'changefreq': 'yearly', 'pair': 'en/privacy/',
    }


# ===========================================================================
# 网站地图 / 404
# ===========================================================================
SITEMAP_GROUPS = [
    ('首页与产品', lambda r: r == '' or r.startswith('products/'), ['', 'products/', 'products/lab/', 'products/production/', 'products/high-power/', 'products/bipolar/', 'products/turnkey/', 'products/custom/', 'products/compare/', 'products/nhwydm750-20/', 'products/nhwydm750-30/', 'products/nhwydm750-50/', 'products/nhwydm750-100/']),
    ('应用领域', lambda r: r.startswith('applications/') or r.startswith('industries/'), ['applications/', 'applications/aluminum/', 'applications/magnesium/', 'applications/titanium/', 'industries/aerospace/', 'industries/automotive/', 'industries/3c-electronics/', 'industries/medical/', 'industries/general-industrial/']),
    ('技术与选型', lambda r: r.startswith('technology/') or r.startswith('selection/') or r == 'faq/', ['technology/', 'technology/principle/', 'technology/parameters/', 'technology/bipolar-vs-unipolar/', 'technology/mao-vs-anodizing/', 'technology/process-reference/', 'selection/guide/', 'selection/calculator/', 'selection/pricing/', 'faq/']),
    ('服务与支持', lambda r: r.startswith('service/') or r == 'downloads/', ['service/', 'service/sample/', 'service/acceptance/', 'service/installation/', 'service/support/', 'downloads/', 'video/']),
    ('资讯与案例', lambda r: r.startswith('cases/') or r.startswith('blog/'), None),
    ('关于与联系', lambda r: r.startswith('about/') or r in ('contact/', 'inquiry/', 'privacy/', 'sitemap/'), ['about/', 'about/factory/', 'about/certificates/', 'contact/', 'inquiry/', 'privacy/', 'sitemap/']),
]


def sitemap_page(all_zh_pages, blog_posts):
    by_rel = {p['rel']: p for p in all_zh_pages}

    def item_html(r):
        p = by_rel.get(r)
        if not p:
            return ''
        if r == '':
            label = '首页'
        elif r == 'blog/' or r.startswith('cases/'):
            label = p['banner']['title']
            if r.startswith('cases/') and r != 'cases/':
                label = p['crumbs'][-1][0]
        elif p.get('crumbs'):
            label = p['crumbs'][-1][0]
        else:
            label = p['banner']['title']
        pid = p.get('pid')
        badge = f'<span class="sm-pid">{pid}</span>' if pid else ''
        return f'<li><a href="{{{{{r}}}}}"><span>{label.replace("_", " ")}</span>{badge}</a></li>'

    groups_html = ''
    for name, pred, order in SITEMAP_GROUPS:
        rels = []
        extra_note = ''
        if order is not None:
            rels = [r for r in order if r in by_rel]
        else:
            cases = [p['rel'] for p in all_zh_pages if p['rel'].startswith('cases/')]
            cases.sort(key=lambda r: (0 if r == 'cases/' else 1, r.count('/')))
            rels = cases + [r for r in ['blog/'] if r in by_rel] + [p['rel'] for p in blog_posts[:120]]
            extra_note = (f'<p class="table-note">共收录 {len(blog_posts)} 篇技术文章，本页展示最新 120 篇；全部文章请进入 '
                          f'<a href="{{{{blog/}}}}">新闻资讯与技术文章</a> 分页浏览，完整 URL 见 <a href="{{{{sitemap.xml}}}}">sitemap.xml</a>。</p>')
        lis = ''.join(item_html(r) for r in rels)
        groups_html += f'<div class="sitemap-card"><h2>{name}</h2>{extra_note}<ul>{lis}</ul></div>'
    en_links = [('English Home', 'en/'), ('Products', 'en/products/'), ('Applications', 'en/applications/'), ('Technology', 'en/technology/'), ('Selection Guide', 'en/selection/guide/'), ('FAQ', 'en/faq/'), ('Cases', 'en/cases/'), ('News', 'en/blog/'), ('About', 'en/about/'), ('Contact', 'en/contact/')]
    en_lis = ''.join(f'<li><a href="{{{{{r}}}}}"><span>{t}</span></a></li>' for t, r in en_links)
    groups_html += f'<div class="sitemap-card"><h2>English Site /en</h2><ul>{en_lis}</ul></div>'
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">本页按栏目列出中文站主要页面，并汇总英文站入口。机器可读版本请访问 <a href="{{{{sitemap.xml}}}}" style="color:var(--blue)">sitemap.xml</a>，AI 搜索摘要请访问 <a href="{{{{llms.txt}}}}" style="color:var(--blue)">llms.txt</a>。</p>
    <div class="sitemap-grid">{groups_html}</div>
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'sitemap/', 'key': 'sitemap', 'nav': None, 'pid': 'P51',
        'title': '网站地图_微弧氧化电源产品与内容索引_济南能华机电',
        'desc': '济南能华机电微弧氧化电源官网地图：产品中心、应用领域、技术与选型、服务与支持、案例与文章、关于与联系及英文站入口。',
        'keywords': '网站地图,微弧氧化电源网站导航,济南能华机电',
        'banner': {'kicker': 'SITE MAP', 'title': '网站地图', 'sub': '全站栏目与主要页面索引，支持快速定位与搜索引擎抓取。',
                   'bg': 'assets/img/bg/bg-banner.jpg'},
        'crumbs': [('网站地图', None)],
        'content': content, 'schema': [],
        'priority': '0.3', 'changefreq': 'weekly', 'pair': 'en/sitemap/',
    }


def not_found_page():
    content = f'''
<section class="notfound">
  <div class="container">
    <div class="nf-code">404</div>
    <h1>页面未找到 · Page Not Found</h1>
    <p>您访问的页面可能已被移动或删除。您可以返回首页、浏览产品中心，或直接联系我们。<br>The page you are looking for may have been moved or deleted.</p>
    <div class="nf-actions">
      <a class="btn btn-primary" href="{{{{}}}}">返回首页 / Home</a>
      <a class="btn btn-ghost" href="{{{{products/}}}}">产品中心</a>
      <a class="btn btn-ghost" href="{{{{contact/}}}}">联系我们</a>
      <a class="btn btn-ghost" href="{{{{en/}}}}">English Site</a>
    </div>
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': '404.html', 'key': '404', 'nav': None, 'pid': 'P52',
        'title': '404 页面未找到_济南能华机电', 'desc': '页面未找到。', 'keywords': '', 'noindex': True,
        'banner': None, 'crumbs': [], 'content': content, 'schema': [],
        'priority': '0.1', 'changefreq': 'yearly', 'pair': None,
    }


def all_pages():
    pages = [about_page(), factory_page(), certificates_page(), contact_page(), inquiry_page(), thanks_page(), privacy_page(), not_found_page()]
    return pages


def company_pages_for_sitemap(all_zh_pages, posts):
    return sitemap_page(all_zh_pages, posts)