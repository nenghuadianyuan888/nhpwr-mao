# -*- coding: utf-8 -*-
"""产品中心：总览、5 大系列 + 非标定制、参数对比、4 款型号详情。"""
import site_core as C
import templates as T
from icons import icon


def model_card(m, prefix='products/'):
    route = prefix + m['key'] + '/'
    return (f'<article class="product-card"><a class="pc-img" href="{{{{{route}}}}}" aria-label="{m["model"]}">'
            f'<img src="{{{{{m["img"]}}}}}" alt="{m["model"]} 微弧氧化电源 {m["power"]}" loading="lazy" width="480" height="420"></a>'
            f'<div class="pc-body"><div class="pc-sub">{m["power"]} · {m["ipos"]} · {m["vpos"]}</div>'
            f'<h3><a href="{{{{{route}}}}}">{m["model"]}</a></h3><p>{m["summary_zh"]}</p>'
            f'<div class="pc-foot"><a class="text-link" href="{{{{{route}}}}}">查看详情 {icon("arrow", "ico ico-sm")}</a></div></div></article>')


def _model_href(m, lang='zh'):
    return (m['key'] + '/') if lang == 'zh' else ('en/products/' + m['key'] + '/')


def model_spec_rows(m, lang='zh'):
    if lang == 'zh':
        rows = [
            ('型号', m['model']),
            ('额定功率', m['power']),
            ('正向输出电压', '0–750 V 连续可调'),
            ('反向输出电压', '0–250 V'),
            ('正向输出电流', m['ipos'].replace('0–', '0–') + ' 连续可调'),
            ('冷却方式', m['cool_zh']),
        ] + C.COMMON_SPEC_ROWS_ZH[2:]
    else:
        rows = [
            ('Model', m['model']), ('Rated power', m['power']),
            ('Positive output voltage', '0–750 V, continuously adjustable'),
            ('Negative output voltage', '0–250 V'),
            ('Positive output current', m['ipos'] + ' continuous'),
            ('Cooling', m['cool_en']),
        ] + C.COMMON_SPEC_ROWS_EN[2:]
    return rows


# ===========================================================================
# 产品中心总览
# ===========================================================================
def overview_page():
    content = f'''
<section class="section">
  <div class="container">
    {T.series_tabs(active='')}
    <p class="page-lead">微弧氧化电源的选型，本质上是把工件面积、材质与膜层目标翻译成电压、电流与脉冲参数。能华机电以 NHWYDM 系列为基础，提供从 <strong>20kW 实验室机型</strong>到 <strong>300kW 大功率产线</strong>的完整功率段，并可按工艺需求配置双极性脉冲、非标电压与成套设备。</p>
    {T.series_grid()}
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">STANDARD MODELS</div><h2>NHWYDM750 标准机型</h2>
      <p class="section-sub">四款标准机型覆盖 20–100kW，正向 0–750V / 反向 0–250V 宽范围输出，恒压、恒流、恒功率可选。</p></div>
    {T.cards_grid([model_card(m) for m in C.MODELS], 4, 'product-grid')}
    <div style="text-align:center;margin-top:30px"><a class="btn btn-primary" href="{{{{products/compare/}}}}">查看完整参数对比</a>
      <a class="btn btn-ghost" href="{{{{selection/calculator/}}}}">用计算器估算机型</a></div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head"><div class="kicker">HOW TO CHOOSE</div><h2>不知道从哪款开始？</h2>
      <p class="section-sub">先按使用场景快速定位，再让工程师结合工件面积与节拍复核。</p></div>
    {T.cards_grid([
      T.icon_card('flask', '实验室 / 高校', '试片、小批量、参数对比实验；20kW 或 30kW 宽范围机型，支持工艺曲线与数据记录。', 'products/lab/', '查看实验室研发型'),
      T.icon_card('bolt', '标准生产线', '常规铝、镁、钛合金批量生产；50kW / 100kW 标准机型，重复性与保护更完整。', 'products/production/', '查看标准生产型'),
      T.icon_card('factory', '大件 / 连续产线', '大面积工件或长挂运行；120–300kW 大功率机型，风冷+水冷与多段工艺曲线。', 'products/high-power/', '查看大功率产线型'),
      T.icon_card('pulse', '复杂件 / 高端膜层', '镁合金、钛合金、深孔尖角件；双极性脉冲正负独立可调，抑制烧蚀、促进致密化。', 'products/bipolar/', '查看双极性定制'),
      T.icon_card('layers', '整线交钥匙', '从电源到槽体、冷却、搅拌与控制系统一体化集成，交付即可投产。', 'products/turnkey/', '查看成套设备'),
      T.icon_card('gear', '特殊工况 / 老线改造', '特殊电压、电流、波形、通讯接口或既有槽体对接，按技术协议非标定制。', 'products/custom/', '查看非标定制'),
    ], 3)}
    {T.cta('需要一份针对您工件的配置建议？', '把材质、单件尺寸、挂具数量与节拍发给我们，工程师会在 1 个工作日内给出选型与分项报价。', [('在线询价', 'inquiry/', 'primary'), ('免费打样', 'service/sample/', 'ghost')])}
  </div>
</section>'''
    itemlist = {
        '@context': 'https://schema.org', '@type': 'ItemList', 'name': '微弧氧化电源产品系列',
        'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': s['zh'], 'url': T.url_for(s['href_zh'])} for i, s in enumerate(C.SERIES_LIST)]
        + [{'@type': 'ListItem', 'position': i + 7, 'name': m['model'], 'url': T.url_for('products/' + m['key'] + '/')} for i, m in enumerate(C.MODELS)],
    }
    return {
        'lang': 'zh', 'rel': 'products/', 'key': 'products', 'nav': 'products', 'pid': 'P02',
        'title': '微弧氧化电源产品中心_NHWYDM系列_实验室/生产/大功率/双极性_能华机电',
        'desc': '能华机电微弧氧化电源产品中心：NHWYDM 系列 20–300kW，涵盖实验室研发型、标准生产型、大功率产线型、双极性脉冲定制型与成套设备，支持非标定制与免费打样。',
        'keywords': '微弧氧化电源,微弧氧化电源厂家,NHWYDM,双极性脉冲微弧氧化电源,微弧氧化成套设备',
        'banner': {'kicker': 'PRODUCTS', 'title': '微弧氧化电源产品中心', 'sub': '从实验室研发到量产线：NHWYDM 系列微弧氧化电源、双极性脉冲定制与成套设备。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/high-power.webp', 'assets/img/products/turnkey.webp']},
        'crumbs': [('产品中心', None)],
        'content': content, 'schema': [itemlist],
        'priority': '0.95', 'changefreq': 'weekly', 'pair': 'en/products/',
    }


