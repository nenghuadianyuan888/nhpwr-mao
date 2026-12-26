# -*- coding: utf-8 -*-
"""全站基础配置：公司信息、导航、产品数据与通用链接。"""

# 注意：上线前请把 BASE_URL 改为西部数码解析后的正式二级域名
BASE_URL = 'https://mao.nhpwr.com'

BRAND_ZH = '能华机电'
BRAND_EN = 'NH POWER'
COMPANY_ZH = '济南能华机电设备有限公司'
COMPANY_EN = 'Jinan Nenghua Mechanical & Electrical Equipment Co., Ltd.'
ADDRESS_ZH = '山东省济南市高新区联合财富广场1号楼1506'
ADDRESS_EN = 'Room 1506, Building 1, United Fortune Plaza, High-tech Zone, Jinan, Shandong, China'
TEL = '0531-68684888'
MOBILE = '18766446695'
MOBILE_DISPLAY_ZH = '187 6644 6695'
MOBILE_DISPLAY_EN = '+86 187 6644 6695'
WHATSAPP = '+86 187 6644 6695'
WHATSAPP_URL = 'https://wa.me/8618766446695'
EMAIL = '18766446695@163.com'
HOURS_ZH = '周一至周六 8:30–18:00'
HOURS_EN = 'Mon–Sat, 8:30–18:00 (GMT+8)'
QR_IMG = 'assets/img/wechat-qr.png'

NAV_ZH = [
    ('home', '首页', ''),
    ('products', '产品中心', 'products/'),
    ('applications', '应用领域', 'applications/'),
    ('technology', '技术与选型', 'technology/'),
    ('service', '服务与支持', 'service/'),
    ('cases', '案例中心', 'cases/'),
    ('blog', '新闻资讯', 'blog/'),
    ('about', '关于我们', 'about/'),
    ('contact', '联系我们', 'contact/'),
]
NAV_EN = [
    ('home', 'Home', ''),
    ('products', 'Products', 'products/'),
    ('applications', 'Applications', 'applications/'),
    ('technology', 'Technology', 'technology/'),
    ('service', 'Services', 'service/'),
    ('cases', 'Cases', 'cases/'),
    ('blog', 'News', 'blog/'),
    ('about', 'About', 'about/'),
    ('contact', 'Contact', 'contact/'),
]

FOOTER_COLS_ZH = [
    ('产品中心', [
        ('实验室研发型', 'products/lab/'),
        ('标准生产型', 'products/production/'),
        ('大功率产线型', 'products/high-power/'),
        ('双极性脉冲定制型', 'products/bipolar/'),
        ('成套设备', 'products/turnkey/'),
        ('参数对比表', 'products/compare/'),
    ]),
    ('应用领域', [
        ('铝合金微弧氧化', 'applications/aluminum/'),
        ('镁合金微弧氧化', 'applications/magnesium/'),
        ('钛合金微弧氧化', 'applications/titanium/'),
        ('航空航天', 'industries/aerospace/'),
        ('汽车新能源', 'industries/automotive/'),
        ('3C 电子', 'industries/3c-electronics/'),
    ]),
    ('技术与选型', [
        ('工作原理', 'technology/principle/'),
        ('核心参数解读', 'technology/parameters/'),
        ('双极 vs 单极', 'technology/bipolar-vs-unipolar/'),
        ('微弧氧化 vs 阳极氧化', 'technology/mao-vs-anodizing/'),
        ('工艺参数参考', 'technology/process-reference/'),
        ('选型指南', 'selection/guide/'),
    ]),
    ('服务与支持', [
        ('免费打样', 'service/sample/'),
        ('交付与验收', 'service/acceptance/'),
        ('安装调试与培训', 'service/installation/'),
        ('售后与备件', 'service/support/'),
        ('常见问题 FAQ', 'faq/'),
        ('资料下载', 'downloads/'),
    ]),
    ('资讯中心', [
        ('案例中心', 'cases/'),
        ('技术文章', 'blog/'),
        ('视频中心', 'video/'),
        ('工厂与检测设备', 'about/factory/'),
        ('在线询价', 'inquiry/'),
        ('网站地图', 'sitemap/'),
    ]),
]
FOOTER_COLS_EN = [
    ('Products', [
        ('Laboratory R&D Type', 'products/lab/'),
        ('Standard Production Type', 'products/production/'),
        ('High-Power Line Type', 'products/high-power/'),
        ('Bipolar Pulse Custom Type', 'products/bipolar/'),
        ('Turnkey Systems', 'products/turnkey/'),
        ('Model Comparison', 'products/compare/'),
    ]),
    ('Applications', [
        ('Aluminum Alloy', 'applications/aluminum/'),
        ('Magnesium Alloy', 'applications/magnesium/'),
        ('Titanium Alloy', 'applications/titanium/'),
        ('Aerospace', 'industries/aerospace/'),
        ('Automotive & EV', 'industries/automotive/'),
        ('3C Electronics', 'industries/3c-electronics/'),
    ]),
    ('Technology', [
        ('Working Principle', 'technology/principle/'),
        ('Key Parameters', 'technology/parameters/'),
        ('Bipolar vs Unipolar', 'technology/bipolar-vs-unipolar/'),
        ('MAO vs Anodizing', 'technology/mao-vs-anodizing/'),
        ('Process Reference', 'technology/process-reference/'),
        ('Selection Guide', 'selection/guide/'),
    ]),
    ('Services', [
        ('Free Sampling', 'service/sample/'),
        ('Acceptance & Delivery', 'service/acceptance/'),
        ('Installation & Training', 'service/installation/'),
        ('After-sales & Spares', 'service/support/'),
        ('FAQ', 'faq/'),
        ('Downloads', 'downloads/'),
    ]),
    ('Resources', [
        ('Cases', 'cases/'),
        ('News & Articles', 'blog/'),
        ('About Us', 'about/'),
        ('Factory & Equipment', 'about/factory/'),
        ('Request a Quote', 'inquiry/'),
        ('Site Map', 'sitemap/'),
    ]),
]

