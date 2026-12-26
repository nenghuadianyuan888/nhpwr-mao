# -*- coding: utf-8 -*-
"""技术与选型：技术总览、原理、参数、对比、工艺参考、选型指南、计算器、价格、FAQ。"""
import site_core as C
import templates as T
from icons import icon


def waveform_svg():
    return '''<svg viewBox="0 0 920 300" role="img" aria-label="单极性脉冲与双极性脉冲波形对比示意" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="920" height="300" rx="10" fill="#f7fafd"/>
  <g font-family="Arial, 'Noto Sans SC', sans-serif" font-size="13" fill="#4b5b70">
    <text x="30" y="34" font-size="15" font-weight="700" fill="#1c2d42">单极性脉冲（正向脉冲 + 零电压间隙）</text>
    <line x1="40" y1="110" x2="880" y2="110" stroke="#c8d4e3" stroke-dasharray="5 5"/>
    <line x1="40" y1="62" x2="40" y2="140" stroke="#8ea1b8"/><polygon points="40,56 35,66 45,66" fill="#8ea1b8"/>
    <text x="48" y="60" font-size="11">+V</text><text x="48" y="142" font-size="11">0</text>
    <g fill="#2f7ad6" stroke="#1860b2" stroke-width="1.5">
      <rect x="80" y="70" width="62" height="40" rx="2"/><rect x="180" y="70" width="62" height="40" rx="2"/>
      <rect x="280" y="70" width="62" height="40" rx="2"/><rect x="380" y="70" width="62" height="40" rx="2"/>
      <rect x="480" y="70" width="62" height="40" rx="2"/><rect x="580" y="70" width="62" height="40" rx="2"/>
      <rect x="680" y="70" width="62" height="40" rx="2"/><rect x="780" y="70" width="62" height="40" rx="2"/>
    </g>
    <text x="640" y="158" font-size="12" fill="#7b899b">脉冲间隙：零电压（冷却、等待下一次放电）</text>
    <text x="30" y="196" font-size="15" font-weight="700" fill="#1c2d42">双极性脉冲（正向脉冲 + 反向脉冲交替）</text>
    <line x1="40" y1="252" x2="880" y2="252" stroke="#c8d4e3" stroke-dasharray="5 5"/>
    <line x1="40" y1="214" x2="40" y2="288" stroke="#8ea1b8"/><polygon points="40,208 35,218 45,218" fill="#8ea1b8"/>
    <text x="48" y="212" font-size="11">+V</text><text x="48" y="292" font-size="11">-V</text>
    <g fill="#2f7ad6" stroke="#1860b2" stroke-width="1.5">
      <rect x="80" y="224" width="54" height="28" rx="2"/><rect x="180" y="224" width="54" height="28" rx="2"/>
      <rect x="280" y="224" width="54" height="28" rx="2"/><rect x="380" y="224" width="54" height="28" rx="2"/>
      <rect x="480" y="224" width="54" height="28" rx="2"/><rect x="580" y="224" width="54" height="28" rx="2"/>
      <rect x="680" y="224" width="54" height="28" rx="2"/><rect x="780" y="224" width="54" height="28" rx="2"/>
    </g>
    <g fill="#f0a23a" stroke="#d5821b" stroke-width="1.5">
      <rect x="140" y="256" width="30" height="22" rx="2"/><rect x="240" y="256" width="30" height="22" rx="2"/>
      <rect x="340" y="256" width="30" height="22" rx="2"/><rect x="440" y="256" width="30" height="22" rx="2"/>
      <rect x="540" y="256" width="30" height="22" rx="2"/><rect x="640" y="256" width="30" height="22" rx="2"/>
      <rect x="740" y="256" width="30" height="22" rx="2"/><rect x="840" y="256" width="30" height="22" rx="2"/>
    </g>
    <text x="600" y="296" font-size="12" fill="#7b899b">蓝色：正向脉冲（工件为阳极）　橙色：反向脉冲（负脉冲，促进致密化、抑制烧蚀）</text>
  </g>
</svg>'''


def principle_svg():
    return '''<svg viewBox="0 0 920 390" role="img" aria-label="微弧氧化原理示意：电源、电解槽、工件阳极与阴极" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="psg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f7ad6"/><stop offset="1" stop-color="#0d3b6e"/></linearGradient>
    <linearGradient id="liq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d6ebfd"/><stop offset="1" stop-color="#b9dcfa"/></linearGradient>
    <radialGradient id="arc" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff6c9"/><stop offset=".45" stop-color="#7fc4ff"/><stop offset="1" stop-color="#2f7ad6" stop-opacity="0"/></radialGradient>
  </defs>
  <rect x="0" y="0" width="920" height="390" rx="10" fill="#f7fafd"/>
  <!-- 电源 -->
  <rect x="36" y="92" width="190" height="156" rx="10" fill="url(#psg)"/>
  <text x="131" y="128" text-anchor="middle" fill="#fff" font-family="'Noto Sans SC',Arial,sans-serif" font-size="17" font-weight="700">微弧氧化电源</text>
  <text x="131" y="152" text-anchor="middle" fill="#cfe3fa" font-family="Arial,sans-serif" font-size="12">DSP + PLC · 脉冲输出</text>
  <rect x="60" y="174" width="142" height="46" rx="5" fill="#0a2c55" opacity=".55"/>
  <text x="131" y="203" text-anchor="middle" fill="#9fd3ff" font-family="Arial,sans-serif" font-size="15">0–750V / 0–250V</text>
  <circle cx="210" cy="118" r="7" fill="#ff8a4c"/><text x="226" y="123" fill="#ffb08a" font-family="Arial" font-size="18" font-weight="700">+</text>
  <circle cx="210" cy="214" r="7" fill="#59b7ff"/><text x="226" y="220" fill="#9fd3ff" font-family="Arial" font-size="20" font-weight="700">−</text>
  <!-- 槽体 -->
  <rect x="330" y="64" width="550" height="272" rx="16" fill="#ffffff" stroke="#a9c6e4" stroke-width="2"/>
  <rect x="344" y="138" width="522" height="184" rx="10" fill="url(#liq)"/>
  <path d="M344 138 Q400 128 460 138 T580 138 T700 138 T866 138 L866 148 L344 148 Z" fill="#e9f4fe" opacity=".85"/>
  <text x="366" y="96" fill="#456" font-family="'Noto Sans SC',Arial,sans-serif" font-size="14" font-weight="600">电解槽（碱性槽液）</text>
  <!-- 阴极板 -->
  <rect x="392" y="112" width="20" height="190" rx="4" fill="#7d93ab"/>
  <rect x="790" y="112" width="20" height="190" rx="4" fill="#7d93ab"/>
  <text x="800" y="102" text-anchor="middle" fill="#4b5c70" font-family="'Noto Sans SC',Arial,sans-serif" font-size="13">阴极（−）</text>
  <!-- 工件 -->
  <rect x="538" y="120" width="124" height="176" rx="6" fill="#cfd8e3" stroke="#7c8da1" stroke-width="2"/>
  <rect x="552" y="134" width="96" height="148" rx="4" fill="#e7edf4" stroke="#a5b4c5" stroke-dasharray="4 4"/>
  <text x="600" y="216" text-anchor="middle" fill="#28384a" font-family="'Noto Sans SC',Arial,sans-serif" font-size="13" font-weight="700">铝 / 镁 / 钛</text>
  <text x="600" y="236" text-anchor="middle" fill="#4c5e73" font-family="'Noto Sans SC',Arial,sans-serif" font-size="12">工件（阳极 +）</text>
  <!-- 微弧放电 -->
  <g>
    <circle cx="522" cy="180" r="20" fill="url(#arc)"/><circle cx="522" cy="180" r="5" fill="#fff"/>
    <circle cx="524" cy="258" r="16" fill="url(#arc)"/><circle cx="524" cy="258" r="4" fill="#fff"/>
    <circle cx="678" cy="208" r="18" fill="url(#arc)"/><circle cx="678" cy="208" r="4.5" fill="#fff"/>
    <circle cx="600" cy="118" r="15" fill="url(#arc)"/><circle cx="600" cy="118" r="4" fill="#fff"/>
    <g stroke="#f0a23a" stroke-width="2.2" fill="none" stroke-linecap="round">
      <path d="M506 176 l-10 -6 l8 -6 l-10 -7"/><path d="M510 262 l-11 6 l9 5 l-11 7"/>
      <path d="M690 204 l11 -7 l-9 -5 l11 -7"/><path d="M600 100 l-6 -10 l8 3 l-5 -11"/>
    </g>
  </g>
  <text x="700" y="168" fill="#b56a0c" font-family="'Noto Sans SC',Arial,sans-serif" font-size="14" font-weight="700">微弧放电</text>
  <path d="M700 178 Q690 190 684 198" stroke="#d5821b" stroke-width="2" fill="none" marker-end="url(#arrow)"/>
  <defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L6,3 z" fill="#d5821b"/></marker></defs>
  <!-- 导线 -->
  <path d="M210 118 H300 V190 H536" fill="none" stroke="#f08a4c" stroke-width="3"/>
  <path d="M210 214 H286 V300 H400 V302" fill="none" stroke="#4d9fe8" stroke-width="3"/>
  <circle cx="388" cy="500" r="1" fill="none"/>
  <!-- 标注 -->
  <text x="336" y="360" fill="#5a6a7e" font-family="'Noto Sans SC',Arial,sans-serif" font-size="12">示意：电源在工件（阳极）与阴极之间施加高压脉冲，工件表面微区放电并原位生长陶瓷层。</text>
</svg>'''