# ===========================================================================
# 系列页面数据
# ===========================================================================
SERIES_PAGES = {
    'lab': {
        'pid': 'P03', 'h1': '实验室研发型微弧氧化电源',
        'kicker': 'NHWYDM-L SERIES · 实验室 / 研发',
        'title': '实验室研发型微弧氧化电源_20kW宽范围可调_济南能华机电',
        'desc': '实验室微弧氧化电源：20kW/30kW 标准机型，正向 0–750V、反向 0–250V，频率 30Hz–3kHz、正负脉冲可选，支持多段工艺曲线与数据记录，适合高校、院所与企业研发中心。',
        'keywords': '实验室微弧氧化电源,研发型微弧氧化电源,小功率微弧氧化电源,微弧氧化实验电源',
        'sub': '宽范围、调节细、体积紧凑——以 20kW / 30kW 标准机型为基础，面向高校、院所与企业研发中心的工艺验证与小批量试制。',
        'lead': '研发阶段的每一次实验参数，都应当可复现。NHWYDM-L 系列把电压、电流、频率、占空比与正负脉冲开放到触摸屏上，支持多段工艺曲线与数据记录，让实验室里的“好结果”能顺利放大到产线。',
        'body': (
            '<h3>适合的使用场景</h3><ul>'
            '<li>高校、研究所的铝合金 / 镁合金 / 钛合金微弧氧化课题研究；</li>'
            '<li>企业研发中心的新槽液、新颜色、新膜层工艺开发与小批试制；</li>'
            '<li>第三方检测与小试平台的多品种、参数可变实验；</li>'
            '<li>量产前的工艺定型：在实验室确认关键参数窗口，再放大到产线机型。</li></ul>'
            '<h3>研发场景的配置要点</h3><ul>'
            '<li><strong>电压余量要足：</strong>正向 0–750V 覆盖铝、镁、钛常见工艺，避免“电压到顶”导致实验做不下去；</li>'
            '<li><strong>低电流段稳定：</strong>小试片在低电流下仍要稳定起弧、可细调；</li>'
            '<li><strong>参数可记录：</strong>工艺曲线存储与运行数据导出，方便论文、报告与复盘；</li>'
            '<li><strong>双极性可扩展：</strong>可选正负脉冲独立可调的 NHWYDM-B 配置，用于单/双极对比实验。</li></ul>'
        ),
        'highlights': [
            {'icon': 'bolt', 'title': '宽范围输出', 'text': '正向 0–750V、反向 0–250V，电流 0–20A / 0–30A，覆盖铝镁钛常见工艺窗口。'},
            {'icon': 'pulse', 'title': '脉冲参数可调', 'text': '频率 30Hz–3kHz、占空比可调；可选双极性，正负脉冲比 1:1–15:1。'},
            {'icon': 'chart', 'title': '工艺曲线与记录', 'text': '多段曲线存储与调用，触摸屏操作；RS485 便于接上位机与数据导出。'},
            {'icon': 'flask', 'title': '紧凑低噪', 'text': '强制风冷、机柜占地小，适合实验室环境；保护功能完备，降低误操作风险。'},
        ],
        'specs': [
            ('功率等级', '20kW / 30kW（标准机型）'), ('正向输出电压', '0–750 V 连续可调'), ('反向输出电压', '0–250 V'),
            ('正向输出电流', '0–20 A / 0–30 A'), ('脉冲频率', '30 Hz–3 kHz'), ('占空比', '正向 0–70%，反向 30%（正负互补，可定制）'),
            ('正负脉冲比', '1:1–15:1（双极性配置）'), ('输出模式', '恒压 / 恒流 / 恒功率'), ('控制方式', 'DSP 数字控制 + PLC + 触摸屏'),
            ('通讯接口', 'RS485'), ('输入电源', '三相 AC 380V ±15%，50/60Hz（可定制单相 220V）'), ('冷却方式', '强制风冷'),
            ('稳压 / 稳流精度', '≤ 1%'), ('软启动', '1 s'),
        ],
        'models': ['nhwydm750-20', 'nhwydm750-30'],
        'applications': [('铝合金', 'applications/aluminum/'), ('镁合金', 'applications/magnesium/'), ('钛合金', 'applications/titanium/'), ('选型指南', 'selection/guide/')],
        'faq': [
            ('实验室买 20kW 还是 30kW？', '常见试片 0.5–2 dm²，20kW（0–20A）可覆盖约 1.5 dm² 以内；如果一挂多片或未来可能做更大工件，建议直接选 30kW，余量更从容。'),
            ('可以对比单极性与双极性工艺吗？', '可以。标准 20kW/30kW 机型为单极性脉冲；如需正负脉冲独立可调，可选 NHWYDM-B 双极性配置，或选择带双极性功能的定制机型。'),
            ('实验室供电只有 220V 怎么办？', '标准输入为三相 380V；实验室可定制单相 220V 输入的小功率机型，具体可输入容量需按电气图确认。'),
            ('是否支持导出实验数据？', '支持 RS485 通讯，选配数据记录与 U 盘导出功能后可保存运行曲线，便于论文与工艺复盘。'),
        ],
        'pair': 'en/products/lab/',
    },
    'production': {
        'pid': 'P04', 'h1': '标准生产型微弧氧化电源',
        'kicker': 'NHWYDM SERIES · 标准生产',
        'title': '标准生产型微弧氧化电源_NHWYDM 20/30/50/100kW_济南能华机电',
        'desc': '能华机电 NHWYDM 标准生产型微弧氧化电源：20kW、30kW、50kW、100kW 四款机型，正向 0–750V / 反向 0–250V，DSP+PLC+触摸屏，恒压/恒流/恒功率，适合铝合金、镁合金、钛合金批量表面处理。',
        'keywords': '生产型微弧氧化电源,标准微弧氧化电源,NHWYDM,微弧氧化电源50kW,微弧氧化电源100kW',
        'sub': '20kW / 30kW / 50kW / 100kW 四款标准机型，触摸屏 + PLC，恒压 / 恒流 / 恒功率，是铝、镁、钛合金批量表面处理的主力电源。',
        'lead': '量产现场最看重三件事：稳定、好操作、坏得快能修。NHWYDM 标准生产型把这三件事做扎实：宽范围输出覆盖多牌号工件，多段工艺曲线保证批次一致，保护与告警让操作工能第一时间发现异常。',
        'body': (
            '<h3>为批量生产而设计</h3><ul>'
            '<li><strong>四款标准功率：</strong>20kW / 30kW / 50kW / 100kW，按成膜面积与节拍直接选型；</li>'
            '<li><strong>三种输出模式：</strong>恒压、恒流、恒功率，起弧限流、生长恒压、满载恒功自动衔接；</li>'
            '<li><strong>可复制的工艺：</strong>多段工艺曲线存储，换班、换操作工也能保持参数一致；</li>'
            '<li><strong>保护完备：</strong>过流、过压、过热、短路等保护，支持与槽液温控、缺水信号联锁扩展。</li></ul>'
            '<h3>典型配置</h3><p>标准机型包含主机、触摸屏控制系统、RS485 通讯接口与强制风冷；50kW 以上可选水冷或风冷+水冷。具体配置可按现场配电、槽体尺寸与冷却条件调整。</p>'
        ),
        'highlights': [
            {'icon': 'bolt', 'title': '20–100kW 全覆盖', 'text': '四款标准机型对应不同成膜面积，从 20A 到 100A 最大正向电流，选型有据可依。'},
            {'icon': 'gear', 'title': 'DSP + PLC 控制', 'text': '数字控制环路响应快，恒压/恒流/恒功率切换平顺；触摸屏直接设定与查看运行曲线。'},
            {'icon': 'refresh', 'title': '批次重复性好', 'text': '多段工艺曲线存储调用，关键参数锁定，减少人为差异与换班波动。'},
            {'icon': 'shield', 'title': '保护与联锁', 'text': '过流、过压、过热、短路等保护，支持槽液温控、缺水信号等外部联锁扩展。'},
        ],
        'specs': [
            ('型号', 'NHWYDM750-20 / -30 / -50 / -100'), ('额定功率', '20kW / 30kW / 50kW / 100kW'),
            ('正向输出电压', '0–750 V 连续可调'), ('反向输出电压', '0–250 V'),
            ('正向输出电流', '0–20A / 0–30A / 0–50A / 0–100A'), ('输出模式', '恒压 / 恒流 / 恒功率'),
            ('脉冲频率', '30 Hz–3 kHz'), ('占空比', '正向 0–70%，反向 30%（正负互补，可定制）'),
            ('控制方式', 'DSP 数字控制 + PLC + 触摸屏'), ('通讯接口', 'RS485'), ('输入电源', '三相 AC 380V ±15%，50/60Hz'),
            ('冷却方式', '强制风冷（50kW 可选水冷；100kW 可选风冷+水冷）'), ('稳压 / 稳流精度', '≤ 1%'),
            ('保护功能', '过流、过压、过热、短路、缺水（水冷机型）等'),
        ],
        'models': ['nhwydm750-20', 'nhwydm750-30', 'nhwydm750-50', 'nhwydm750-100'],
        'applications': [('铝合金', 'applications/aluminum/'), ('镁合金', 'applications/magnesium/'), ('钛合金', 'applications/titanium/'), ('参数对比表', 'products/compare/')],
        'faq': [
            ('标准生产型和实验室型有什么区别？', '标准生产型以 20–100kW 四款机型为主，强调连续运行、保护与批次一致性；实验室型以 20kW/30kW 为主，可选更多数据记录与双极性对比配置，两者共享宽范围输出平台。'),
            ('可以两台并联扩大产能吗？', '可以评估双机并联方案，但需统一控制与均流策略，建议先与我们确认槽体、母排与联锁方案，避免简单并联导致电流分配不均。'),
            ('标准机型能改成双极性吗？', '可以。NHWYDM 系列可配置双极性脉冲模块（NHWYDM-B），建议在签订技术协议时明确正负电压范围、正负脉冲比与冷却方式。'),
            ('交货前会做哪些测试？', '出厂前进行绝缘耐压、空载、负载、恒流/恒压精度、保护动作与连续老化等测试，并可邀请您参与出厂验收（FAT）。'),
        ],
        'pair': 'en/products/production/',
    },
    'high-power': {
        'pid': 'P05', 'h1': '大功率产线型微弧氧化电源',
        'kicker': 'NHWYDM-H SERIES · 120–300kW',
        'title': '大功率微弧氧化电源_120kW/240kW/300kW产线型_济南能华机电',
        'desc': '大功率产线型微弧氧化电源：120–300kW，正向 0–750V / 反向 0–250V，风冷+水冷可选，多段工艺曲线、槽液温控联锁，适合大件与连续批量生产线，支持成套配套。',
        'keywords': '大功率微弧氧化电源,120kW微弧氧化电源,240kW微弧氧化电源,300kW微弧氧化电源,产线微弧氧化电源',
        'sub': '面向大件、长挂与连续产线：120–300kW 功率扩展，风冷+水冷可选，多段工艺曲线与槽液温控联锁。',
        'lead': '当单挂面积增大、节拍加快或需要长时间连续运行时，电源的功率余量、散热能力与保护联锁就成了决定产线稳定性的关键。NHWYDM-H 系列为大功率场景设计，可单机供货，也可与槽体、冷却系统成套交付。',
        'body': (
            '<h3>大功率场景的三个挑战</h3><ul>'
            '<li><strong>电流大、电缆压降明显：</strong>需要按现场距离核算输出铜排/电缆截面与连接方式，避免槽压不足；</li>'
            '<li><strong>连续运行温升：</strong>功率模块与变压器需要充足的散热余量，建议采用风冷+水冷组合；</li>'
            '<li><strong>与槽体、温控联动：</strong>大功率意味着槽液升温更快，电源需要与槽液温控、循环泵、缺水信号做联锁。</li></ul>'
            '<h3>典型配置</h3><p>标准功率档 120kW / 240kW / 300kW，其他功率与电压可按协议定制；支持多段工艺曲线、RS485 通讯与远程启停接口。若现场已有槽体，我们可上门勘查后给出改造与配套方案。</p>'
        ),
        'highlights': [
            {'icon': 'factory', 'title': '120–300kW 功率覆盖', 'text': '面向大件、长挂与大批量产线；可按节拍与挂具方案评估更高功率或并联方案。'},
            {'icon': 'thermo', 'title': '风冷 + 水冷', 'text': '大功率机型标配风冷+水冷复合散热，进风与冷却水条件在技术协议中明确。'},
            {'icon': 'chart', 'title': '多段工艺曲线', 'text': '起弧—生长—致密—熄弧分段控制，支持不同牌号工件调用不同配方。'},
            {'icon': 'shield', 'title': '联锁与保护', 'text': '与槽液温控、循环泵、缺水、急停等信号联锁，降低连续运行风险。'},
        ],
        'specs': [
            ('功率档位', '120kW / 240kW / 300kW（其他功率可定制）'), ('正向输出电压', '0–750 V 连续可调'), ('反向输出电压', '0–250 V'),
            ('正向输出电流', '按功率与电压平台匹配（以技术协议为准）'), ('输出模式', '恒压 / 恒流 / 恒功率'),
            ('脉冲频率', '30 Hz–3 kHz'), ('占空比', '正向 0–70%，反向 30%（可定制）'), ('正负脉冲比', '1:1–15:1（双极性可选）'),
            ('输入电源', '三相 AC 380V ±15%，50/60Hz（大功率现场按电气图评估进线）'), ('冷却方式', '风冷 + 水冷'),
            ('控制方式', 'DSP 数字控制 + PLC + 触摸屏'), ('通讯接口', 'RS485（可选扩展）'), ('保护功能', '过流、过压、过热、短路、缺水与外部联锁'),
        ],
        'models': [],
        'applications': [('铝合金型材 / 散热器', 'applications/aluminum/'), ('汽车新能源', 'industries/automotive/'), ('航空航天', 'industries/aerospace/'), ('成套设备', 'products/turnkey/')],
        'faq': [
            ('120kW 以上如何选型？', '先按单挂成膜面积与节拍计算峰值电流与功率，再预留 20%–30% 余量；我们建议提供工件图纸、挂具草图与现场配电条件，由工程师出具计算书。'),
            ('大功率机型的冷却水有什么要求？', '需根据当地进水温度、流量与水质确定；技术协议中会明确冷却水温度、压力、流量与接口尺寸，现场需预留排水与防冻措施。'),
            ('可以只买电源，槽体我们自己配吗？', '可以。我们提供电源与接口协议，并协助核对槽体、阴极、电缆与联锁要求；也可以选择成套设备交钥匙方案。'),
        ],
        'pair': 'en/products/high-power/',
    },
    'bipolar': {
        'pid': 'P06', 'h1': '双极性脉冲微弧氧化电源',
        'kicker': 'NHWYDM-B SERIES · BIPOLAR PULSE',
        'title': '双极性脉冲微弧氧化电源_正负脉冲独立可调_济南能华机电',
        'desc': '双极性脉冲微弧氧化电源：正向 0–750V、反向 0–250V 可选，正负脉冲比 1:1–15:1 独立可调，适合复杂结构件、镁合金、钛合金与膜层致密化要求高的场景，20–300kW 均可配置。',
        'keywords': '双极性脉冲微弧氧化电源,双极性微弧氧化电源,正负脉冲电源,微弧氧化双极性电源',
        'sub': '正负脉冲独立可调，正负脉冲比 1:1–15:1，适用于复杂结构件、镁合金、钛合金与膜层致密化要求高的应用。',
        'lead': '普通单极性脉冲电源只输出正向脉冲，而复杂工件的尖角、深孔和边缘容易集中放电，造成烧蚀与膜层不均。NHWYDM-B 双极性脉冲电源增加独立可调的反向脉冲，让电场与温升更均匀，同时为膜层致密化提供新的工艺维度。',
        'body': (
            '<h3>双极性脉冲能带来什么</h3><ul>'
            '<li><strong>更均匀的电场分布：</strong>反向脉冲缓解尖角与边缘的集中放电，复杂件良率更高；</li>'
            '<li><strong>膜层更致密：</strong>负脉冲参与能促进内层致密化，改善耐蚀与绝缘性能；</li>'
            '<li><strong>抑制温升与烧蚀：</strong>对镁合金、薄壁件尤其重要，工艺窗口更宽；</li>'
            '<li><strong>更灵活的研发手段：</strong>正负脉冲比、正负电压与脉冲宽度均可独立设置，便于做工艺对比。</li></ul>'
            '<h3>什么情况建议选双极性</h3><p>复杂结构件、深孔盲孔件、尖角多、材质为镁合金或钛合金、对外观与膜层一致性要求高，或现有产线返工率偏高时，建议优先评估双极性方案。常规简单铝件、稳定单一工艺则可以先用单极性标准机型控制预算。</p>'
        ),
        'highlights': [
            {'icon': 'pulse', 'title': '正负独立可调', 'text': '正向 0–750V、反向 0–250V；正负脉冲比 1:1–15:1，频率、占空比可分别设定。'},
            {'icon': 'target', 'title': '抑制烧蚀', 'text': '负脉冲缓解尖角与边缘的集中放电，对镁合金、薄壁件与复杂结构更友好。'},
            {'icon': 'shield', 'title': '促进致密化', 'text': '合理设置负脉冲能量可改善膜层致密性与耐蚀表现，扩展工艺窗口。'},
            {'icon': 'layers', 'title': '全功率段可选', 'text': '20–300kW 均可配置双极性模块，实验室与量产线使用同一套参数逻辑。'},
        ],
        'specs': [
            ('功率范围', '20–300kW（按标准机型或非标配置）'), ('正向输出电压', '0–750 V 连续可调'), ('反向输出电压', '0–250 V（可定制更高）'),
            ('正向输出电流', '20A / 30A / 50A / 100A 或按协议'), ('正负脉冲比', '1:1–15:1 独立可调'),
            ('脉冲频率', '30 Hz–3 kHz'), ('占空比', '正 / 负占空比独立可调（典型 正向 0–70%、反向 0–30%）'),
            ('输出模式', '恒压 / 恒流 / 恒功率'), ('控制方式', 'DSP 数字控制 + PLC + 触摸屏'), ('通讯接口', 'RS485'),
            ('冷却方式', '强制风冷 / 风冷+水冷（按功率）'), ('保护功能', '过流、过压、过热、短路、缺水等'),
        ],
        'models': ['nhwydm750-30', 'nhwydm750-50', 'nhwydm750-100'],
        'applications': [('镁合金', 'applications/magnesium/'), ('钛合金', 'applications/titanium/'), ('航空航天', 'industries/aerospace/'), ('双极 vs 单极', 'technology/bipolar-vs-unipolar/')],
        'faq': [
            ('双极性一定比单极性快吗？', '不一定。双极性主要价值在于更宽的工艺窗口、更好的致密性与更低的烧蚀风险；成膜速率与负脉冲能量、槽液和工件结构有关，建议用实际工件做对比打样。'),
            ('负脉冲参数怎么设置？', '通常从较低的负压（如 50–150V）与 1:1–3:1 的正负比开始试验，观察火花、膜厚与烧蚀情况后再调整；我们的打样报告会给出推荐起始曲线。'),
            ('现有单极性电源能升级成双极性吗？', '需要评估机柜结构、功率单元与控制系统是否具备改造条件。一般建议整机更换为 NHWYDM-B 或新增双极性模块，由工程师现场勘查后确认。'),
        ],
        'pair': 'en/products/bipolar/',
    },
    'turnkey': {
        'pid': 'P07', 'h1': '微弧氧化成套设备',
        'kicker': 'MAO TURNKEY SOLUTION · 交钥匙',
        'title': '微弧氧化成套设备_电源+槽体+冷却+控制一体化_济南能华机电',
        'desc': '微弧氧化成套设备交钥匙方案：微弧氧化电源、槽体、冷却温控、搅拌循环、挂具阴极、排风与控制系统一体化设计与交付，包含安装调试与培训，交付即可投产。',
        'keywords': '微弧氧化成套设备,微弧氧化设备,微弧氧化生产线,微弧氧化交钥匙工程',
        'sub': '电源 + 槽体 + 冷却温控 + 搅拌循环 + 控制系统 + 安装培训，一体化集成与联调，交付即可投产。',
        'lead': '微弧氧化不是“买一台电源接上槽子”那么简单：槽体液位、温度、循环、阴极面积、排风与电气联锁都会影响膜层质量与设备寿命。成套交付的好处，是让各环节由同一个团队负责，出问题时不再互相“甩锅”。',
        'body': (
            '<h3>成套范围包含什么</h3>'
            + T.data_table(['模块', '典型配置', '说明'], [
                ['微弧氧化电源', 'NHWYDM 标准型 / 双极性 / 大功率', '按面积、材质与节拍选型，含控制与保护'],
                ['槽体', 'PP / 不锈钢内衬，按产能定容积', '可选液位、溢流、加药与排液接口'],
                ['冷却与温控', '板式换热 / 冷水机 + 温度传感器', '与电源做高温降载或停机联锁'],
                ['搅拌与循环', '空气搅拌 / 循环泵', '提升槽液均匀性，降低局部温升'],
                ['挂具与阴极', '钛板 / 不锈钢阴极，定制挂具', '按工件形状与挂数设计，降低接触电阻'],
                ['排风与废气', '槽边吸风罩 + 风机 + 处理塔（按环保要求）', '按当地环评与槽液体系设计'],
                ['控制与联锁', 'PLC 控制柜、急停、液位/温度/流量联锁', '与电源、循环泵、冷却机组联动'],
                ['服务', '安装调试、操作培训、验收与售后', '交付文件含电气图、操作手册与出厂检验报告'],
            ], first_col_header=True)
            + '<h3>交付流程</h3>'
            + T.steps([
                ('需求评估', '工件、材质、产能与现场条件调研，输出选型与布局建议。'),
                ('方案与协议', '确认槽体尺寸、冷却、电气与联锁范围，签署技术协议。'),
                ('设计制造', '电气图、结构图评审后投产，电源出厂测试（FAT）。'),
                ('现场安装', '槽体、管道、电缆与控制柜就位，完成联锁与接地检查。'),
                ('调试与培训', '空载、带料试机，操作与日常点检培训。'),
                ('验收与售后', '按协议验收，进入质保与长期售后支持。'),
            ])
        ),
        'highlights': [
            {'icon': 'layers', 'title': '单一责任接口', 'text': '电源、槽体、冷却与控制由同一团队负责，联调与售后无需多方协调。'},
            {'icon': 'refresh', 'title': '工艺与电气联动', 'text': '温控、循环、液位信号与电源联锁，减少人为操作失误与设备损耗。'},
            {'icon': 'target', 'title': '按产能定制布局', 'text': '按场地与节拍设计槽体、挂具与上下料路线，预留扩产空间。'},
            {'icon': 'headset', 'title': '交付即投产', 'text': '安装调试与操作培训一体交付，降低新产线上手门槛。'},
        ],
        'specs': [
            ('电源配置', 'NHWYDM 20–300kW，可选双极性'), ('槽体材质', 'PP / 不锈钢内衬（按工艺体系）'),
            ('温度控制', '常温–60℃ 可调，带温度显示与超温联锁'), ('冷却方式', '板式换热 / 冷水机组（按热负荷）'),
            ('搅拌方式', '空气搅拌 / 循环泵（可选配'), ('排风系统', '槽边吸风 + 风机（按环评要求配置）'),
            ('控制系统', 'PLC + 触摸屏，液位/温度/流量/急停联锁'), ('交付文件', '电气图、操作手册、出厂检验报告、装箱单'),
            ('服务范围', '安装调试、操作培训、质保与备件支持'), ('交付周期', '按配置与现场条件在协议中约定'),
        ],
        'models': [],
        'applications': [('铝合金', 'applications/aluminum/'), ('镁合金', 'applications/magnesium/'), ('钛合金', 'applications/titanium/'), ('交付与验收', 'service/acceptance/')],
        'faq': [
            ('可以只做成套方案、不单独卖电源吗？', '可以。我们既提供单机电源，也提供电源+槽体+冷却+控制的成套交付；如果您已有槽体，也可以只采购电源并让我们负责联调。'),
            ('现场需要准备哪些条件？', '一般需要三相 380V 电源与足够配电容量、通风条件、冷却水或冷水机机位、排水地漏与符合环保要求的排风接口。具体以协议与现场勘查为准。'),
            ('可以做旧线改造吗？', '可以。先对既有槽体、电缆、冷却与控制系统进行评估，再给出分步改造方案，尽量缩短停产窗口。'),
        ],
        'pair': 'en/products/turnkey/',
    },
    'custom': {
        'pid': 'P13', 'h1': '非标定制微弧氧化电源',
        'kicker': 'OEM / ODM · CUSTOM SOLUTION',
        'title': '非标定制微弧氧化电源_特殊电压电流波形与老线改造_济南能华机电',
        'desc': '非标定制微弧氧化电源：特殊输出电压/电流、正负脉冲波形、通讯接口、防护与环境适应性、老产线电源升级改造。按技术协议定制，提供方案评估、设计制造与安装调试。',
        'keywords': '非标微弧氧化电源,定制微弧氧化电源,微弧氧化电源改造,OEM微弧氧化电源',
        'sub': '当标准机型无法覆盖：更高电压 / 更大电流、特殊波形、特殊环境、老线改造与既有槽体对接，按协议定制。',
        'lead': '标准机型覆盖大多数铝、镁、钛合金的常规模板；但总会有特殊工件、特殊槽液体系或既有产线的接口约束。我们的工程团队可按您的工艺协议做非标设计，从电源模块、变压器、控制逻辑到机柜结构都可以定制。',
        'body': (
            '<h3>常见的定制方向</h3>'
            + T.data_table(['定制项', '可选范围（示例）', '适用场景'], [
                ['功率扩展', '300kW 以上、多机并联方案', '超大工件、连续大批量产线'],
                ['输出电压 / 电流', '更高正向/反向电压、特殊电流等级', '特殊膜层、特种合金、工艺研究'],
                ['波形与脉冲', '双极性、正负独立可调、特殊占空比/频率', '复杂结构件、致密化、镁钛合金'],
                ['通讯与接口', 'RS485 / 工业总线 / 远程启停 / 电流电压模拟量', '接入 PLC、MES 或产线中控'],
                ['环境适应性', '高湿、粉尘、盐雾、高温车间；防尘防潮设计', '沿海、铸造车间、户外集装箱'],
                ['机柜与结构', '尺寸、颜色、进出线方向、独立风道', '旧线改造、空间受限的现场'],
                ['老线升级', '替换老旧电源、保留槽体与电缆', '提升稳定性、增加保护与数据记录'],
            ], first_col_header=True)
            + '<h3>定制流程</h3>'
            + T.steps([
                ('需求沟通', '提供工艺目标、工件、现有设备与现场条件，明确必须满足的边界。'),
                ('方案评估', '给出技术路线、功率与散热计算、接口与联锁说明及初版报价。'),
                ('协议评审', '逐项确认参数、验收标准、交付文件与培训范围，签署技术协议。'),
                ('设计制造', '电气原理图、结构图评审；关键器件与出厂测试节点可邀请参与。'),
                ('测试发货', '完成出厂测试（FAT）与包装，提供装箱单与随机文件。'),
                ('安装调试', '远程指导或现场调试，直至按协议验收。'),
            ])
        ),
        'highlights': [
            {'icon': 'gear', 'title': '按工艺协议定制', 'text': '从电压、电流、波形到控制逻辑按需求设计，不拿标准机“硬凑”。'},
            {'icon': 'wrench', 'title': '老线改造友好', 'text': '保留可用槽体与电缆，评估接口与联锁，分步替换，缩短停产窗口。'},
            {'icon': 'globe', 'title': '接口开放', 'text': '支持 RS485、工业总线与模拟量接口，可接入 PLC/MES 与中控系统。'},
            {'icon': 'doc', 'title': '文档齐全', 'text': '提供电气图、操作手册、测试报告与备件清单，方便项目验收与维护。'},
        ],
        'specs': [
            ('可定制功率', '20kW–300kW 标准档以外可按协议设计'), ('输出电压', '正向最高 800V 等特殊平台可评估'),
            ('输出电流', '按功率与工艺需求匹配'), ('控制方式', 'DSP + PLC / 触摸屏，逻辑可按协议定制'),
            ('通讯接口', 'RS485 / 模拟量 / 工业总线（可选）'), ('冷却方式', '风冷 / 水冷 / 风冷+水冷'),
            ('防护设计', '按现场环境做防尘、防潮、防腐处理'), ('随机文件', '电气图、操作手册、出厂检验报告、装箱单'),
        ],
        'models': [],
        'applications': [('航空航天', 'industries/aerospace/'), ('医疗器械', 'industries/medical/'), ('通用工业', 'industries/general-industrial/'), ('产线改造咨询', 'inquiry/')],
        'faq': [
            ('非标定制需要提供什么资料？', '至少提供材质、工件图纸（或尺寸与面积）、工艺目标、现场配电与安装条件，以及期望的接口；有旧设备时请补充铭牌与照片。'),
            ('非标机交期多久？', '取决于功率、复杂程度与器件货期，通常在技术协议中明确；我们会给出关键节点（图纸评审、出厂测试、发货）。'),
            ('能做出口配套吗？', '可按出口目的地标准评估电压、频率、标识与文件语言；具体合规要求请在询价时说明。'),
        ],
        'pair': 'en/products/custom/',
    },
}