# ---------------------------------------------------------------------------
# 产品型号（公开资料整理，实际供货以技术协议为准）
# ---------------------------------------------------------------------------
MODELS = [
    {
        'key': 'nhwydm750-20', 'model': 'NHWYDM750-20', 'img': 'assets/img/products/model-20.webp',
        'power': '20 kW', 'vpos': '0–750 V', 'vneg': '0–250 V', 'ipos': '0–20 A',
        'cool_zh': '强制风冷', 'cool_en': 'Forced air cooling', 'scene_zh': '实验室 / 中试线', 'scene_en': 'Lab / pilot line',
        'summary_zh': '20kW 标准机型，机身紧凑、调节细腻，适合高校实验室、研究所与小批量中试线使用。',
        'summary_en': '20 kW standard model with compact footprint and fine regulation for universities, research institutes and pilot lines.',
    },
    {
        'key': 'nhwydm750-30', 'model': 'NHWYDM750-30', 'img': 'assets/img/products/model-30.webp',
        'power': '30 kW', 'vpos': '0–750 V', 'vneg': '0–250 V', 'ipos': '0–30 A',
        'cool_zh': '强制风冷', 'cool_en': 'Forced air cooling', 'scene_zh': '研发中心 / 小批量生产', 'scene_en': 'R&D center / small-batch production',
        'summary_zh': '30kW 机型在体积与输出能力之间取得平衡，适合研发中心多品种、小批量的柔性生产。',
        'summary_en': '30 kW model balances footprint and output for flexible, multi-variety small-batch production.',
    },
    {
        'key': 'nhwydm750-50', 'model': 'NHWYDM750-50', 'img': 'assets/img/products/model-50.webp',
        'power': '50 kW', 'vpos': '0–750 V', 'vneg': '0–250 V', 'ipos': '0–50 A',
        'cool_zh': '强制风冷（可选水冷）', 'cool_en': 'Forced air (water cooling optional)', 'scene_zh': '标准生产线', 'scene_en': 'Standard production line',
        'summary_zh': '50kW 机型是标准生产线的主力功率段，可带单挂或双挂工件，工艺重复性好。',
        'summary_en': '50 kW is the mainstream power range for production lines, supporting single or double racks with good repeatability.',
    },
    {
        'key': 'nhwydm750-100', 'model': 'NHWYDM750-100', 'img': 'assets/img/products/model-100.webp',
        'power': '100 kW', 'vpos': '0–750 V', 'vneg': '0–250 V', 'ipos': '0–100 A',
        'cool_zh': '强制风冷 / 风冷+水冷', 'cool_en': 'Forced air / air + water cooling', 'scene_zh': '大件 / 批量产线', 'scene_en': 'Large parts / volume line',
        'summary_zh': '100kW 机型面向大件与批量产线，输出余量充足，支持长时间连续运行与多段工艺曲线。',
        'summary_en': '100 kW model serves large parts and volume lines with generous margin for long continuous runs and multi-stage recipes.',
    },
]