# ---------------------------------------------------------------------------
# 技术总览
# ---------------------------------------------------------------------------
def tech_hub():
    tech_cards = [
        ('book', '微弧氧化工作原理', '等离子体放电、四个阶段与陶瓷膜原位生长过程。', 'technology/principle/'),
        ('ruler', '核心参数解读', '电压、电流密度、频率、占空比、正负脉冲比怎么配合。', 'technology/parameters/'),
        ('pulse', '双极 vs 单极', '波形差异、膜层影响与什么场景值得上双极性。', 'technology/bipolar-vs-unipolar/'),
        ('layers', '微弧氧化 vs 阳极氧化', '原理、膜层、硬度、颜色、成本与选型建议。', 'technology/mao-vs-anodizing/'),
        ('chart', '工艺参数参考', '铝、镁、钛三大材质的常用参数窗口与分段曲线。', 'technology/process-reference/'),
    ]
    sel_cards = [
        ('target', '选型指南（5 步法）', '从工件面积到功率配置，一次把电源选对。', 'selection/guide/'),
        ('calc', '在线选型计算器', '输入面积、电流密度与电压，立即得到推荐机型。', 'selection/calculator/'),
        ('doc', '价格与配置说明', '看懂 8 个影响报价的因素与报价单核对要点。', 'selection/pricing/'),
        ('chat', '常见问题 FAQ', '21 个关于选型、工艺、价格与售后的高频问题。', 'faq/'),
    ]
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">微弧氧化电源不是“能输出高压就行”：负载随膜层生长不断变化，工艺窗口又横跨电压、电流、频率与脉冲波形。这里把原理、参数与选型方法整理成一套可查、可算、可落地的知识库。</p>
    <div class="section-head" style="margin-top:34px"><div class="kicker">TECHNOLOGY</div><h2>技术原理</h2></div>
    {T.cards_grid([T.icon_card(i, t, d, r, '查看详情') for i, t, d, r in tech_cards], 3)}
    <div class="section-head" style="margin-top:48px"><div class="kicker">SELECTION</div><h2>选型工具</h2></div>
    {T.cards_grid([T.icon_card(i, t, d, r, '开始使用') for i, t, d, r in sel_cards], 4)}
  </div>
</section>
{T.cta('想要更直接的答案？', '把工件材质、尺寸、挂具数量与目标膜厚发给我们，工程师 1 个工作日内给出选型与配置建议。', [('在线询价', 'inquiry/', 'primary'), ('拨打 0531-68684888', 'tel:0531-68684888', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'technology/', 'key': 'technology', 'nav': 'technology',
        'title': '微弧氧化技术知识与选型工具中心_济南能华机电',
        'desc': '微弧氧化原理、核心参数、双极性与单极性对比、工艺参数参考，以及选型指南、在线计算器、价格说明与 FAQ，帮你系统了解微弧氧化电源。',
        'keywords': '微弧氧化原理,微弧氧化电源参数,微弧氧化选型,微弧氧化工艺',
        'banner': {'kicker': 'TECHNOLOGY & SELECTION', 'title': '技术与选型知识中心', 'sub': '从原理到参数，从选型计算到工艺窗口——把微弧氧化的经验整理成可执行的方法。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-50.webp']},
        'crumbs': [('技术与选型', None)],
        'content': content, 'schema': [], 'priority': '0.85', 'changefreq': 'monthly', 'pair': 'en/technology/',
    }


# ---------------------------------------------------------------------------
# 原理
# ---------------------------------------------------------------------------
def principle_page():
    stages = T.data_table(['阶段', '核心现象', '膜层变化', '电源关键点'], [
        ['① 阳极氧化阶段', '电压迅速上升，表面均匀析出细小气泡', '生成薄而致密的初始氧化膜', '恒流限幅 + 软启动，避免电流冲击'],
        ['② 火花放电阶段', '初膜被击穿，表面出现密集的细小火花', '放电通道周围形成多孔结构，膜层开始增厚', '控制电流密度与升压速率'],
        ['③ 微弧放电阶段', '出现较大、明亮的电弧，伴随噼啪声', '微区高温高压，陶瓷层快速生长（疏松层 + 致密层）', '恒压/恒流、频率与占空比、槽液温度'],
        ['④ 熄弧阶段', '电弧逐渐稀疏并熄灭，电流下降', '膜层趋于完整，表面封孔与致密化', '分段降流，避免骤停造成开裂'],
    ], first_col_header=True)
    flow = T.steps([
        ('前处理', '碱性除油 → 酸洗出光 → 纯水漂洗，保证表面无油、无氧化皮。'),
        ('入槽与起弧', '工件接阳极、阴极接负极；软启动限流起弧，观察火花是否均匀。'),
        ('生长与致密化', '按工艺曲线分段升压/恒压，必要时加入负脉冲，控制槽温与时间。'),
        ('熄弧与后处理', '分段降流熄弧，纯水漂洗、干燥；按需封孔或喷涂复合。'),
    ])
    faq = [
        ('微弧氧化和等离子体电解氧化（PEO）是一回事吗？', '本质上指同一类工艺，英文文献中 MAO（Micro-Arc Oxidation）与 PEO（Plasma Electrolytic Oxidation）常交替使用，均指在电解液中通过高压放电在阀金属表面原位生长陶瓷层。'),
        ('微弧氧化膜层主要由什么组成？', '以基体金属的氧化物为主（如铝合金以 Al₂O₃ 为主，钛合金以 TiO₂ 为主），并会引入电解液中的部分元素；具体相组成与性能取决于基材、槽液和工艺。'),
        ('为什么普通直流电源不能直接做微弧氧化？', '微弧氧化需要 350–750V 的高电压、快速限流与脉冲输出，负载在起弧前后呈非线性剧变；普通直流电源电压与保护不够，容易过流跳闸或损坏工件。'),
    ]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">微弧氧化（MAO）是一种在铝、镁、钛等阀金属表面<strong>原位生长陶瓷氧化膜</strong>的表面处理技术。把工件放入电解液并施加数百伏的高压脉冲，工件表面会产生大量微区火花放电，瞬时高温高压使金属氧化并烧结成与基体紧密结合的陶瓷层。</p>
      <h2>一、微弧氧化原理示意</h2>
      <div class="flow-diagram">{principle_svg()}</div>
      <p>与普通阳极氧化不同，微弧氧化的工作电压高出数十倍，膜层不是简单的“生成氧化膜”，而是经历了击穿、放电、熔融、冷却与再结晶的复杂过程。因此它需要专用的<strong>高压脉冲电源</strong>与配套的槽液冷却、搅拌系统。</p>
      <h2>二、四个阶段</h2>
      {stages}
      <h2>三、膜层结构</h2>
      <div class="spec-callout">
        <div class="sc-item"><strong>外层：疏松层</strong><span>多孔、粗糙，可做封孔、喷涂或电泳打底；摩擦件可后续磨削。</span></div>
        <div class="sc-item"><strong>内层：致密层</strong><span>决定耐蚀、绝缘与耐磨性能；负脉冲与分段升压有助于提高致密性。</span></div>
        <div class="sc-item"><strong>界面：冶金结合</strong><span>膜层由基体原位生长，与基体结合牢固，不易剥落。</span></div>
      </div>
      <h2>四、完整工艺流程</h2>
      {flow}
      <h2>五、电源在其中的作用</h2>
      <ul>
        <li><strong>提供高电压：</strong>正向 0–750V 宽范围覆盖铝镁钛常见工艺，反向 0–250V 用于双极性负脉冲；</li>
        <li><strong>精准限流与多模式控制：</strong>起弧恒流、生长恒压/恒流、满载恒功率，避免电流冲击与过烧；</li>
        <li><strong>灵活脉冲：</strong>频率、占空比、正负脉冲比可调，用于调控火花能量、膜层致密性与温升；</li>
        <li><strong>保护与记录：</strong>过流、过压、过热、短路保护与工艺曲线存储，让工艺可复现、可追溯。</li>
      </ul>
      <h2>六、常见问题</h2>
      {T.faq_list(faq, open_first=True)}
      <div class="product-strip">
        <div class="ps-copy"><h3>想把原理变成稳定的工艺？</h3><p>从 20kW 实验室机型到 300kW 产线机型，按材质与面积匹配电源；也可先寄样打样验证。</p><a class="btn btn-primary" href="{{{{products/}}}}">查看微弧氧化电源</a></div>
        <div class="ps-imgs"><img src="{{{{assets/img/products/production.webp}}}}" alt="" loading="lazy"><img src="{{{{assets/img/products/bipolar.webp}}}}" alt="" loading="lazy"></div>
      </div>
    </div>
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'technology/principle/', 'key': 'tech-principle', 'nav': 'technology', 'pid': 'P23',
        'title': '微弧氧化原理_四个阶段与陶瓷膜生长过程_济南能华机电',
        'desc': '微弧氧化（MAO/PEO）原理：微弧放电、四个阶段（阳极氧化、火花放电、微弧放电、熄弧）、三层膜结构与电源作用，配原理示意图与完整工艺流程图。',
        'keywords': '微弧氧化原理,微弧氧化是什么,微弧氧化膜层,等离子体电解氧化,微弧氧化阶段',
        'banner': {'kicker': 'TECHNOLOGY · PRINCIPLE', 'title': '微弧氧化工作原理', 'sub': '从等离子体放电到陶瓷膜原位生长：理解四个阶段与膜层结构，是调好电源参数的前提。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/high-power.webp']},
        'crumbs': [('技术与选型', 'technology/'), ('工作原理', None)],
        'content': content, 'schema': [T.faq_schema(faq)],
        'priority': '0.85', 'changefreq': 'monthly', 'pair': 'en/technology/principle/',
    }