def series_page(key):
    d = SERIES_PAGES[key]
    s = next(x for x in C.SERIES_LIST if x['key'] == key)
    cta_title = '需要确认这款机型是否匹配您的工件？'
    models_html = ''
    if d.get('models'):
        mlist = [C.MODELS[[m['key'] for m in C.MODELS].index(k)] for k in d['models'] if k in [m['key'] for m in C.MODELS]]
        models_html = (f'<section class="section alt"><div class="container">'
                       f'<div class="section-head"><div class="kicker">MODELS</div><h2>推荐型号</h2>'
                       f'<p class="section-sub">点击查看单机参数、适用面积与常见问题；同系列可按需配置双极性与通讯接口。</p></div>'
                       f'{T.cards_grid([model_card(m) for m in mlist], 4 if len(mlist) > 2 else 2, "product-grid")}</div></section>')
    elif key in ('high-power', 'turnkey', 'custom'):
        models_html = (f'<section class="section alt"><div class="container"><div class="product-strip">'
                       f'<div class="ps-copy"><h3>按工件与节拍，出具一对一配置计算书</h3>'
                       f'<p>告知材质、单挂面积、挂具数量与节拍，我们会给出功率、冷却、接口与联锁建议，并附上关键器件与验收清单。</p>'
                       f'<a class="btn btn-primary" href="{{{{inquiry/}}}}">获取配置计算书</a></div>'
                       f'<div class="ps-imgs"><img src="{{{{assets/img/products/model-100.webp}}}}" alt="" loading="lazy"><img src="{{{{assets/img/products/turnkey.webp}}}}" alt="" loading="lazy"></div></div></div></section>')
    apps = ''.join(f'<a class="chip" href="{{{{{r}}}}}">{n}</a>' for n, r in d['applications'])
    hl = T.feature_grid(d['highlights'], 2)
    spec = T.spec_table(d['specs'])
    faq = T.faq_list(d['faq'], open_first=True)
    content = f'''
<section class="section">
  <div class="container">
    {T.series_tabs(active=key)}
    <div class="two-col">
      <div class="prose">
        <p class="page-lead">{d["lead"]}</p>
        {d["body"]}
      </div>
      <aside class="side-card blue">
        <h3>快速了解</h3>
        <p>{d["sub"]}</p>
        <p style="margin:12px 0 16px">{apps}</p>
        <a class="btn btn-white btn-sm" href="{{{{inquiry/}}}}">获取选型与报价</a>
      </aside>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">HIGHLIGHTS</div><h2>核心优势</h2></div>
    {hl}
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head"><div class="kicker">SPECIFICATIONS</div><h2>主要参数</h2>
      <p class="section-sub">下表为代表性配置；实际供货参数与范围以双方确认的技术协议为准。</p></div>
    {spec}
    <p class="table-note">参数说明：以上为 NHWYDM 系列公开资料整理的代表性参数，不同功率机型的具体数值存在差异，请以技术协议与随机图纸为准。</p>
    <div style="margin-top:16px"><a class="btn btn-ghost btn-sm" href="{{{{products/compare/}}}}">查看四款标准机型参数对比</a></div>
  </div>
</section>
{models_html}
<section class="section">
  <div class="container">
    <div class="section-head"><div class="kicker">FAQ</div><h2>常见问题</h2></div>
    {faq}
  </div>
</section>
{T.cta(cta_title, '把材质、单件尺寸、挂具数量与工艺目标告诉我们，1 个工作日内给出选型建议与分项报价。', [('在线询价', 'inquiry/', 'primary'), ('申请免费打样', 'service/sample/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': s['href_zh'], 'key': 'product-' + key, 'nav': 'products', 'pid': d['pid'],
        'title': d['title'], 'desc': d['desc'], 'keywords': d['keywords'],
        'banner': {'kicker': d['kicker'], 'title': d['h1'], 'sub': d['sub'], 'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': [s['img']]},
        'crumbs': [('产品中心', 'products/'), (s['zh'], None)],
        'content': content, 'schema': [T.faq_schema(d['faq'])],
        'priority': '0.9', 'changefreq': 'monthly', 'pair': d['pair'],
    }


# ===========================================================================
# 参数对比
# ===========================================================================
def compare_page():
    rows = []
    area = {'nhwydm750-20': '约 1.5 dm² 以内', 'nhwydm750-30': '约 2.5 dm² 以内', 'nhwydm750-50': '约 4.0 dm² 以内', 'nhwydm750-100': '约 8.0 dm² 以内'}
    for m in C.MODELS:
        rows.append([m['model'], m['power'], m['vpos'], m['vneg'], m['ipos'], m['cool_zh'], area[m['key']], m['scene_zh']])
    table = T.data_table(['型号', '额定功率', '正向电压', '反向电压', '正向电流', '冷却方式', '适用面积*', '典型场景'], rows)
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">NHWYDM 系列四款标准机型均支持恒压 / 恒流 / 恒功率输出与 0–750V 正向、0–250V 反向宽范围调节。选型时请同时核对<strong>最大电流</strong>与<strong>工艺电压下的功率</strong>，并预留 20%–30% 余量。</p>
    {table}
    <p class="table-note">* 适用面积为按 10 A/dm²、工艺电压 650V、预留 20% 电流余量估算的参考值；实际选型需按材质、膜厚、挂具与槽液条件复核。</p>
    <div class="section-head" style="margin-top:44px"><div class="kicker">COMMON SPECIFICATIONS</div><h2>共性技术参数</h2></div>
    {T.spec_table(C.COMMON_SPEC_ROWS_ZH)}
    <div class="stat-row">
      <div class="stat-box"><b>0–750 V</b><span>正向电压连续可调</span></div>
      <div class="stat-box"><b>1:1–15:1</b><span>正负脉冲比可调（可选）</span></div>
      <div class="stat-box"><b>30 Hz–3 kHz</b><span>脉冲频率</span></div>
      <div class="stat-box"><b>≤ 1%</b><span>稳压 / 稳流精度</span></div>
    </div>
    <div style="margin-top:26px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-primary" href="{{{{selection/calculator/}}}}">在线估算所需机型</a><a class="btn btn-ghost" href="{{{{inquiry/}}}}">让工程师帮我选</a></div>
  </div>
</section>
{T.cta('四款标准机仍不够用？', '120–300kW 大功率产线型、双极性脉冲定制与成套设备，均可按工艺协议配置。', [('查看大功率产线型', 'products/high-power/', 'primary'), ('查看非标定制', 'products/custom/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'products/compare/', 'key': 'products-compare', 'nav': 'products', 'pid': 'P08',
        'title': '微弧氧化电源参数对比表_NHWYDM750-20/30/50/100_济南能华机电',
        'desc': 'NHWYDM750-20、-30、-50、-100 四款标准微弧氧化电源参数对比：功率 20/30/50/100kW，正向 0–750V、反向 0–250V，适用面积与场景一目了然。',
        'keywords': '微弧氧化电源参数对比,NHWYDM750-20,NHWYDM750-30,NHWYDM750-50,NHWYDM750-100',
        'banner': {'kicker': 'MODEL COMPARISON', 'title': 'NHWYDM 系列参数对比表', 'sub': '20kW / 30kW / 50kW / 100kW 四款标准机型核心参数横向对比。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-20.webp', 'assets/img/products/model-100.webp']},
        'crumbs': [('产品中心', 'products/'), ('参数对比表', None)],
        'content': content, 'schema': [],
        'priority': '0.8', 'changefreq': 'monthly', 'pair': 'en/products/compare/',
    }


# ===========================================================================
# 型号详情
# ===========================================================================
def model_page(m):
    idx = [x['key'] for x in C.MODELS].index(m['key'])
    prev_m = C.MODELS[idx - 1] if idx > 0 else None
    next_m = C.MODELS[idx + 1] if idx < len(C.MODELS) - 1 else None
    others = [x for x in C.MODELS if x['key'] != m['key']]
    power_num = int(m['power'].split()[0])
    area_map = {'nhwydm750-20': '约 1.5 dm²', 'nhwydm750-30': '约 2.5 dm²', 'nhwydm750-50': '约 4.0 dm²', 'nhwydm750-100': '约 8.0 dm²'}
    desc_html = (
        f'<p><strong>{m["model"]}</strong> 是 NHWYDM 系列中的 {m["power"]} 标准机型，正向输出电压 0–750V、反向 0–250V、最大正向电流 {m["ipos"].split("–")[1]}，采用 DSP 数字控制 + PLC + 触摸屏，支持恒压、恒流、恒功率三种输出模式。按 10 A/dm²、650V 工艺平台估算，适合单挂成膜面积 {area_map[m["key"]]} 的工况，典型应用于{m["scene_zh"]}。</p>'
        f'<p>{m["summary_zh"]} 整机采用强制风冷（{m["cool_zh"]}），标配过流、过压、过热、短路等保护，支持 30Hz–3kHz 脉冲频率与正负互补占空比；如工艺需要正负脉冲独立可调，可在下单时选择 NHWYDM-B 双极性配置。</p>'
        '<h3>适用场景</h3><ul>'
        f'<li>{m["scene_zh"]}：铝、镁、钛合金工件的常规微弧氧化处理；</li>'
        '<li>需要多段工艺曲线、批次参数可复现的批量生产场景；</li>'
        '<li>需要 RS485 通讯、接入 PLC 或数据记录的自动化产线；</li>'
        '<li>希望以标准机型控制预算、同时保留后续扩展双极性可能的项目。</li></ul>'
        '<h3>选型提示</h3><p>若您的订单面积会持续增长，或工件带尖角、深孔、薄壁结构，建议与我们工程师确认是否需要选大一档功率或双极性配置；实际供货参数与配置以双方确认的技术协议为准。</p>'
    )
    adv = [
        {'icon': 'bolt', 'title': '宽范围输出', 'text': f'正向 0–750V 连续可调，最大正向电流 {m["ipos"].split("–")[1]}，覆盖铝、镁、钛常见工艺窗口。'},
        {'icon': 'gear', 'title': 'DSP 数字控制', 'text': '恒压 / 恒流 / 恒功率三种模式，软启动 1s，稳压稳流精度 ≤1%。'},
        {'icon': 'pulse', 'title': '脉冲参数灵活', 'text': '频率 30Hz–3kHz、正负互补占空比，可选双极性正负脉冲比 1:1–15:1。'},
        {'icon': 'shield', 'title': '保护完备', 'text': '过流、过压、过热、短路等保护；支持槽液温控、缺水等外部联锁扩展。'},
    ]
    spec_rows = model_spec_rows(m)
    faq = [
        (f'{m["model"]} 适合多大面积的工件？', f'按 10 A/dm²、工艺电压 650V、预留 20% 电流余量估算，单挂成膜面积建议在 {area_map[m["key"]]} 以内。实际面积取决于材质、电流密度与挂具布置，建议使用在线计算器或让工程师复核。'),
        ('输入电源必须三相 380V 吗？', '标准配置为三相 AC 380V ±15%，50/60Hz。实验室等特殊场景可在下单时评估单相 220V 等定制输入，具体以技术协议为准。'),
        ('可以配置双极性脉冲吗？', '可以。NHWYDM-B 双极性配置支持正负脉冲独立可调，正负脉冲比 1:1–15:1；建议在询价时说明工件材质与工艺目标。'),
        ('报价包含哪些内容？', '标准报价含主机、随机文件与出厂检验；是否含槽体、冷却、电缆、安装调试与培训，按配置清单与技术协议确认。'),
    ]
    other_cards = ''.join(
        f'<a class="related-post" href="{{{{products/{x["key"]}/}}}}"><span>{x["power"]} · {x["ipos"]}</span><strong>{x["model"]}</strong></a>' for x in others)
    nav_html = ''
    if prev_m:
        nav_html += f'<a href="{{{{products/{prev_m["key"]}/}}}}">← 上一款：{prev_m["model"]}</a>'
    if next_m:
        nav_html += f'<a href="{{{{products/{next_m["key"]}/}}}}">下一款：{next_m["model"]} →</a>'
    content = f'''
