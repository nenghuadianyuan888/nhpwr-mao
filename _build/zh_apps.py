# -*- coding: utf-8 -*-
"""应用领域：总览、铝合金/镁合金/钛合金，以及 5 大行业。"""
import site_core as C
import templates as T
from icons import icon


# ---------------------------------------------------------------------------
# 总览
# ---------------------------------------------------------------------------
def apps_overview():
    mats = T.cards_grid([
        T.icon_card('layers', '铝合金微弧氧化', '工业型材、散热器、压铸件与机加工件；耐磨、耐蚀、电绝缘的陶瓷层，替代或补充硬质阳极氧化。', 'applications/aluminum/', '查看铝合金方案'),
        T.icon_card('shield', '镁合金微弧氧化', '轻量化镁件耐蚀保护：低电流起弧、分段升压、双极性抑制烧蚀，适配 3C、汽车与航空镁合金件。', 'applications/magnesium/', '查看镁合金方案'),
        T.icon_card('award', '钛合金微弧氧化', '医疗植入体表面改性、手术器械、航空航天与装饰着色；稳定高压脉冲与多段工艺曲线。', 'applications/titanium/', '查看钛合金方案'),
    ], 3)
    inds = T.cards_grid([T.icon_card(s['icon'], s['zh'], s['desc_zh'], s['href_zh'], '查看行业方案') for s in C.APPLICATIONS_LIST if s['key'] in ('aerospace', 'automotive', '3c-electronics', 'medical', 'general-industrial')], 3)
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">微弧氧化（MAO）可以在铝、镁、钛等轻金属表面原位生长陶瓷层，显著提升耐磨、耐蚀、绝缘与装饰性能。不同材质的电导率、起弧特性与膜层生长速度差异很大，电源配置也必须随之调整——能华机电为三大材质与五大行业提供对应的电源与工艺配套方案。</p>
    <div class="section-head" style="margin-top:36px"><div class="kicker">BY MATERIAL</div><h2>按材质匹配电源</h2></div>
    {mats}
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">BY INDUSTRY</div><h2>按行业匹配方案</h2>
      <p class="section-sub">从航空航天到 3C 电子，不同行业对膜层性能、节拍与可追溯性的要求各不相同。</p></div>
    {inds}
  </div>