# ---------------------------------------------------------------------------
# 核心参数解读
# ---------------------------------------------------------------------------
def parameters_page():
    rows = [
        ['正向电压', '工件（阳极）相对阴极的正向电位差', '0–750 V', '决定起弧与膜层生长能量；随膜厚增加而升高', '宽范围机型留足上限，按曲线分段升压'],
        ['反向电压', '双极性时工件的负向电位差', '0–250 V（可定制）', '负脉冲能量与致密化效果', '从 50–150V 低值试探，避免过高'],
        ['正向电流 / 电流密度', '单位时间输出电流；单位面积电流为电流密度', '0–20/30/50/100 A；8–20 A/dm²', '决定成膜速率与温升；过高易烧蚀', '按面积计算，预留 20–30% 余量'],
        ['脉冲频率', '每秒输出的脉冲组数', '30 Hz–3 kHz', '频率升高，单脉冲能量下降、组织更细密', '常规 200–1000Hz；起弧可低一些'],
        ['占空比', '一个周期内脉冲导通时间占比', '正向 0–70%，反向 30%（可定制）', '影响平均功率、成膜速率与槽液温升', '薄壁/镁件先低后高；厚膜可适当提高'],
        ['正负脉冲比', '正向与反向脉冲能量/时间之比', '1:1–15:1', '负脉冲占比越高，致密化与抑烧蚀越明显，但速率可能下降', '复杂件 1:1–3:1 起调'],
        ['输出模式', '恒压 / 恒流 / 恒功率控制方式', '三种模式', '起弧用恒流、生长用恒压/恒流、满载恒功率', '按阶段切换，避免模式冲突'],
        ['软启动', '开机后电压/电流平稳爬升的时间', '1 s', '减小起弧冲击，保护工件与器件', '保持启用；不要频繁急停急启'],
        ['保护阈值', '过流、过压、过温等动作阈值', '按机型设定', '避免设备损坏与工件报废', '按工艺上限 +10%–20% 设置'],
    ]
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">微弧氧化电源的触摸屏上有很多参数，但它们并不是各自独立的——电压与电流互相制约，频率与占空比共同决定平均功率，正负脉冲比又影响致密化与温升。下面把核心参数逐一拆开。</p>
    {T.data_table(['参数', '含义', '常见范围', '对工艺的影响', '设置建议'], rows, first_col_header=True)}
    <p class="table-note">“常见范围”为 NHWYDM 系列与常规微弧氧化工艺的参考值，不同材质、槽液与工件结构存在差异，请以打样结果为准。</p>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">TUNING ORDER</div><h2>建议的调参顺序</h2>
      <p class="section-sub">不要一次改多个参数：先稳住起弧，再调能量，最后微调脉冲波形，才能判断每个参数的真实作用。</p></div>
    {T.steps([
        ('先定电流密度与面积', '按工件面积算出峰值电流，选择能覆盖该电流的机型；起弧阶段用恒流限幅。'),
        ('再定电压平台', '根据材质与目标膜厚确定最高电压；750V 机型为大多数铝镁钛工艺留足余量。'),
        ('调整频率与占空比', '先固定一个常用频率与占空比，观察火花与膜层；再小步调整，记录温升。'),
        ('尝试正负脉冲比', '复杂件、镁合金、致密化需求高时，从 1:1–3:1 的负脉冲占比开始试验。'),
        ('固化多段工艺曲线', '把起弧—生长—致密化—熄弧写入曲线，锁定关键参数，形成可复现配方。'),
    ])}
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head"><div class="kicker">FAQ</div><h2>参数常见问题</h2></div>
    {T.faq_list([
        ('频率越高，膜层越好吗？', '不一定。频率升高会让单脉冲能量下降、火花更细密，有利于表面细腻度，但过高会降低成膜效率；需要结合占空比与槽液状态找到平衡。'),
        ('占空比和电流密度是一回事吗？', '不是。电流密度描述的是输出电流与面积的关系；占空比描述脉冲的导通比例。相同电流密度下提高占空比，平均功率会上升，温升也会增加。'),
        ('恒压和恒流模式应该怎么选？', '起弧阶段推荐恒流限幅，防止电流冲击；膜层进入稳定生长后可用恒压或恒流控制；当功率接近额定上限时由恒功率接管，避免过载。'),
    ], open_first=True)}
  </div>