<section class="section">
  <div class="container">
    <div class="product-hero">
      <div class="ph-media"><span class="ph-model-tag">{m["model"]}</span><img src="{{{{{m["img"]}}}}}" alt="{m["model"]} 微弧氧化电源 {m["power"]} 产品图" width="600" height="640"></div>
      <div class="ph-info">
        <div class="ph-sub">NHWYDM 系列 · 标准生产型</div>
        <h2 class="ph-title">{m["model"]}</h2>
        <p class="ph-tagline">{m["power"]} 标准型微弧氧化电源 · {m["vpos"]} 正向 / {m["vneg"]} 反向</p>
        <p class="ph-lead">{m["summary_zh"]}</p>
        <ul class="ph-quick">
          <li>{icon("bolt", "ico ico-sm")}<span>额定功率 <b>{m["power"]}</b></span></li>
          <li>{icon("target", "ico ico-sm")}<span>正向电流 <b>{m["ipos"]}</b></span></li>
          <li>{icon("pulse", "ico ico-sm")}<span>正负脉冲比 <b>1:1–15:1（可选）</b></span></li>
          <li>{icon("thermo", "ico ico-sm")}<span>冷却方式 <b>{m["cool_zh"]}</b></span></li>
        </ul>
        <div class="ph-actions">
          <a class="btn btn-primary" href="{{{{inquiry/}}}}">获取报价与配置</a>
          <a class="btn btn-ghost" href="{{{{products/compare/}}}}">参数对比</a>
          <a class="btn btn-ghost" href="tel:{C.TEL}">{icon("phone", "ico ico-sm")}{C.TEL}</a>
        </div>
        <p class="ph-note">* 页面参数为代表性配置，实际供货以双方确认的技术协议为准。支持免费打样与选型计算。</p>
      </div>
    </div>
    <nav class="detail-tabs" aria-label="产品信息导航">
      <a class="active" href="#desc">产品描述</a><a href="#adv">卓越优势</a><a href="#spec">技术参数</a><a href="#faq">常见问题</a>
    </nav>
    <div class="detail-section" id="desc"><h2>产品描述</h2><div class="prose">{desc_html}</div></div>
    <div class="detail-section" id="adv"><h2>卓越优势</h2>{T.feature_grid(adv, 2)}</div>
    <div class="detail-section" id="spec"><h2>技术参数</h2>{T.spec_table(spec_rows)}<p class="table-note">以上参数为 NHWYDM 系列公开资料整理的代表性值；不同批次与定制配置可能存在差异，以技术协议与随机图纸为准。</p></div>
    <div class="detail-section" id="faq"><h2>常见问题</h2>{T.faq_list(faq, open_first=True)}</div>
    <div class="model-nav">{nav_html}<a href="{{{{products/compare/}}}}">查看全部四款对比 →</a></div>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">SAME SERIES</div><h2>同系列其他型号</h2></div>
    <div class="related-grid">{other_cards}</div>
  </div>