</section>
{T.cta('不确定您的工件属于哪类方案？', '发送工件照片、材质与尺寸，工程师会从材质、面积、膜层目标三个维度给出电源与工艺建议。', [('在线咨询', 'inquiry/', 'primary'), ('免费打样', 'service/sample/', 'ghost')])}'''
    itemlist = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': '微弧氧化应用领域',
                'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': s['zh'], 'url': T.url_for(s['href_zh'])} for i, s in enumerate(C.APPLICATIONS_LIST)]}
    return {
        'lang': 'zh', 'rel': 'applications/', 'key': 'applications', 'nav': 'applications', 'pid': 'P14',
        'title': '微弧氧化应用领域_铝合金/镁合金/钛合金与五大行业_济南能华机电',
        'desc': '微弧氧化电源应用领域：铝合金、镁合金、钛合金表面处理方案，覆盖航空航天、汽车新能源、3C电子、医疗器械与通用工业，提供电源配置与工艺参考。',
        'keywords': '微弧氧化应用,铝合金微弧氧化,镁合金微弧氧化,钛合金微弧氧化,微弧氧化电源应用',
        'banner': {'kicker': 'APPLICATIONS', 'title': '微弧氧化电源应用领域', 'sub': '从铝、镁、钛三大材料到航空航天、汽车、3C、医疗与通用工业的电源与工艺配套方案。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/production.webp', 'assets/img/products/bipolar.webp']},
        'crumbs': [('应用领域', None)],
        'content': content, 'schema': [itemlist],
        'priority': '0.9', 'changefreq': 'monthly', 'pair': 'en/applications/',
    }


# ---------------------------------------------------------------------------
# 材质页面数据
# ---------------------------------------------------------------------------
MATERIALS = {
    'aluminum': {
        'pid': 'P15', 'name': '铝合金', 'kicker': 'ALUMINUM ALLOY · MAO',
        'h1': '铝合金微弧氧化电源与工艺方案',
        'title': '铝合金微弧氧化电源_工艺参数与配置方案_济南能华机电',
        'desc': '铝合金微弧氧化电源与工艺：适用于型材、散热器、压铸件与机加工件，耐磨耐蚀陶瓷层；参考电流密度 8–20 A/dm²、电压 450–700V，推荐 20–100kW 标准机型或双极性定制。',
        'keywords': '铝合金微弧氧化,铝合金微弧氧化电源,铝合金微弧氧化工艺参数,铝型材微弧氧化',
        'sub': '型材、散热器、压铸件与机加工件：耐磨、耐蚀、绝缘与硬质陶瓷层的电源配置方案。',
        'lead': '铝合金是微弧氧化应用最成熟的材料。不管是 6061/6063 型材、ADC12 压铸件还是 7075 航空铝，微弧氧化都能在表面原位生长一层陶瓷层，显著提升耐磨、耐蚀与电绝缘性能；但不同牌号的成膜颜色、生长速度和工艺窗口差异明显，必须结合打样来确定电源配置。',
        'why': '<h3>为什么铝合金适合微弧氧化</h3><ul><li>陶瓷层与铝基体原位结合，附着力强、不易剥落；</li><li>硬度可达 HV 500–1500（视合金与工艺），耐刮擦、耐磨损；</li><li>耐蚀与电绝缘性能优异，适合户外、化工与电气绝缘场景；</li><li>可基色（灰白、棕、黑）用于功能性表面，也可封孔后喷涂罩光。</li></ul>',
        'parts': ['工业铝型材', '散热器 / 散热板', '铝压铸件', '汽车轮毂 / 制动件', '气缸与机械配件', '3C 铝合金外壳', '纺织机械铝配件', '户外灯具壳体'],
        'process': [
            ('前处理', '碱性除油 → 酸洗出光 → 纯水漂洗', '压铸件需加强除油与去氧化皮；避免过腐蚀'),
            ('电流密度', '8–20 A/dm²', '起弧建议 8–12 A/dm²，稳定后逐步上调'),
            ('电压平台', '450–700 V', '随膜厚增长逐步升压，750V 机型留有充分余量'),
            ('脉冲频率', '50–2000 Hz', '高频更细密，低频单脉冲能量更高'),
            ('占空比', '10%–60%', '占空比越高平均功率与温升越大'),
            ('正负脉冲比', '1:1–10:1（双极）', '复杂件、硬质膜可增加负脉冲占比'),
            ('槽液温度', '10–35 ℃', '配冷却与温控；温度过高易烧蚀、膜层疏松'),
            ('处理时间', '10–60 min', '按目标膜厚确定，厚膜建议分段升压'),
        ],
        'configs': [
            ('实验室 / 打样', 'NHWYDM750-20 / -30 或 NHWYDM-L 实验室型', '20–30kW，试片与小批量验证，支持多段曲线与数据记录。', 'products/lab/'),
            ('标准生产线', 'NHWYDM750-50 / -100 标准生产型', '50–100kW，批量稳定生产，恒压/恒流/恒功率与保护完备。', 'products/production/'),
            ('复杂件 / 高端膜层', 'NHWYDM-B 双极性脉冲型', '正负脉冲独立可调，抑制尖角烧蚀、促进膜层致密化。', 'products/bipolar/'),
        ],
        'faq': [
            ('6063 型材和 ADC12 压铸铝的参数一样吗？', '不一样。压铸铝含硅、铜较高，表面致密性与导电率不同，起弧电流与膜层颜色会有差异；建议分别打样确定参数，不要直接套用型材配方。'),
            ('微弧氧化后尺寸会变大多少？', '膜层以向外生长为主，也有一部分向基体内部渗透；不同工艺与膜厚对应的尺寸变化不同，精密配合面建议预留余量或做遮蔽，并通过打样实测。'),
            ('铝件微弧氧化后还需要封孔吗？', '视使用环境而定。一般防护场景微弧氧化膜本身已有较好耐蚀性；户外、盐雾或喷涂打底场景，建议增加封孔或涂装复合处理以进一步提升耐蚀。'),
            ('我想要黑色膜层，需要改电源吗？', '颜色主要与槽液体系、合金成分和工艺参数有关，普通标准机型即可完成；但黑色工艺对温度与时间更敏感，建议先寄样试色。'),
        ],
        'img': 'assets/img/products/production.webp', 'pair': 'en/applications/aluminum/',
    },
    'magnesium': {
        'pid': 'P16', 'name': '镁合金', 'kicker': 'MAGNESIUM ALLOY · MAO',
        'h1': '镁合金微弧氧化电源与工艺方案',
        'title': '镁合金微弧氧化电源_分段升压与双极性抑烧蚀_济南能华机电',
        'desc': '镁合金微弧氧化电源与工艺：针对镁合金活性高、易烧蚀的特点，采用低电流起弧、分段升压、双极性负脉冲与槽液温控；适用 3C 外壳、汽车镁件、无人机与航空轻量化件。',
        'keywords': '镁合金微弧氧化,镁合金微弧氧化电源,镁合金微弧氧化工艺,镁合金烧蚀',
        'sub': '轻量化镁件耐蚀保护：低电流起弧、分段升压、双极性负脉冲抑制烧蚀。',
        'lead': '镁合金密度只有铝的约 2/3，是汽车、3C 与航空轻量化的首选材料之一；但镁化学活性高、耐蚀性差，微弧氧化成了镁件表面防护的重要路线。镁件膜层生长快、对温升敏感，电源必须做到“起弧柔、升压稳、限流准”。',
        'why': '<h3>镁合金微弧氧化的关键点</h3><ul><li>化学活性高：前处理与起弧阶段控制不好，极易局部烧蚀；</li><li>膜层生长快：时间与电流密度要保守，避免膜层过厚开裂；</li><li>温升敏感：槽液温度超过 30℃ 后烧蚀风险明显上升，需要冷却与温控联锁；</li><li>耐蚀提升显著：微弧氧化陶瓷层可大幅改善镁件的盐雾与耐蚀表现。</li></ul>',
        'parts': ['笔电 / 平板外壳', '相机与无人机机架', '汽车方向盘骨架', '仪表盘支架', '军工 / 航空轻量化件', '镁合金压铸件', '户外器材壳体', '便携设备结构件'],
        'process': [
            ('前处理', '脱脂 → 酸洗活化（去氧化皮）→ 纯水漂洗', '镁件前处理要温和，避免过腐蚀与氢脆风险'),
            ('起弧限流', '5–8 A/dm²', '软启动 1s，起弧阶段观察 1–2 分钟再升流'),
            ('电压平台', '350–600 V', '分段升压（每段 30–60s），不让电压一步到位'),
            ('脉冲频率', '100–1000 Hz', '低频低占空比起弧，稳定后逐步调整'),
            ('占空比', '10%–40%', '控制平均功率，避免局部温升过高'),
            ('正负脉冲比', '1:1–3:1（双极）', '负脉冲“削峰”，抑制尖角烧蚀并促进致密化'),
            ('槽液温度', '15–30 ℃', '建议配冷却与温度联锁，超过上限自动降载'),
            ('处理时间', '10–40 min', '按牌号与膜厚目标确定，宁短勿长'),
        ],
        'configs': [
            ('小件 / 研发验证', 'NHWYDM750-20 / -30 + 双极性', '20–30kW，小面积镁件打样与参数开发，低电流段稳定。', 'products/bipolar/'),
            ('批量生产线', 'NHWYDM750-50 / -100 标准生产型', '50–100kW，批量镁件生产；需配套槽液温控与循环搅拌。', 'products/production/'),
            ('大件 / 连续产线', 'NHWYDM-H 大功率产线型 + 成套', '120–300kW 或成套交付，与温控、搅拌、排风统一联锁。', 'products/high-power/'),
        ],
        'faq': [
            ('镁合金为什么容易烧蚀？', '镁活性高、膜层生长快，局部放电集中时热量来不及散出就形成烧蚀。电源侧应低电流起步、分段升压、限制占空比，并配合槽液温控与良好搅拌。'),
            ('镁合金一定要用双极性电源吗？', '不一定“必须”，但双极性对抑制烧蚀、提升致密性帮助明显；如果工件结构复杂或对耐蚀要求高，建议优先配置双极性并用实际工件对比验证。'),
            ('镁件前处理要注意什么？', '重点是脱脂彻底、去除氧化皮又不让基体过腐蚀；酸洗活化时间与浓度要保守，处理后尽快入槽，避免在空气中长时间待料。'),
        ],
        'img': 'assets/img/products/bipolar.webp', 'pair': 'en/applications/magnesium/',
    },
    'titanium': {
        'pid': 'P17', 'name': '钛合金', 'kicker': 'TITANIUM ALLOY · MAO',
        'h1': '钛合金微弧氧化电源与工艺方案',
        'title': '钛合金微弧氧化电源_医疗植入体与航空航天表面改性_济南能华机电',
        'desc': '钛合金微弧氧化电源与工艺：适用于医疗植入体、手术器械、航空航天与装饰着色件；稳定高压脉冲、多段曲线与数据记录，支持 20–100kW 及双极性配置。',
        'keywords': '钛合金微弧氧化,钛合金微弧氧化电源,钛合金表面改性,钛合金着色',
        'sub': '医疗植入体、手术器械、航空航天与装饰件：表面改性、耐磨与着色的稳定电源。',
        'lead': '钛合金比强度高、生物相容性好，但耐磨损与表面生物活性有限。微弧氧化可以在钛表面原位生成含 TiO₂ 的陶瓷层，用于医疗植入体的表面改性（如增加多孔结构与生物活性）、手术器械耐磨处理，以及航空航天与装饰件的功能化表面。',
        'why': '<h3>钛合金微弧氧化的典型价值</h3><ul><li>医疗植入体：在植入体表面构建多孔陶瓷层，改善骨整合与生物活性（需按医疗器械法规验证）；</li><li>手术器械：提升表面耐磨与耐蚀，同时保持尺寸精度；</li><li>航空航天：轻质高强钛件的表面防护与功能化；</li><li>装饰与消费品：通过电压与膜厚控制实现稳定着色与质感。</li></ul>',
        'parts': ['骨科 / 牙科植入体', '手术器械与工具', '航空结构件与紧固件', '钛合金板材 / 箔材', '眼镜与手表配件', '高端消费品装饰件', '化工耐蚀钛件', '科研试片'],
        'process': [
            ('前处理', '除油 → 酸洗活化 → 纯水漂洗', '医疗件需按洁净要求控制漂洗与转运'),
            ('电流密度', '8–20 A/dm²', '膜层均匀性优先，起弧电流适中'),
            ('电压平台', '450–700 V', '膜厚与颜色随电压变化，需闭环控制'),
            ('脉冲频率', '100–2000 Hz', '按膜层结构与效率调整'),
            ('占空比', '10%–50%', '控制温升与放电强度'),
            ('正负脉冲比', '1:1–5:1（双极）', '多孔层或致密层可通过正负比调节'),
            ('槽液温度', '10–35 ℃', '含钙磷体系需按配方单独控制'),
            ('处理时间', '10–30 min', '医疗件建议结合性能验证确定'),
        ],
        'configs': [
            ('实验室 / 医疗研发', 'NHWYDM750-20 / -30（可选双极）', '20–30kW，参数可调、曲线可存、数据可记录，适合工艺验证。', 'products/lab/'),
            ('批量生产', 'NHWYDM750-50 / -100 标准生产型', '50–100kW，批次一致性与保护完善，适合器械与结构件。', 'products/production/'),
            ('高端 / 复杂件', 'NHWYDM-B 双极性脉冲型', '正负脉冲独立可调，适合多孔结构调控与复杂形状均匀成膜。', 'products/bipolar/'),
        ],
        'faq': [
            ('钛合金微弧氧化一定能做医疗植入体吗？', '工艺上可实现表面改性，但医疗器械植入体需按国家药监法规完成生物学评价与注册验证；我们能提供稳定的电源、工艺曲线记录与打样支持，不替代客户的医疗器械合规责任。'),
            ('钛合金的颜色可以控制吗？', '可以。颜色与膜厚、电压、槽液体系有关；建议固定电源参数并用同一批槽液打样，建立“电压—颜色”对应曲线，量产时按曲线区间控制。'),
            ('和钛合金阳极氧化着色有什么区别？', '普通阳极氧化着色电压较低、膜较薄，主要用于装饰；微弧氧化可获得更厚、更硬、更耐磨的陶瓷层，并可用于表面改性。选择哪种工艺取决于目标性能。'),
        ],
        'img': 'assets/img/products/custom.webp', 'pair': 'en/applications/titanium/',
    },
}


def material_page(key):
    d = MATERIALS[key]
    parts = ''.join(f'<span class="chip">{x}</span>' for x in d['parts'])
    cfg_cards = T.cards_grid([T.icon_card(icon_key, title, text, route, '查看方案') for (title, _, text, route), icon_key in zip(d['configs'], ['flask', 'factory', 'pulse'])], 3)
    faq_html = T.faq_list(d['faq'], open_first=True)
    content = f'''