</section>
{T.cta('想拿到针对您材质的参数起点？', '把材质、槽液体系与目标膜厚告诉我们，可安排打样并给出推荐的多段工艺曲线。', [('申请免费打样', 'service/sample/', 'primary'), ('查看工艺参数参考', 'technology/process-reference/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'technology/parameters/', 'key': 'tech-parameters', 'nav': 'technology', 'pid': 'P24',
        'title': '微弧氧化电源核心参数解读_电压/电流/频率/占空比/正负脉冲_能华机电',
        'desc': '微弧氧化电源参数解读：正向/反向电压、电流密度、脉冲频率、占空比、正负脉冲比、输出模式、软启动与保护阈值，附调参顺序与常见问题。',
        'keywords': '微弧氧化电源参数,微弧氧化电压,微弧氧化电流密度,微弧氧化频率,占空比,正负脉冲比',
        'banner': {'kicker': 'TECHNOLOGY · PARAMETERS', 'title': '微弧氧化电源核心参数解读', 'sub': '电压、电流、频率、占空比、正负脉冲比——读懂每个参数，才能调出稳定可复现的工艺。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-30.webp']},
        'crumbs': [('技术与选型', 'technology/'), ('核心参数解读', None)],
        'content': content, 'schema': [T.faq_schema([
            ('频率越高，膜层越好吗？', '不一定。频率升高会让单脉冲能量下降、火花更细密，有利于表面细腻度，但过高会降低成膜效率；需要结合占空比与槽液状态找到平衡。'),
            ('占空比和电流密度是一回事吗？', '不是。电流密度描述的是输出电流与面积的关系；占空比描述脉冲的导通比例。相同电流密度下提高占空比，平均功率会上升，温升也会增加。'),
            ('恒压和恒流模式应该怎么选？', '起弧阶段推荐恒流限幅，防止电流冲击；膜层进入稳定生长后可用恒压或恒流控制；当功率接近额定上限时由恒功率接管，避免过载。'),
        ])],
        'priority': '0.8', 'changefreq': 'monthly', 'pair': 'en/technology/parameters/',
    }


# ---------------------------------------------------------------------------
# 双极 vs 单极
# ---------------------------------------------------------------------------
def bipolar_compare_page():
    faq = [
        ('双极性脉冲电源费电吗？', '双极性增加了反向脉冲的能量输出，总能耗会略高于单极性；但若能减少返工、提升良率，综合成本未必更高。建议用实际工件做单/双极对比后再判断。'),
        ('所有单极性电源都能加钱升级成双极吗？', '不一定，需要看主回路、变压器与控制是否预留；通常建议直接选择 NHWYDM-B 双极性机型，或在订货时配置双极模块。'),
        ('双极性的负电压是不是越高越好？', '不是。负压与负脉宽需要匹配工件结构、槽液与目标膜层；过高会拉低成膜速率、增加温升与能耗，建议在打样中逐步优化。'),
    ]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">“双极性是不是更高级？”准确的说法是：双极性是更灵活的工艺工具。它通过正向脉冲与反向脉冲交替输出，给电场分布、膜层致密性与温升控制增加了新的调节维度。下面从波形开始讲清两者的差异。</p>
      <h2>一、波形对比</h2>
      <div class="flow-diagram">{waveform_svg()}</div>
      <p><strong>单极性脉冲</strong>只有正向脉冲与零电压间隙：结构简单、成本较低、成膜效率高，适合常规铝件与稳定单一工艺。<strong>双极性脉冲</strong>在正向脉冲后加入反向（负）脉冲：工件短暂作为阴极，表面电场与热量被重新分布，从而影响膜层的致密化与均匀性。</p>
      <h2>二、对比表</h2>
      {T.data_table(['对比维度', '单极性脉冲', '双极性脉冲'], [
          ['波形', '正向脉冲 + 零电压间隙', '正向脉冲 + 反向脉冲交替'],
          ['设备成本', '较低', '较高（需反向功率单元与独立控制）'],
          ['膜层致密性', '常规需求可满足', '通常更易获得致密内层，粗糙度更可控'],
          ['成膜速率', '较高', '视负脉冲能量而定，可能略低但工艺窗口更宽'],
          ['温升与烧蚀', '热量集中在工件表面', '负脉冲阶段有助于均匀化、降低局部烧蚀风险'],
          ['复杂件 / 深孔', '边角易集中放电', '电场分布更均匀，对尖角、深孔更友好'],
          ['适合场景', '常规装饰、防护、批量稳定件', '复杂结构件、镁合金、钛合金、高端膜层'],
      ], first_col_header=True)}
      <h2>三、负脉冲在做什么</h2>
      <ul>
        <li><strong>削峰：</strong>缓解尖角与边缘的集中放电，降低局部烧蚀风险；</li>
        <li><strong>致密化：</strong>负脉冲阶段有利于膜层内应力释放与结构致密；</li>
        <li><strong>降温：</strong>在脉冲间隙之外进一步减少热积累，对镁合金、薄壁件更友好。</li>
      </ul>
      <h2>四、什么情况值得选双极性</h2>
      {T.checklist(['复杂结构件：多孔、深腔、尖角多，单极边角易烧蚀；', '镁合金、钛合金等对电流分布敏感的材质；', '高端外观件、医疗或航空件，对一致性与致密性要求高；', '现有产线膜层不均、返工率高，想从电源侧改善；', '需要做正负脉冲工艺开发与配方储备。'], cols=2)}
      <h2>五、常见问题</h2>
      {T.faq_list(faq, open_first=True)}
      <div class="product-strip">
        <div class="ps-copy"><h3>NHWYDM-B 双极性脉冲电源</h3><p>正向 0–750V、反向 0–250V，正负脉冲比 1:1–15:1 独立可调；20–300kW 均可配置。</p><a class="btn btn-primary" href="{{{{products/bipolar/}}}}">查看双极性产品</a></div>
        <div class="ps-imgs"><img src="{{{{assets/img/products/bipolar.webp}}}}" alt="" loading="lazy"></div>
      </div>
    </div>
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'technology/bipolar-vs-unipolar/', 'key': 'tech-bipolar', 'nav': 'technology', 'pid': 'P25',
        'title': '双极性脉冲和单极性脉冲微弧氧化电源的区别_波形/膜层/成本对比_能华机电',
        'desc': '单极性与双极性脉冲微弧氧化电源的区别：波形、膜层致密性、成膜速率、温升、复杂件适应性与成本对比，帮你判断是否值得选双极性。',
        'keywords': '双极性脉冲微弧氧化电源,单极性脉冲,双极性 单极性 区别,正负脉冲',
        'banner': {'kicker': 'TECHNOLOGY · BIPOLAR VS UNIPOLAR', 'title': '双极性 vs 单极性脉冲电源', 'sub': '波形只差一个反向脉冲，工艺窗口却大不相同：到底该选哪一种？',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/bipolar.webp']},
        'crumbs': [('技术与选型', 'technology/'), ('双极 vs 单极', None)],
        'content': content, 'schema': [T.faq_schema(faq)],
        'priority': '0.85', 'changefreq': 'monthly', 'pair': 'en/technology/bipolar-vs-unipolar/',
    }


# ---------------------------------------------------------------------------
# MAO vs 阳极氧化
# ---------------------------------------------------------------------------
def anodizing_compare_page():
    faq = [
        ('微弧氧化可以完全替代硬质阳极氧化吗？', '不一定。硬质氧化在部分铝合金上仍有成本与工艺成熟度优势；微弧氧化更适合需要更高硬度、耐蚀、绝缘，或镁/钛合金的场景。建议按性能目标与单件成本综合评估。'),
        ('微弧氧化膜层能染色吗？', '微弧氧化膜以灰白、棕、黑等基色为主，直接染色的色彩丰富度不如普通阳极氧化；如需特定颜色，可通过调整槽液配方、膜厚与封孔/涂装复合工艺实现，需打样确认。'),
        ('做微弧氧化需要改造现有阳极氧化线吗？', '需要评估。微弧氧化槽液多为碱性体系，且对槽温、冷却与电源要求不同；原有阳极氧化槽体、整流器与冷却系统通常需要改造或新建，具体可上门勘查。'),
    ]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">普通阳极氧化、硬质阳极氧化与微弧氧化，都是铝及轻合金的常见表面处理方式，但原理、膜层与适用场景差别很大。选对了工艺，性能与成本才能平衡。</p>
      <h2>一、三种工艺对比</h2>
      {T.data_table(['对比维度', '普通阳极氧化', '硬质阳极氧化', '微弧氧化（MAO）'], [
          ['工作电压', '约 12–20 V 直流', '约 25–60 V', '约 350–750 V 脉冲'],
          ['膜层性质', '多孔氧化铝膜', '厚而硬的氧化铝膜', '原位生长的陶瓷层（含电解液组分）'],
          ['典型膜厚', '5–20 μm', '20–60 μm', '10–60 μm（可调）'],
          ['硬度', '较低（HV 200–400）', '高（HV 350–500）', '很高（HV 500–1500，视材质工艺）'],
          ['耐蚀耐磨', '一般，需封孔', '较好', '好，尤其适合耐磨、耐蚀、绝缘'],
          ['颜色', '可染色，色彩丰富', '偏灰黑、深色系', '灰白、棕、黑为主，配色需工艺开发'],
          ['尺寸影响', '向外生长 + 向内渗透', '尺寸变化较明显', '以向外生长为主，需预留公差'],
          ['设备投入', '低', '中', '较高（高压脉冲电源 + 冷却温控）'],
          ['适用场景', '装饰、外观件、散热件', '高耐磨铝件', '耐磨耐蚀、绝缘、镁/钛合金、高端装备'],
      ], first_col_header=True)}
      <h2>二、怎么选？</h2>
      {T.checklist(['需要丰富颜色、镜面或拉丝外观 → 优先普通阳极氧化；', '铝件高耐磨、耐刮擦，膜厚 30 μm 以上 → 硬质氧化或微弧氧化都可评估；', '高硬度 + 强耐蚀 + 电绝缘，或工件是镁合金 / 钛合金 → 微弧氧化；', '既要外观又要耐蚀 → 微弧氧化打底 + 封孔 + 喷涂/电泳复合。'], cols=2)}
      <h2>三、切换工艺前要算的账</h2>
      <ul>
        <li><strong>公差：</strong>微弧氧化膜以向外生长为主，精密配合面需遮蔽或留加工余量；</li>
        <li><strong>成本：</strong>电源投入、槽液维护、冷却能耗都要计入单件成本，但返工率与寿命提升可摊平投入；</li>
        <li><strong>打样：</strong>不同牌号铝合金的膜色与生长速率差异大，量产前务必用实际工件验证。</li>
      </ul>
      <h2>四、常见问题</h2>
      {T.faq_list(faq, open_first=True)}
      <div class="product-strip">
        <div class="ps-copy"><h3>想评估“换不换微弧氧化”？</h3><p>把工件、现有工艺与性能目标告诉我们，我们会客观给出建议，可先申请免费打样。</p><a class="btn btn-primary" href="{{{{service/sample/}}}}">申请免费打样</a></div>
        <div class="ps-imgs"><img src="{{{{assets/img/products/production.webp}}}}" alt="" loading="lazy"></div>
      </div>
    </div>
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'technology/mao-vs-anodizing/', 'key': 'tech-anodizing', 'nav': 'technology', 'pid': 'P26',
        'title': '微弧氧化和阳极氧化的区别_硬质氧化对比与选型建议_能华机电',
        'desc': '微弧氧化、普通阳极氧化、硬质阳极氧化的原理、电压、膜厚、硬度、耐蚀、颜色、尺寸与成本对比，附选型建议与切换工艺注意事项。',
        'keywords': '微弧氧化和阳极氧化的区别,微弧氧化 硬质氧化,阳极氧化对比,微弧氧化 阳极氧化',
        'banner': {'kicker': 'TECHNOLOGY · MAO VS ANODIZING', 'title': '微弧氧化 vs 阳极氧化', 'sub': '三种工艺不是谁替代谁：按膜层性能、外观与成本选，才能少走弯路。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-50.webp']},
        'crumbs': [('技术与选型', 'technology/'), ('微弧氧化 vs 阳极氧化', None)],
        'content': content, 'schema': [T.faq_schema(faq)],
        'priority': '0.8', 'changefreq': 'monthly', 'pair': 'en/technology/mao-vs-anodizing/',
    }