</section>
{T.cta(f"需要评估 {m['model']} 是否够用？", "把工件尺寸、材质、挂具数量与节拍发给我们，工程师会给出功率核算与配置建议。", [("在线询价", "inquiry/", "primary"), ("免费打样", "service/sample/", "ghost")])}'''
    schema = {
        '@context': 'https://schema.org', '@type': 'Product',
        'name': f'{m["model"]} 微弧氧化电源', 'sku': m['model'], 'category': '微弧氧化电源',
        'description': m['summary_zh'] + ' 正向 0–750V、反向 0–250V，恒压/恒流/恒功率，DSP+PLC 控制。',
        'image': C.BASE_URL + '/' + m['img'],
        'brand': {'@type': 'Brand', 'name': 'NHWYDM'},
        'manufacturer': {'@id': C.BASE_URL + '/#organization'},
        'url': T.url_for('products/' + m['key'] + '/'),
        'additionalProperty': [
            {'@type': 'PropertyValue', 'name': k, 'value': v} for k, v in
            [('额定功率', m['power']), ('正向输出电压', m['vpos']), ('反向输出电压', m['vneg']), ('正向输出电流', m['ipos']), ('冷却方式', m['cool_zh'])]
        ],
    }
    return {
        'lang': 'zh', 'rel': 'products/' + m['key'] + '/', 'key': 'model-' + m['key'], 'nav': 'products', 'pid': ['P09', 'P10', 'P11', 'P12'][idx],
        'title': f'{m["model"]} 微弧氧化电源_{m["power"]}正向750V反向250V_济南能华机电',
        'desc': f'{m["model"]} 微弧氧化电源：额定功率 {m["power"]}，正向 0–750V、反向 0–250V，正向电流 {m["ipos"]}，DSP+PLC+触摸屏，恒压/恒流/恒功率。{m["summary_zh"]}',
        'keywords': f'{m["model"]},微弧氧化电源,{m["power"]}微弧氧化电源,NHWYDM系列',
        'banner': {'kicker': 'NHWYDM 系列 · ' + m['power'], 'title': f'{m["model"]} 微弧氧化电源', 'sub': m['summary_zh'], 'class': 'compact deep',
                   'bg': 'assets/img/bg/bg-banner.jpg'},
        'crumbs': [('产品中心', 'products/'), ('标准生产型', 'products/production/'), (m['model'], None)],
        'content': content, 'schema': [schema],
        'priority': '0.85', 'changefreq': 'monthly', 'pair': 'en/products/' + m['key'] + '/',
    }


# ===========================================================================
# 导出
# ===========================================================================
def all_pages():
    pages = [overview_page(), compare_page()]
    for key in ['lab', 'production', 'high-power', 'bipolar', 'turnkey', 'custom']:
        pages.append(series_page(key))
    for m in C.MODELS:
        pages.append(model_page(m))
    return pages