<section class="section">
  <div class="container">
    <div class="two-col">
      <div class="prose">
        <p class="page-lead">{d["lead"]}</p>
        {d["why"]}
        <h3>典型工件</h3>
        {parts}
      </div>
      <aside class="side-card blue">
        <h3>快速匹配电源</h3>
        <p>推荐功率段：<strong style="color:#fff">20–300kW</strong>；常用正向电压 0–750V、反向 0–250V。</p>
        <p style="margin-top:10px">不确定选哪一款？先做一次免费打样，用膜层结果反推配置。</p>
        <div style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
          <a class="btn btn-white btn-sm" href="{{{{inquiry/}}}}">获取配置建议</a>
          <a class="btn btn-ghost-light btn-sm" href="{{{{service/sample/}}}}">免费打样</a>
        </div>
      </aside>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">PROCESS WINDOW</div><h2>{d["name"]}微弧氧化工艺参考窗口</h2>
      <p class="section-sub">下表为常用参考范围，用于初步评估与参数起点；不同牌号、槽液体系与工件结构差异较大，正式生产前须打样验证。</p></div>
    {T.data_table(['参数', '参考范围', '说明'], d["process"], first_col_header=True)}
    <p class="table-note">以上为典型工艺参考，不构成对特定工件的性能承诺；实际参数以打样报告与技术协议为准。</p>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head"><div class="kicker">RECOMMENDED POWER</div><h2>{d["name"]}微弧氧化电源配置建议</h2></div>
    {cfg_cards}
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">FAQ</div><h2>{d["name"]}常见问题</h2></div>
    {faq_html}
  </div>