# ---------------------------------------------------------------------------
# 工艺参数参考
# ---------------------------------------------------------------------------
def process_reference_page():
    rows = [
        ['铝合金', '8–20 A/dm²', '450–700 V', '50–2000 Hz', '10%–60%', '1:1–10:1', '10–35 ℃', '10–60 min', '10–60 μm'],
        ['镁合金', '5–15 A/dm²', '350–600 V', '100–1000 Hz', '10%–40%', '1:1–3:1', '15–30 ℃', '10–40 min', '5–30 μm'],
        ['钛合金', '8–20 A/dm²', '450–700 V', '100–2000 Hz', '10%–50%', '1:1–5:1', '10–35 ℃', '10–30 min', '5–40 μm'],
    ]
    curve = [
        ['① 起弧', '恒流', '8–10 A/dm² 限流（镁 5–8）；软启动 1s；观察火花均匀', '1–3 min'],
        ['② 生长', '恒流 → 恒压', '按斜率分段升压，每段 30–60s；保持槽压稳步上升', '15–40 min'],
        ['③ 致密化', '恒压', '电压平台保持；按需加入负脉冲；监控槽温', '5–15 min'],
        ['④ 熄弧', '分段降流', '按斜率降流，避免骤停造成膜层开裂', '1–2 min'],
    ]
    content = f'''
<section class="section">
  <div class="container">
    <div class="notice">{icon("target", "ico notice-ico")}<div><strong>重要提示：</strong>下表是常用工艺参考窗口，用于初步评估与参数起点，不是固定配方。不同合金牌号、槽液体系、挂具与搅拌条件都会显著影响结果，正式生产前请用实际工件打样确认。</div></div>
    <div class="section-head"><div class="kicker">PROCESS WINDOW</div><h2>三大材质微弧氧化参数参考</h2></div>
    {T.data_table(['材质', '电流密度', '电压平台', '脉冲频率', '占空比', '正负脉冲比（双极）', '槽液温度', '处理时间', '典型膜厚'], rows, first_col_header=True)}
    <p class="table-note">表中正负脉冲比为双极性配置下的参考区间；单极性机型无负脉冲，可忽略该列。</p>
    <div class="section-head" style="margin-top:46px"><div class="kicker">MULTI-STAGE CURVE</div><h2>推荐的多段工艺曲线思路</h2>
      <p class="section-sub">相比“一步到位”，分段升压与分段降流能明显降低烧蚀与开裂风险，也更容易复现。</p></div>
    {T.data_table(['阶段', '控制方式', '设置思路', '参考时长'], curve, first_col_header=True)}
    <h2 style="font-size:22px;margin:36px 0 12px">通用工艺检查清单</h2>
    {T.checklist(['前处理：除油、酸洗/活化、纯水漂洗到位；', '挂具：接触良好、多点导电、避免尖角正对阴极；', '槽液：液位、温度、电导与成分在控制范围；', '冷却与搅拌：循环正常，工件附近无明显热点；', '电源：软启动启用、保护阈值合理、工艺曲线已核对；', '记录：首件记录电压、电流、槽温与时间，便于复盘。'], cols=2)}
  </div>
</section>
{T.cta('想获得针对您工件的工艺窗口？', '把材质牌号、尺寸与目标膜厚告诉我们，可安排打样并附上推荐的工艺曲线与电源配置。', [('申请免费打样', 'service/sample/', 'primary'), ('查看核心参数解读', 'technology/parameters/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'technology/process-reference/', 'key': 'tech-process', 'nav': 'technology', 'pid': 'P27',
        'title': '微弧氧化工艺参数参考_铝合金/镁合金/钛合金_济南能华机电',
        'desc': '铝合金、镁合金、钛合金微弧氧化工艺参数参考表：电流密度、电压平台、频率、占空比、正负脉冲比、槽液温度、时间与典型膜厚，附多段工艺曲线思路。',
        'keywords': '微弧氧化工艺参数,铝合金微弧氧化参数,镁合金微弧氧化参数,钛合金微弧氧化参数,微弧氧化工艺曲线',
        'banner': {'kicker': 'TECHNOLOGY · PROCESS REFERENCE', 'title': '微弧氧化工艺参数参考', 'sub': '铝、镁、钛三大材质的常用参数窗口与多段工艺曲线思路——用于初步评估，不作为固定配方。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-30.webp', 'assets/img/products/model-100.webp']},
        'crumbs': [('技术与选型', 'technology/'), ('工艺参数参考', None)],
        'content': content, 'schema': [],
        'priority': '0.8', 'changefreq': 'monthly', 'pair': 'en/technology/process-reference/',
    }


# ---------------------------------------------------------------------------
# 选型指南
# ---------------------------------------------------------------------------
def selection_guide_page():
    faq = [
        ('选型一定要留 20%–30% 余量吗？', '建议留。订单面积增长、增加挂数、换更高膜厚或更高电压工艺时，没有余量就只能降载运行；但余量不宜过大，否则长期低负载运行也不经济。'),
        ('电流和功率哪个优先？', '两者都要满足。先用成膜面积 × 电流密度确定最大电流，再用工艺电压 × 峰值电流核算功率，取同时满足的机型并预留余量。'),
        ('为什么同样功率价格差很多？', '除了功率，还要看最大电流、电压范围、是否双极性、频率/占空比范围、控制与通讯、冷却方式、保护与成套服务。建议按配置单逐项对比。'),
        ('你们能帮我算吗？', '可以。把材质、单件尺寸（或图纸）、挂具数量、目标膜厚与节拍发给我们，工程师通常 1 个工作日内给出选型与配置建议。'),
    ]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">这是一份可以直接照着做的微弧氧化电源选型指南。我们把它拆成 5 步：定材质与目标 → 算成膜面积 → 算峰值电流 → 定电压与功率 → 选配置。文末附两个完整算例，您也可以直接用 <a href="{{{{selection/calculator/}}}}">在线计算器</a>。</p>
      <h2>第 1 步：定材质与工艺目标</h2>
      <ul>
        <li><strong>材质</strong>：铝合金、镁合金还是钛合金？具体牌号是什么？</li>
        <li><strong>目标</strong>：膜厚多少微米？主要诉求是耐磨、耐蚀、电绝缘还是外观着色？</li>
        <li><strong>工件结构</strong>：有无深孔、盲孔、尖角、薄壁？这些会影响是否需要双极性。</li>
      </ul>
      <h2>第 2 步：计算成膜面积</h2>
      <p>按“单件有效成膜面积 × 每挂件数 × 同时挂数”计算，单位用平方分米（dm²）：<strong>1 dm² = 0.01 m² = 100 cm²</strong>。只计算需要成膜的表面，挂具接触点与屏蔽部位不计。例：200 mm × 150 mm 铝板双面成膜，单件面积 = 2 ×（2 × 1.5）= 6 dm²。</p>
      <h2>第 3 步：算峰值电流</h2>
      <p>公式：<strong>I = J × S</strong>（A）。参考电流密度：铝合金 8–20 A/dm²、镁合金 5–15 A/dm²、钛合金 8–20 A/dm²。取铝合金一挂 4 dm²、J = 12 A/dm²，则 I = 48 A。</p>
      {T.data_table(['算例', '面积 S', 'J', '峰值电流 I', '工艺电压 U', '功率 P', '×1.25 余量', '建议机型'], [
          ['实验室铝试片', '1.5 dm²', '12 A/dm²', '18 A', '600 V', '10.8 kW', '13.5 kW', 'NHWYDM750-20'],
          ['铝压铸件（1 挂 3 件）', '2.4 dm²', '12 A/dm²', '28.8 A', '650 V', '18.7 kW', '23.4 kW', 'NHWYDM750-30'],
          ['铝散热器（1 挂 2 件）', '4.0 dm²', '12 A/dm²', '48 A', '680 V', '32.6 kW', '40.8 kW', 'NHWYDM750-50'],
          ['镁合金笔电外壳', '8.0 dm²', '10 A/dm²', '80 A', '550 V', '44.0 kW', '55.0 kW', 'NHWYDM750-100'],
      ], first_col_header=True)}
      <h2>第 4 步：定电压平台与功率</h2>
      <p>功率按 <strong>P = U × I ÷ 1000</strong>（kW）估算，再乘 1.2–1.3 的余量系数。注意：型号上的 750V 是最高电压，实际工艺很少全程跑在 750V；正确做法是最大电流与工艺电压下的功率同时满足，并留出余量。</p>
      <h2>第 5 步：选定配置</h2>
      {T.checklist(['输出模式：恒压 / 恒流 / 恒功率齐全；', '脉冲能力：频率 30Hz–3kHz、占空比、正负比 1:1–15:1；', '单极还是双极：复杂件、镁合金、致密化需求选双极；', '冷却方式：风冷 / 风冷+水冷；', '控制与接口：触摸屏 + PLC、曲线存储、RS485；', '保护与联锁：过流、过压、过热、短路、缺水；', '成套范围：槽体、冷却、搅拌、排风、安装培训；', '服务：打样、验收、质保与备件。'], cols=2)}
      <h2>按场景快速定位</h2>
      {T.data_table(['使用场景', '推荐系列', '功率参考', '关键配置'], [
          ['高校课题组 / 研发中心', 'NHWYDM-L 实验室研发型', '20–30kW', '宽范围、曲线存储、数据记录、可选双极'],
          ['常规铝件批量生产', 'NHWYDM 标准生产型', '50–100kW', '恒压/恒流/恒功率、保护完备、RS485'],
          ['大件 / 连续产线', 'NHWYDM-H 大功率产线型', '120–300kW', '风冷+水冷、多段曲线、外部联锁'],
          ['镁合金 / 复杂结构件', 'NHWYDM-B 双极性脉冲型', '20–300kW', '正负独立可调、正负比 1:1–15:1'],
          ['整线新建 / 旧线改造', '成套设备 / 非标定制', '按协议', '槽体、冷却、控制、安装调试一体化'],
      ], first_col_header=True)}
      <h2>常见误区</h2>
      <ul>
        <li>只看功率不看最大电流；</li>
        <li>把挂具和槽液算进成膜面积；</li>
        <li>不留余量，订单稍增就需降载；</li>
        <li>用阳极氧化的经验套微弧氧化，忽视高压保护与电缆压降。</li>
      </ul>
      <h2>常见问题</h2>
      {T.faq_list(faq, open_first=True)}
      <div style="display:flex;gap:12px;flex-wrap:wrap;margin:26px 0">
        <a class="btn btn-primary" href="{{{{selection/calculator/}}}}">打开在线选型计算器</a>
        <a class="btn btn-ghost" href="{{{{products/compare/}}}}">查看四款标准机型对比</a>
        <a class="btn btn-ghost" href="{{{{inquiry/}}}}">让工程师帮我算</a>
      </div>
    </div>
  </div>
</section>'''
    howto = {
        '@context': 'https://schema.org', '@type': 'HowTo', 'name': '微弧氧化电源选型 5 步法',
        'description': '从工件面积到功率配置的微弧氧化电源选型方法。',
        'step': [
            {'@type': 'HowToStep', 'position': 1, 'name': '确定材质与工艺目标', 'text': '明确铝合金、镁合金或钛合金牌号、目标膜厚、性能诉求与工件结构。'},
            {'@type': 'HowToStep', 'position': 2, 'name': '计算成膜面积', 'text': '单件有效成膜面积 × 每挂件数 × 同时挂数，单位换算为 dm²。'},
            {'@type': 'HowToStep', 'position': 3, 'name': '确定峰值电流', 'text': '峰值电流 I = 电流密度 J × 成膜面积 S。'},
            {'@type': 'HowToStep', 'position': 4, 'name': '确定电压平台与功率', 'text': '功率 P = U × I ÷ 1000，再乘以 1.2–1.3 的余量系数。'},
            {'@type': 'HowToStep', 'position': 5, 'name': '选定配置', 'text': '确认单极/双极、冷却、控制、保护、通讯与成套范围。'},
        ],
    }
    return {
        'lang': 'zh', 'rel': 'selection/guide/', 'key': 'selection-guide', 'nav': 'technology', 'pid': 'P28',
        'title': '微弧氧化电源选型指南_从工件面积到功率配置的 5 步法_能华机电',
        'desc': '微弧氧化电源选型指南：5 步确定材质、成膜面积、峰值电流、电压功率与配置，附算例、场景推荐表与常见误区。配套在线选型计算器与工程师免费复核。',
        'keywords': '微弧氧化电源选型,微弧氧化电源怎么选,微弧氧化电源功率,微弧氧化选型指南',
        'banner': {'kicker': 'SELECTION GUIDE', 'title': '微弧氧化电源选型指南', 'sub': '5 步法：定材质与目标 → 算面积 → 算电流 → 定电压与功率 → 选配置。附完整算例。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/high-power.webp']},
        'crumbs': [('技术与选型', 'technology/'), ('选型指南', None)],
        'content': content, 'schema': [T.faq_schema(faq), howto],
        'priority': '0.9', 'changefreq': 'monthly', 'pair': 'en/selection/guide/',
    }