COMMON_SPEC_ROWS_ZH = [
    ('正向输出电压', '0–750 V 连续可调'),
    ('反向输出电压', '0–250 V'),
    ('输出模式', '恒压 / 恒流 / 恒功率'),
    ('脉冲频率', '30 Hz–3 kHz'),
    ('占空比', '正向 0–70%，反向 30%（正负互补，可定制）'),
    ('正负脉冲比', '1:1–15:1 可调'),
    ('输出波形', '方波'),
    ('输入电源', '三相 AC 380V ±15%，50/60 Hz（可定制单相 220V）'),
    ('控制方式', 'DSP 数字控制 + PLC + 触摸屏'),
    ('通讯接口', 'RS485（可选扩展工业总线）'),
    ('软启动', '1 s'),
    ('稳压 / 稳流精度', '≤ 1%'),
    ('保护功能', '过流、过压、过热、短路、缺水（水冷机型）等'),
    ('使用环境', '0–40℃，通风良好，无腐蚀性气体'),
    ('外形尺寸 / 重量', '以随机图纸与装箱单为准'),
]
COMMON_SPEC_ROWS_EN = [
    ('Positive output voltage', '0–750 V, continuously adjustable'),
    ('Negative output voltage', '0–250 V'),
    ('Output modes', 'Constant voltage / constant current / constant power'),
    ('Pulse frequency', '30 Hz–3 kHz'),
    ('Duty cycle', 'Positive 0–70%, negative 30% (complementary, customizable)'),
    ('Positive/negative pulse ratio', '1:1–15:1 adjustable'),
    ('Output waveform', 'Square wave'),
    ('Input power', '3-phase AC 380 V ±15%, 50/60 Hz (single-phase 220 V optional)'),
    ('Control', 'DSP digital control + PLC + touch screen'),
    ('Communication', 'RS485 (industrial bus optional)'),
    ('Soft start', '1 s'),
    ('Regulation accuracy', '≤ 1% (constant voltage / current)'),
    ('Protection', 'Over-current, over-voltage, over-temperature, short circuit, water shortage (water-cooled models), etc.'),
    ('Ambient temperature', '0–40 °C, well ventilated, non-corrosive atmosphere'),
    ('Dimensions / weight', 'Per certifying drawing and packing list'),
]

# 系列列表（卡片/导航/面包屑用）
SERIES_LIST = [
    {'key': 'lab', 'img': 'assets/img/products/lab.webp', 'icon': 'flask', 'zh': '实验室研发型', 'en': 'Laboratory R&D Type',
     'sub_zh': 'NHWYDM-L', 'sub_en': 'NHWYDM-L', 'href_zh': 'products/lab/', 'href_en': 'en/products/lab/'},
    {'key': 'production', 'img': 'assets/img/products/production.webp', 'icon': 'bolt', 'zh': '标准生产型', 'en': 'Standard Production Type',
     'sub_zh': 'NHWYDM', 'sub_en': 'NHWYDM', 'href_zh': 'products/production/', 'href_en': 'en/products/production/'},
    {'key': 'high-power', 'img': 'assets/img/products/high-power.webp', 'icon': 'factory', 'zh': '大功率产线型', 'en': 'High-Power Line Type',
     'sub_zh': 'NHWYDM-H', 'sub_en': 'NHWYDM-H', 'href_zh': 'products/high-power/', 'href_en': 'en/products/high-power/'},
    {'key': 'bipolar', 'img': 'assets/img/products/bipolar.webp', 'icon': 'pulse', 'zh': '双极性脉冲定制型', 'en': 'Bipolar Pulse Custom Type',
     'sub_zh': 'NHWYDM-B', 'sub_en': 'NHWYDM-B', 'href_zh': 'products/bipolar/', 'href_en': 'en/products/bipolar/'},
    {'key': 'turnkey', 'img': 'assets/img/products/turnkey.webp', 'icon': 'layers', 'zh': '成套设备', 'en': 'Turnkey Systems',
     'sub_zh': 'MAO-T', 'sub_en': 'MAO-T', 'href_zh': 'products/turnkey/', 'href_en': 'en/products/turnkey/'},
    {'key': 'custom', 'img': 'assets/img/products/custom.webp', 'icon': 'gear', 'zh': '非标定制', 'en': 'Custom Solutions',
     'sub_zh': 'OEM / ODM', 'sub_en': 'OEM / ODM', 'href_zh': 'products/custom/', 'href_en': 'en/products/custom/'},
]