</section>
{T.cta(f'有{d["name"]}工件需要评估？', '把材质牌号、尺寸、目标膜厚与产能发给我们，1 个工作日内给出电源配置与打样建议。', [('在线询价', 'inquiry/', 'primary'), ('查看产品中心', 'products/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'applications/' + key + '/', 'key': 'app-' + key, 'nav': 'applications', 'pid': d['pid'],
        'title': d['title'], 'desc': d['desc'], 'keywords': d['keywords'],
        'banner': {'kicker': d['kicker'], 'title': d['h1'], 'sub': d['sub'], 'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': [d['img']]},
        'crumbs': [('应用领域', 'applications/'), (d['name'] + '微弧氧化', None)],
        'content': content, 'schema': [T.faq_schema(d['faq'])],
        'priority': '0.85', 'changefreq': 'monthly', 'pair': d['pair'],
    }


# ---------------------------------------------------------------------------
# 行业页面
# ---------------------------------------------------------------------------
INDUSTRIES = {
    'aerospace': {
        'pid': 'P18', 'name': '航空航天', 'icon': 'plane',
        'h1': '航空航天铝镁钛合金微弧氧化电源方案',
        'title': '航空航天微弧氧化电源_铝镁钛轻量化件表面防护_济南能华机电',
        'desc': '面向航空航天铝、镁、钛合金轻量化结构件：高一致性微弧氧化电源、多段工艺曲线、数据记录与出厂检验报告，支持 50–300kW 大功率与双极性配置。',
        'keywords': '航空航天微弧氧化,航空铝镁钛表面处理,微弧氧化电源 航空航天',
        'sub': '铝、镁、钛轻量化结构件的高可靠表面防护：一致性、可追溯与按项目验收。',
        'lead': '航空航天领域对减重与可靠性同时提出极高要求，铝、镁、钛合金结构件的耐磨、耐蚀与阻燃表面处理成为关键工序。微弧氧化陶瓷层与基体结合牢固、性能稳定，适合对一致性和可追溯性要求高的项目。',
        'needs': ['批次一致性与工艺参数可追溯（曲线存储、数据记录）；', '镁合金阻燃与耐蚀要求高，需低电流起弧与双极性抑制烧蚀；', '设备需支持长时间稳定运行与完整保护；', '项目交付需出厂检验报告、电气图与随机文件；', '可按项目要求参与出厂验收（FAT）与现场验收（SAT）。'],
        'configs': [('标准产线', 'NHWYDM750-50 / -100 标准生产型', 'products/production/'), ('大件 / 大批量', 'NHWYDM-H 120–300kW 大功率型', 'products/high-power/'), ('复杂结构 / 镁钛件', 'NHWYDM-B 双极性脉冲型', 'products/bipolar/')],
        'note': '航空航天项目对材料、工艺与质量体系有专门要求，本文仅介绍电源与工艺配套能力，具体合规与认证要求以项目双方约定为准。',
        'img': 'assets/img/products/high-power.webp', 'pair': 'en/industries/aerospace/',
    },
    'automotive': {
        'pid': 'P19', 'name': '汽车新能源', 'icon': 'car',
        'h1': '汽车与新能源轻量化部件微弧氧化电源方案',
        'title': '汽车新能源微弧氧化电源_轮毂散热件轻量化部件_济南能华机电',
        'desc': '汽车与新能源轻量化部件微弧氧化电源：铝合金散热器、轮毂、副车架与镁合金方向盘骨架等，50–300kW 产线配置，多段工艺曲线保证节拍与一致性。',
        'keywords': '汽车微弧氧化,新能源汽车微弧氧化,铝合金轮毂微弧氧化,镁合金汽车件',
        'sub': '轮毂、散热器、轻量化结构件：按节拍与产能配置的产线电源方案。',
        'lead': '新能源汽车对续航与轻量化的追求，推动了铝合金与镁合金部件的广泛应用；同时，电池托盘、电驱散热件、轮毂与转向系统对耐磨、耐蚀与绝缘提出更高要求。微弧氧化产线的关键在于节拍稳定、批次一致与设备连续运行能力。',
        'needs': ['按单挂面积与节拍选功率，避免“大马拉小车”或长期满载；', '多段工艺曲线存储，换型时一键调用，保证批次一致；', '风冷/水冷配置需结合槽液热负荷与车间环境；', '预留 RS485/PLC 接口，便于接入产线中控与数据采集；', '保护与联锁完善，减少非计划停线。'],
        'configs': [('批量产线', 'NHWYDM750-50 / -100 标准生产型', 'products/production/'), ('大件 / 高节拍', 'NHWYDM-H 120–300kW 大功率型', 'products/high-power/'), ('整线交钥匙', '微弧氧化成套设备（槽体+冷却+控制）', 'products/turnkey/')],
        'note': '汽车行业通常有 IATF 16949 等质量体系要求，电源设备的验收与追溯文件可按项目质量协议配合提供。',
        'img': 'assets/img/products/turnkey.webp', 'pair': 'en/industries/automotive/',
    },
    '3c-electronics': {
        'pid': 'P20', 'name': '3C 电子', 'icon': 'chip',
        'h1': '3C 电子铝镁合金外壳微弧氧化电源方案',
        'title': '3C电子微弧氧化电源_镁铝合金外壳表面处理_济南能华机电',
        'desc': '3C 电子铝镁合金外壳微弧氧化电源：手机中框、笔电外壳、可穿戴设备，外观均匀、颜色稳定、良率可控；30–100kW 标准与双极性配置，支持多段工艺曲线。',
        'keywords': '3C微弧氧化,镁合金外壳微弧氧化,笔记本电脑外壳微弧氧化,微弧氧化电源 3C',
        'sub': '手机、笔电与穿戴设备镁铝外壳：外观均匀、颜色稳定、良率可控。',
        'lead': '3C 产品对外观质感、细腻度与颜色一致性极为敏感，而镁铝外壳往往又薄又复杂。微弧氧化能在提升耐蚀耐磨的同时保留金属质感，但薄壁件、边角位置的烧蚀与色差控制，考验的是电源的细调能力与工艺曲线的稳定性。',
        'needs': ['低电流起弧与精细限流，避免薄壁件变形与烧蚀；', '双极性脉冲改善边角放电均匀性，减少色差；', '频率与占空比可调，兼顾膜层细腻度与效率；', '槽液温度稳定与循环搅拌，避免局部色差；', '工艺曲线可存储与调用，方便不同颜色/机型切换。'],
        'configs': [('打样 / 工艺开发', 'NHWYDM750-20 / -30 实验室型', 'products/lab/'), ('批量产线', 'NHWYDM750-50 / -100 标准生产型', 'products/production/'), ('薄壁 / 外观件', 'NHWYDM-B 双极性脉冲型', 'products/bipolar/')],
        'note': '3C 外观件对颜色与手感要求高，强烈建议先寄样打样确认色板与工艺窗口，再锁定量产参数。',
        'img': 'assets/img/products/bipolar.webp', 'pair': 'en/industries/3c-electronics/',
    },
    'medical': {
        'pid': 'P21', 'name': '医疗器械', 'icon': 'medical',
        'h1': '医疗器械钛合金表面改性微弧氧化电源方案',
        'title': '医疗器械微弧氧化电源_钛合金植入体与手术器械_济南能华机电',
        'desc': '医疗器械钛合金微弧氧化电源：用于骨科/牙科植入体表面改性、手术器械耐磨耐蚀处理；20–100kW 高稳定脉冲电源，支持工艺曲线与数据记录。',
        'keywords': '医疗器械微弧氧化,钛合金植入体微弧氧化,手术器械微弧氧化,微弧氧化电源 医疗',
        'sub': '钛合金植入体表面改性、手术器械耐磨耐蚀：稳定、可记录、可验证。',
        'lead': '钛及钛合金是骨科、牙科植入体与手术器械的核心材料。微弧氧化可在钛表面构建多孔陶瓷层，用于改善生物活性、耐磨与耐蚀性能。医疗项目对工艺一致性与可追溯性要求严格，电源应提供可存储的工艺曲线、可记录的数据与可靠的出厂检验。',
        'needs': ['输出稳定、重复性好，满足工艺验证与批次一致性；', '多段工艺曲线可存储、可加密锁定关键参数；', 'RS485 接口与数据记录，方便工艺追溯与设备对接；', '实验室到量产可使用同一套参数逻辑，减少放大偏差；', '可按项目要求提供出厂检验报告与随机文件。'],
        'configs': [('研发 / 打样', 'NHWYDM750-20 / -30 实验室型', 'products/lab/'), ('器械批量生产', 'NHWYDM750-50 / -100 标准生产型', 'products/production/'), ('多孔结构 / 复杂件', 'NHWYDM-B 双极性脉冲型', 'products/bipolar/')],
        'note': '医疗器械植入体需按国家药监法规完成生物学评价与注册，能华机电提供电源与工艺打样支持，不替代客户应承担的医疗器械合规与验证责任。',
        'img': 'assets/img/products/lab.webp', 'pair': 'en/industries/medical/',
    },
    'general-industrial': {
        'pid': 'P22', 'name': '通用工业', 'icon': 'gear',
        'h1': '通用工业微弧氧化电源方案',
        'title': '通用工业微弧氧化电源_五金模具纺机配件表面处理_济南能华机电',
        'desc': '通用工业微弧氧化电源：适用于五金、模具、纺织机械配件、铝型材与散热件等，耐磨耐蚀处理，30–300kW 标准与大功率机型，性价比与稳定性兼顾。',
        'keywords': '通用工业微弧氧化,五金微弧氧化,模具微弧氧化,纺织机械配件微弧氧化',
        'sub': '五金、模具、纺机配件、型材与散热件：耐磨耐蚀、稳定耐用、性价比优先。',
        'lead': '对于多数通用工业工件，微弧氧化的目标很明确：提升耐磨与耐蚀、延长使用寿命、降低更换与维护成本。这类场景工艺相对稳定、批量较大，适合用标准生产型电源把单件成本与稳定性做到最优。',
        'needs': ['按最大工件与挂具面积选择标准功率，避免过度配置；', '工艺配方固定、操作简单，降低对熟练工的依赖；', '设备皮实耐用、保护完备，适应车间粉尘与高温；', '支持多段曲线与基本数据查看，方便班组管理；', '售后响应与备件供应及时，减少停线损失。'],
        'configs': [('常规生产', 'NHWYDM750-30 / -50 / -100 标准生产型', 'products/production/'), ('大件 / 连续运行', 'NHWYDM-H 120–300kW 大功率型', 'products/high-power/'), ('已有槽体 / 旧线升级', '标准机替换或非标定制电源', 'products/custom/')],
        'note': '通用工业现场环境差异大（粉尘、油污、潮湿），下单前请告知车间环境与配电条件，便于我们做防护与散热设计。',
        'img': 'assets/img/products/production.webp', 'pair': 'en/industries/general-industrial/',
    },
}


def industry_page(key):
    d = INDUSTRIES[key]
    cfg = T.cards_grid([T.icon_card('bolt', title, '查看详细参数与适用场景，获取配置建议。', route, '查看产品') for title, _, route in d['configs']], 3)
    content = f'''
<section class="section">
  <div class="container">
    <div class="two-col">
      <div class="prose">
        <p class="page-lead">{d["lead"]}</p>
        <h3>电源与工艺要点</h3>
        {T.checklist(d["needs"], cols=1)}
        {T.notice(d["note"])}
      </div>
      <aside class="side-card blue">
        <h3>获取行业方案</h3>
        <p>告知工件材质、尺寸、产能与现场条件，我们给出电源选型、冷却与联锁建议。</p>
        <div style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
          <a class="btn btn-white btn-sm" href="{{{{inquiry/}}}}">在线咨询</a>
          <a class="btn btn-ghost-light btn-sm" href="{{{{service/sample/}}}}">免费打样</a>
        </div>
      </aside>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">RECOMMENDED</div><h2>推荐电源配置</h2></div>
    {cfg}
  </div>
</section>
{T.cta(f'{d["name"]}项目需要电源与工艺配套？', '从一台电源到整线交钥匙，我们按您的节拍与验收要求给出方案与分项报价。', [('获取方案与报价', 'inquiry/', 'primary'), ('查看全部应用', 'applications/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'industries/' + key + '/', 'key': 'ind-' + key, 'nav': 'applications', 'pid': d['pid'],
        'title': d['title'], 'desc': d['desc'], 'keywords': d['keywords'],
        'banner': {'kicker': 'INDUSTRY · ' + key.upper().replace('-', ' '), 'title': d['h1'], 'sub': d['sub'], 'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': [d['img']]},
        'crumbs': [('应用领域', 'applications/'), (d['name'], None)],
        'content': content, 'schema': [],
        'priority': '0.8', 'changefreq': 'monthly', 'pair': d['pair'],
    }


def all_pages():
    pages = [apps_overview()]
    for k in ('aluminum', 'magnesium', 'titanium'):
        pages.append(material_page(k))
    for k in ('aerospace', 'automotive', '3c-electronics', 'medical', 'general-industrial'):
        pages.append(industry_page(k))
    return pages