# ---------------------------------------------------------------------------
# 在线选型计算器
# ---------------------------------------------------------------------------
def calculator_page():
    faq = [
        ('计算器里的“建议选型功率”是什么？', '它是工艺估算功率乘以 1.25（预留 25% 余量）后的结果，用于帮你判断落在哪个功率段；最终选型还需同时核对最大电流与电压平台。'),
        ('我不知道电流密度该填多少？', '可先用参考值：铝合金 12 A/dm²、镁合金 10 A/dm²、钛合金 12 A/dm²；正式工艺请通过打样确认。'),
        ('面积怎么从图纸换算成 dm²？', '1 m² = 100 dm²，1 dm² = 0.01 m² = 100 cm²。例如 200 mm × 150 mm 双面 = 600 cm² = 6 dm²。'),
        ('为什么推荐结果和工程师给的不一样？', '计算器只按面积、电流密度与电压估算，没有考虑挂具遮挡、槽液温度、连续运行、电缆压降与未来扩产；工程师会结合这些因素复核。'),
    ]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px;margin-bottom:24px">
      <p class="page-lead">输入<strong>单挂成膜总面积</strong>、<strong>电流密度</strong>与<strong>工艺电压</strong>，立即得到峰值电流、工艺估算功率、含余量的建议功率与推荐机型。计算器默认按 25% 余量估算，结果仅作初步选型参考。</p>
    </div>
    <div class="calc-card" id="maoCalc">
      <div class="calc-grid">
        <div>
          <div class="form-grid" style="grid-template-columns:1fr">
            <div class="form-field">
              <label for="calcArea">单挂成膜总面积 S（dm²）<span class="req">*</span></label>
              <input id="calcArea" type="number" min="0.05" step="0.05" value="1.5" inputmode="decimal">
              <span class="form-hint">1 dm² = 0.01 m² = 100 cm²；按单挂所有工件需要成膜的有效表面积之和填写。</span>
            </div>
            <div class="form-field">
              <label for="calcJ">电流密度 J（A/dm²）<span class="req">*</span></label>
              <input id="calcJ" type="number" min="1" step="0.5" value="12" inputmode="decimal">
              <span class="form-hint">参考：铝合金 8–20、镁合金 5–15、钛合金 8–20 A/dm²；起弧建议取偏低值。</span>
            </div>
            <div class="form-field">
              <label for="calcV">工艺电压 U（V）<span class="req">*</span></label>
              <input id="calcV" type="number" min="100" max="750" step="10" value="600" inputmode="decimal">
              <span class="form-hint">常用 450–700 V；若工艺常跑高压段，建议取上限附近。</span>
            </div>
            <div class="form-hint">估算公式：I = J × S；P = U × I ÷ 1000；建议选型功率 = P × 1.25。</div>
          </div>
        </div>
        <div class="calc-result" aria-live="polite">
          <h3>初步估算结果</h3>
          <div class="cr-row"><span>预计峰值电流 I</span><b id="calcCurrent">—</b></div>
          <div class="cr-row"><span>工艺估算功率 P</span><b id="calcPower">—</b></div>
          <div class="cr-row"><span>建议选型功率（含 25% 余量）</span><b id="calcRecPower">—</b></div>
          <div class="cr-rec">推荐参考：<b id="calcModel">—</b></div>
          <p class="cr-note" id="calcHint">—</p>
          <a class="btn btn-white btn-sm" href="{{{{inquiry/}}}}">把工况发给工程师复核</a>
        </div>
      </div>
    </div>
    <div class="notice" style="margin-top:22px">{icon("target", "ico notice-ico")}<div><strong>使用说明：</strong>以上为初步估算，不构成对特定工件工艺结果的承诺。实际选型需同时核对最大电流、额定功率、工艺电压平台、冷却方式与未来扩产余量，建议由我们能华机电工程师结合工件图纸与节拍复核。</div></div>
    <div class="section-head" style="margin-top:42px"><div class="kicker">REFERENCE</div><h2>常用电流密度参考</h2></div>
    {T.data_table(['材质', '电流密度参考（A/dm²）', '工艺电压平台参考', '起弧建议'], [
        ['铝合金', '8–20', '450–700 V', '8–12 A/dm² 起步'],
        ['镁合金', '5–15', '350–600 V', '5–8 A/dm² 起步，分段升压'],
        ['钛合金', '8–20', '450–700 V', '8–12 A/dm² 起步'],
    ], first_col_header=True)}
    <p class="table-note">参考值来源于常规微弧氧化工艺经验，实际需按合金牌号、槽液体系与工件结构通过打样确认。</p>
    <h2 style="font-size:22px;margin:34px 0 12px">为什么计算器不能替代工程师？</h2>
    <ul class="feature-list">
      <li>{icon("check-simple", "ico ico-sm")}<span><strong>最大电流与功率要同时满足：</strong>计算器按建议功率推荐机型，但最大电流（20/30/50/100A）也要覆盖峰值电流。</span></li>
      <li>{icon("check-simple", "ico ico-sm")}<span><strong>挂具与有效面积：</strong>挂具遮挡、屏蔽与装夹会让实际有效面积低于理论值。</span></li>
      <li>{icon("check-simple", "ico ico-sm")}<span><strong>连续运行与冷却：</strong>高温车间、连续生产与槽液温升会要求更大的散热与冷却配置。</span></li>
    </ul>
    <h2 style="font-size:22px;margin:34px 0 12px">常见问题</h2>
    {T.faq_list(faq, open_first=True)}
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'selection/calculator/', 'key': 'selection-calculator', 'nav': 'technology', 'pid': 'P29',
        'title': '微弧氧化电源在线选型计算器_功率与型号估算_济南能华机电',
        'desc': '微弧氧化电源在线计算器：输入成膜面积、电流密度与工艺电压，立即估算峰值电流、功率与推荐机型（NHWYDM750-20/30/50/100），附常用参数参考。',
        'keywords': '微弧氧化电源计算器,微弧氧化电源功率计算,微弧氧化电源选型,微弧氧化电流密度',
        'banner': {'kicker': 'ONLINE CALCULATOR', 'title': '微弧氧化电源在线选型计算器', 'sub': '输入面积、电流密度与电压，3 秒估算峰值电流、功率与推荐机型。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-50.webp']},
        'crumbs': [('技术与选型', 'technology/'), ('在线计算器', None)],
        'content': content, 'schema': [T.faq_schema(faq)],
        'priority': '0.85', 'changefreq': 'monthly', 'pair': 'en/selection/calculator/',
    }