APPLICATIONS_LIST = [
    {'key': 'aluminum', 'icon': 'layers', 'zh': '铝合金', 'en': 'Aluminum Alloy', 'desc_zh': '型材、散热器、压铸件与机加工件的耐磨耐蚀陶瓷层', 'desc_en': 'Wear- and corrosion-resistant ceramic layers for profiles, heat sinks, castings and machined parts', 'href_zh': 'applications/aluminum/', 'href_en': 'en/applications/aluminum/'},
    {'key': 'magnesium', 'icon': 'shield', 'zh': '镁合金', 'en': 'Magnesium Alloy', 'desc_zh': '轻量化镁件耐蚀保护，多段升压与温和起弧控制', 'desc_en': 'Corrosion protection for lightweight magnesium parts with staged voltage rise', 'href_zh': 'applications/magnesium/', 'href_en': 'en/applications/magnesium/'},
    {'key': 'titanium', 'icon': 'award', 'zh': '钛合金', 'en': 'Titanium Alloy', 'desc_zh': '医疗器械、航空航天与装饰件的表面改性与着色', 'desc_en': 'Surface modification and coloring for medical, aerospace and decorative titanium parts', 'href_zh': 'applications/titanium/', 'href_en': 'en/applications/titanium/'},
    {'key': 'aerospace', 'icon': 'plane', 'zh': '航空航天', 'en': 'Aerospace', 'desc_zh': '铝镁钛轻量化结构件的高可靠表面防护', 'desc_en': 'Reliable surface protection for lightweight Al/Mg/Ti structural parts', 'href_zh': 'industries/aerospace/', 'href_en': 'en/industries/aerospace/'},
    {'key': 'automotive', 'icon': 'car', 'zh': '汽车新能源', 'en': 'Automotive & EV', 'desc_zh': '轮毂、散热件、轻量化结构件产线配套', 'desc_en': 'Power solutions for wheels, heat sinks and lightweight structural parts', 'href_zh': 'industries/automotive/', 'href_en': 'en/industries/automotive/'},
    {'key': '3c-electronics', 'icon': 'chip', 'zh': '3C 电子', 'en': '3C Electronics', 'desc_zh': '手机、笔电与穿戴设备镁铝外壳的质感与防护', 'desc_en': 'Finish and protection for Mg/Al housings of phones, laptops and wearables', 'href_zh': 'industries/3c-electronics/', 'href_en': 'en/industries/3c-electronics/'},
    {'key': 'medical', 'icon': 'medical', 'zh': '医疗器械', 'en': 'Medical Devices', 'desc_zh': '钛合金植入体与手术器械表面改性电源', 'desc_en': 'Power supplies for surface modification of Ti implants and surgical instruments', 'href_zh': 'industries/medical/', 'href_en': 'en/industries/medical/'},
    {'key': 'general-industrial', 'icon': 'gear', 'zh': '通用工业', 'en': 'General Industry', 'desc_zh': '五金、模具、纺机配件等耐磨耐蚀处理', 'desc_en': 'Wear and corrosion protection for hardware, molds and textile machinery parts', 'href_zh': 'industries/general-industrial/', 'href_en': 'en/industries/general-industrial/'},
]

# 英文首页使用的产品卡片简称
SERIES_EN_SHORT = {
    'lab': 'Compact, wide-range and easy to regulate — built for process validation in universities and R&D centers.',
    'production': '20–100 kW workhorse with touch screen + PLC control for repeatable batch production.',
    'high-power': '120–300 kW class with forced air / water cooling for large parts and continuous lines.',
    'bipolar': 'Independently adjustable positive and negative pulses for dense coatings on complex parts.',
    'turnkey': 'Power supply, bath, cooling, agitation and control integrated and commissioned as one system.',
    'custom': 'Tailored voltage, current, waveform, communication and enclosure for non-standard processes.',
}
SERIES_ZH_SHORT = {
    'lab': '宽范围、调节细、体积紧凑，面向高校、院所与研发中心的工艺验证。',
    'production': '20–100kW 主力功率段，触摸屏 + PLC，恒压/恒流/恒功率，批量生产重复性好。',
    'high-power': '120–300kW 大功率输出，风冷/水冷可选，适合大件与长时间连续产线。',
    'bipolar': '正负脉冲独立可调，正负脉冲比 1:1–15:1，适合复杂件与膜层致密化。',
    'turnkey': '电源、槽体、冷却、搅拌与控制系统一体化集成，交付即可投产。',
    'custom': '电压、电流、波形、通讯、防护等级按工艺协议非标定制。',
}