# ---------------------------------------------------------------------------
# 价格与配置说明
# ---------------------------------------------------------------------------
def pricing_page():
    faq = [
        ('为什么不直接标价格？', '因为微弧氧化电源的价格高度依赖配置：功率、双极性、冷却、控制与成套范围不同，价格差异很大。标一个“起”价容易误导，我们更愿意按您的工况给出可比较的分项报价。'),
        ('报价多久能出来？', '提供工件材质、尺寸/面积、挂具数量、节拍与现场条件后，通常 1 个工作日内给出配置建议与分项报价；复杂成套项目需现场或线上沟通后确认。'),
        ('可以先打样再决定买哪款吗？', '可以。建议先寄 2–3 件典型工件做免费打样，确认工艺可行与膜层效果后，再根据结果选择功率与配置。'),
    ]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">微弧氧化电源没有统一的“一口价”：同样叫 50kW，单极性还是双极性、风冷还是水冷、是否含槽体与控制、质保与培训范围不同，价格可能相差一倍。我们不去制造“低价幻觉”，而是把影响价格的 8 个因素讲清楚，让您拿到报价单后知道该比较什么。</p>
      <h2>影响报价的 8 个配置因素</h2>
      {T.data_table(['序号', '因素', '为什么影响价格', '询价时要说清'], [
          ['1', '功率等级', '功率器件、变压器、散热与机柜尺寸随功率上升', '工件面积、电流密度、电压平台'],
          ['2', '电压 / 电流范围', '750V/250V 双向宽范围比单一电压段成本高', '最高正向/反向电压、最大电流'],
          ['3', '单极性 / 双极性', '双极性需正负独立可调的功率单元与控制', '是否要负脉冲、正负比范围'],
          ['4', '脉冲能力', '频率上限、占空比范围、最小脉宽影响器件选型', '频率范围、占空比、常用工艺'],
          ['5', '控制与通讯', '触摸屏、PLC、工艺曲线、数据记录、RS485/总线', '是否接上位机/MES，要不要导出数据'],
          ['6', '冷却方式', '风冷结构简单；风冷+水冷需换热与控制，成本更高', '现场环境、槽液温度、连续运行时长'],
          ['7', '保护与安全', '过流、过压、过热、短路、缺水、急停与联锁', '现场配电与安全规范'],
          ['8', '成套与服务', '槽体、冷却、搅拌、排风、安装调试、培训、质保与备件', '交钥匙范围与售后服务要求'],
      ], first_col_header=True)}
      <h2>三类常见配置范围</h2>
      {T.data_table(['配置类型', '典型范围', '适合场景', '询价重点'], [
          ['实验室 / 小批量', 'NHWYDM750-20 / -30 标准机；可选双极与数据记录', '高校、研究所、企业研发中心', '参数范围、曲线存储、数据记录、打样'],
          ['标准生产型', 'NHWYDM750-50 / -100 + 冷却与槽体配套', '常规铝、镁、钛合金批量生产', '节拍、连续运行、保护、安装培训'],
          ['双极性 / 大功率 / 成套', 'NHWYDM-B 20–300kW、NHWYDM-H 120–300kW、交钥匙', '复杂件、镁合金、大批量产线、新建产线', '负脉冲配置、冷却条件、联锁、验收标准'],
      ], first_col_header=True)}
      <h2>拿到报价单后，重点核对什么</h2>
      <ul>
        <li><strong>参数表：</strong>最大电流、电压上限、频率/占空比范围是否满足工艺；</li>
        <li><strong>配置清单：</strong>功率模块、变压器、风机/水泵、控制器、线缆与保护器件是否写明；</li>
        <li><strong>验收标准：</strong>出厂测试项目、带料试机、质保起算与响应方式；</li>
        <li><strong>成套边界：</strong>电源、槽体、冷却、排风、安装调试、培训与运费由谁负责，避免后期增项。</li>
      </ul>
      <h2>询价前准备这 6 项，报价更准</h2>
      {T.checklist(['基材与牌号（铝合金 / 镁合金 / 钛合金）', '单件尺寸与成膜面积（dm²）', '目标膜厚、性能与外观要求', '单挂件数、节拍或日产能', '现场电源条件（380V/220V、配电容量）', '是否需要双极性、成套设备与上门安装'], cols=2)}
      <div style="display:flex;gap:12px;flex-wrap:wrap;margin:24px 0">
        <a class="btn btn-primary" href="{{{{inquiry/}}}}">获取分项报价</a>
        <a class="btn btn-ghost" href="{{{{selection/calculator/}}}}">先估算所需机型</a>
        <a class="btn btn-ghost" href="{{{{service/sample/}}}}">申请免费打样</a>
      </div>
      <h2>常见问题</h2>
      {T.faq_list(faq, open_first=True)}
    </div>
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'selection/pricing/', 'key': 'selection-pricing', 'nav': 'technology', 'pid': 'P30',
        'title': '微弧氧化电源多少钱一套_价格与配置说明_济南能华机电',
        'desc': '微弧氧化电源价格说明：影响报价的 8 个配置因素、三类常见配置范围、报价单核对要点与询价所需资料。不报“一口价”，按工况提供分项报价。',
        'keywords': '微弧氧化电源多少钱,微弧氧化电源价格,微弧氧化电源报价,微弧氧化成套设备价格',
        'banner': {'kicker': 'PRICING & CONFIGURATION', 'title': '价格与配置说明', 'sub': '不报“一口价”，把 8 个影响价格的因素和报价单核对要点讲清楚。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/turnkey.webp']},
        'crumbs': [('技术与选型', 'technology/'), ('价格与配置说明', None)],
        'content': content, 'schema': [T.faq_schema(faq)],
        'priority': '0.8', 'changefreq': 'monthly', 'pair': 'en/selection/pricing/',
    }


# ---------------------------------------------------------------------------
# FAQ
# ---------------------------------------------------------------------------
FAQ_ITEMS = [
    # 选型与功率
    ('微弧氧化电源功率怎么选？', '按“成膜面积 × 电流密度 = 峰值电流；工艺电压 × 峰值电流 = 功率”估算，再预留 20%–30% 余量。也可以使用官网的在线选型计算器初步估算，或让工程师按工件图纸复核。'),
    ('20kW、30kW、50kW、100kW 怎么选？', '按 10 A/dm²、650V、预留 20% 余量估算，四款机型分别适合约 1.5、2.5、4.0、8.0 dm² 以内的单挂面积。实际要结合材质、膜厚目标与电流密度确定。'),
    ('实验室微弧氧化电源用多大功率？', '常规试片 0.5–2 dm²，20kW（0–20A）可覆盖约 1.5 dm² 以内；如果一挂多片或想留扩展余量，建议直接选 30kW。'),
    ('选双极性还是单极性？', '常规简单铝件、工艺稳定单一，可先用单极性标准机型控制预算；复杂结构件、镁合金、钛合金、对致密性与一致性要求高，建议选双极性并做对比打样。'),
    ('可以按工件帮我算选型吗？', '可以。请提供材质牌号、单件尺寸或图纸、挂具数量、目标膜厚与节拍，工程师通常 1 个工作日内给出配置建议。'),
    # 技术与工艺
    ('微弧氧化和阳极氧化有什么区别？', '微弧氧化工作电压约 350–750V，是阳极氧化的几十倍，膜层为原位生长的陶瓷层，硬度、耐蚀与绝缘更好，还能处理镁合金、钛合金；普通阳极氧化颜色更丰富、成本更低。'),
    ('为什么微弧氧化电源需要 0–750V 宽范围？', '微弧氧化起弧与生长过程槽压不断升高，不同材质与膜厚目标所需电压也不同；宽范围输出可留足电压余量，避免“电压到顶”导致工艺受限。'),
    ('频率、占空比、正负脉冲比怎么调？', '先固定常用频率与占空比，观察火花与膜层；再小步调整。频率升高组织更细密但效率下降；占空比提高会增加平均功率与温升；负脉冲占比增加有利致密化与抑烧蚀，但可能降低速率。'),
    ('恒压、恒流、恒功率三种模式怎么用？', '起弧阶段用恒流限幅避免电流冲击；膜层稳定生长后可用恒压或恒流；当功率接近额定上限时由恒功率接管，防止过载。'),
    ('镁合金起弧难、易烧蚀怎么办？', '从 5–8 A/dm² 低电流起步、软启动 1s、分段升压；控制槽液温度在 15–30℃；必要时使用双极性负脉冲（正负比 1:1–3:1）抑制尖角烧蚀。'),
    ('微弧氧化膜层不均匀、局部烧蚀怎么排查？', '先核对电源输出电流与显示是否一致，再查输出电缆、挂具接触电阻与工件间距；随后核对电流密度、频率/占空比与槽温；最后查看保护与历史曲线。具体可参考技术文章《先从电源排查这 5 点》。'),
    ('微弧氧化可以处理哪些材质？', '最常见的是铝合金、镁合金与钛合金；锆、钽、铌等阀金属也可评估。不同材质的工艺窗口差异大，建议先寄样打样。'),
    # 价格与交付
    ('微弧氧化电源多少钱一套？', '价格取决于功率、电压/电流范围、单/双极性、控制与通讯、冷却方式、保护配置、成套范围与服务等 8 个因素。提供工况后，我们会在 1 个工作日内给出配置建议与分项报价。'),
    ('报价包含哪些内容？', '标准报价通常含电源主机、随机文件与出厂检验；槽体、冷却、电缆、安装调试、培训、运费与备件是否包含，以配置清单与技术协议为准。'),
    ('交期一般多久？', '标准机型与非标定制的交期不同，取决于功率、配置与器件货期；我们会在技术协议中明确图纸评审、出厂测试与发货节点。'),
    ('可以先免费打样吗？', '可以。寄送 2–3 件典型工件，我们按材质与目标安排打样并反馈膜层情况与推荐配置；具体寄样要求请查看“免费打样”页面或联系销售。'),
    ('支持出口与英文沟通吗？', '支持英文资料与英文沟通，官网设有英文版；出口目的地所需的电压、频率、标识与合规文件可在询价时说明，我们按项目评估。'),
    # 售后与使用
    ('整机质保多久？', '标准机型整机质保 12 个月（非人为损坏，具体以合同约定为准）；质保期内提供远程技术支持与必要的现场服务。'),
    ('安装调试和培训由你们负责吗？', '可以选择远程指导，也可以选择现场安装调试与操作培训；范围与费用在合同中明确。成套设备通常包含安装调试与培训。'),
    ('日常使用需要注意什么？', '保持进风/冷却水畅通、定期清洁滤网、检查输出电缆与挂具接触、关注槽液温度与液位；长期停机后重新启用前建议做绝缘检查。详见资料下载中的点检表。'),
    ('设备出现报警怎么办？', '先记录报警代码与运行曲线，检查急停、进风/冷却水、输出端是否短路或接触不良；无法排除时请勿自行拆机，致电 0531-68684888 或添加微信 187 6644 6695，我们会远程判断并安排处理。'),
]


def faq_page():
    groups = [
        ('选型与功率', FAQ_ITEMS[0:5]),
        ('技术与工艺', FAQ_ITEMS[5:12]),
        ('价格与交付', FAQ_ITEMS[12:17]),
        ('售后与使用', FAQ_ITEMS[17:21]),
    ]
    anchors = ''.join(f'<a href="#faq-{i+1}">{name}</a>' for i, (name, _) in enumerate(groups))
    blocks = ''
    for i, (name, items) in enumerate(groups):
        blocks += f'<h2 id="faq-{i+1}" style="font-size:24px;margin:38px 0 16px;padding-left:14px;border-left:4px solid var(--blue);scroll-margin-top:110px">{name}</h2>' + T.faq_list(items, open_first=(i == 0))
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">关于微弧氧化电源的选型、工艺、价格、交付与售后，这里汇总了客户最常问的 {len(FAQ_ITEMS)} 个问题。没找到答案？欢迎致电 0531-68684888 或添加微信 187 6644 6695。</p>
      <div class="anchor-nav">{anchors}</div>
      {blocks}
      <div class="product-strip">
        <div class="ps-copy"><h3>还有其他问题？</h3><p>直接联系我们的工艺顾问，或把工件资料发过来，我们会在 1 个工作日内给出答复与配置建议。</p><a class="btn btn-primary" href="{{{{inquiry/}}}}">在线留言</a> <a class="btn btn-ghost" href="{{{{contact/}}}}">联系方式</a></div>
        <div class="ps-imgs"><img src="{{{{assets/img/products/lab.webp}}}}" alt="" loading="lazy"><img src="{{{{assets/img/products/model-50.webp}}}}" alt="" loading="lazy"></div>
      </div>
    </div>
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'faq/', 'key': 'faq', 'nav': 'service', 'pid': 'P35',
        'title': '微弧氧化电源常见问题 FAQ（21 问）_选型/工艺/价格/售后_能华机电',
        'desc': '微弧氧化电源常见问题解答：功率与选型、双极性与单极性、参数调整、镁合金烧蚀、价格因素、交期、质保与日常维护等 21 个高频问题。',
        'keywords': '微弧氧化电源常见问题,微弧氧化电源FAQ,微弧氧化电源怎么选,微弧氧化电源价格,微弧氧化故障',
        'banner': {'kicker': 'FAQ', 'title': '常见问题解答', 'sub': '选型、工艺、价格、交付与售后——21 个客户最常问的问题，一次说清楚。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/production.webp']},
        'crumbs': [('服务与支持', 'service/'), ('常见问题 FAQ', None)],
        'content': content, 'schema': [T.faq_schema(FAQ_ITEMS)],
        'priority': '0.85', 'changefreq': 'monthly', 'pair': 'en/faq/',
    }


def all_pages():
    return [tech_hub(), principle_page(), parameters_page(), bipolar_compare_page(), anodizing_compare_page(),
            process_reference_page(), selection_guide_page(), calculator_page(), pricing_page(), faq_page()]