# -*- coding: utf-8 -*-
"""服务与支持：总览、免费打样、交付验收、安装培训、售后备件、资料下载、视频中心。"""
import site_core as C
import templates as T
from icons import icon


def service_hub():
    cards = [
        ('flask', '免费打样', '寄 2–3 件典型工件，评估膜层效果并给出电源配置与工艺曲线建议。', 'service/sample/'),
        ('doc', '交付与验收', '出厂测试（FAT）、现场验收（SAT）与随机资料，按清单逐项确认。', 'service/acceptance/'),
        ('wrench', '安装调试与培训', '场地条件、安装步骤、带料试机与操作培训，交付即可上手。', 'service/installation/'),
        ('headset', '售后与备件', '质保、响应机制、常见报警自查与常用备件清单。', 'service/support/'),
        ('download', '资料下载', '产品样本、选型与工艺参数手册、验收与点检清单（PDF）。', 'downloads/'),
        ('chat', '常见问题 FAQ', '选型、工艺、价格、交付与售后的 21 个高频问题。', 'faq/'),
    ]
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">买电源只是开始。从寄样评估、选型配置，到安装调试、培训和长期售后，能华机电希望用一套透明、可核对的流程，让微弧氧化产线真正稳定跑起来。</p>
    <div class="section-head" style="margin-top:34px"><div class="kicker">SERVICE & SUPPORT</div><h2>全周期服务</h2></div>
    {T.cards_grid([T.icon_card(i, t, d, r, '查看详情') for i, t, d, r in cards], 3)}
    <div class="stat-row">
      <div class="stat-box"><b>1 个工作日</b><span>选型与报价响应</span></div>
      <div class="stat-box"><b>3–7 天</b><span>常规打样周期（视工艺）</span></div>
      <div class="stat-box"><b>12 个月</b><span>标准机型整机质保*</span></div>
      <div class="stat-box"><b>2 小时</b><span>工作时间响应*</span></div>
    </div>
    <p class="table-note">* 质保与响应时效以合同约定为准；打样周期视样品与膜厚要求而定。</p>
  </div>
</section>
{T.cta('不确定从哪一步开始？', '先寄样打样，或直接与工程师沟通工件与产能，我们会告诉你下一步该做什么。', [('申请免费打样', 'service/sample/', 'primary'), ('联系工程师', 'contact/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'service/', 'key': 'service', 'nav': 'service',
        'title': '服务与支持_免费打样/交付验收/安装培训/售后备件_济南能华机电',
        'desc': '能华机电微弧氧化电源服务与支持：免费打样、交付与验收、安装调试培训、售后与备件、资料下载及常见问题，全周期服务让产线稳定落地。',
        'keywords': '微弧氧化电源服务,微弧氧化免费打样,微弧氧化电源安装,微弧氧化电源售后',
        'banner': {'kicker': 'SERVICE & SUPPORT', 'title': '服务与支持', 'sub': '从一块样件到一条产线：免费打样、交付验收、安装培训与长期售后。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/production.webp', 'assets/img/products/lab.webp']},
        'crumbs': [('服务与支持', None)],
        'content': content, 'schema': [], 'priority': '0.85', 'changefreq': 'monthly', 'pair': 'en/service/',
    }


def sample_page():
    faq = [
        ('打样免费吗？', '常规样品的打样与基础检测免费；如需第三方检测或特殊槽液体系，会提前与您沟通可能产生的费用。'),
        ('打样需要多长时间？', '收到样品并确认需求后，一般 3–7 个工作日给出结果，具体取决于材质、膜厚目标与排队情况。'),
        ('打样报告包含哪些内容？', '包含样品信息、前处理与工艺曲线、外观与膜厚记录（视条件）、烧蚀/色差情况、推荐的电源机型与配置建议。'),
        ('打样结果可以直接放大到产线吗？', '可以作为重要起点，但产线的槽体、挂具、搅拌与节拍不同，建议用同批工件做一次产线试机并微调参数；我们的工程师会协助放大。'),
    ]
    content = f'''
<section class="section">
  <div class="container">
    <div class="two-col">
      <div class="prose">
        <p class="page-lead">微弧氧化能不能做、做到什么效果，最可靠的办法不是看参数表，而是<strong>用您的工件实际打样</strong>。我们提供免费打样与工艺评估，帮您在采购前把风险降到最低。</p>
        <h2>您会得到什么</h2>
        {T.checklist(['样品的外观、膜厚与烧蚀情况记录；', '一份可落地的工艺曲线与参数起点；', '匹配材质与面积的电源型号、功率与配置建议；', '后续放大到产线的注意事项清单；', '样品可寄回（运费到付）或按约定处理。'], cols=1)}
        <h2>打样流程</h2>
        {T.steps([
            ('联系确认', '告知材质牌号、尺寸、目标膜厚/性能与数量，我们确认可行性并安排收样。'),
            ('寄送样品', '常规建议寄 2–3 件典型工件或试片；超大件、危险品或特殊结构请先联系确认。'),
            ('前处理与打样', '按材质进行除油、活化，并设计分段工艺曲线进行微弧氧化。'),
            ('检测与记录', '记录外观、膜厚（视条件）、烧蚀与色差情况，必要时建议第三方检测。'),
            ('输出报告', '反馈打样结果、问题分析与推荐的电源配置与工艺曲线。'),
        ])}
        <h2>寄样前请告诉我们</h2>
        {T.data_table(['信息项', '示例'], [
            ['材质与牌号', '6063 铝合金型材 / AZ91D 镁合金压铸件 / TC4 钛合金'],
            ['尺寸与成膜面积', '200 × 80 × 30 mm，单件成膜面积约 2.4 dm²'],
            ['目标要求', '膜厚 20–30 μm，中性盐雾 96h 以上，颜色灰白'],
            ['前处理与现状', '是否已除油/喷砂，表面是否有氧化皮或涂装'],
            ['其他', '是否有精密配合面需要遮蔽，样品数量与寄回地址'],
        ], first_col_header=True)}
        {T.notice('打样属于工艺验证，不能替代量产条件下的最终确认；涉及医疗器械等受监管用途时，客户需自行完成相应法规与注册验证。', 'warn')}
      </div>
      <aside class="side-card blue">
        <h3>申请免费打样</h3>
        <p>电话：<a href="tel:{C.TEL}">{C.TEL}</a><br>手机/微信：<a href="tel:{C.MOBILE}">{C.MOBILE_DISPLAY_ZH}</a></p>
        <div class="aside-contact">
          <img src="{{{{assets/img/wechat-qr.png}}}}" alt="能华机电客服微信二维码" width="88" height="91" loading="lazy">
          <span>扫码加微信<br><b>{C.MOBILE_DISPLAY_ZH}</b>发工件照片与需求</span>
        </div>
        <div style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
          <a class="btn btn-white btn-sm" href="{{{{inquiry/}}}}">在线登记打样</a>
        </div>
      </aside>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">FAQ</div><h2>打样常见问题</h2></div>
    {T.faq_list(faq, open_first=True)}
  </div>
</section>
{T.cta('先验证工艺，再决定设备', '寄 2–3 件典型工件，用真实膜层结果反推电源功率与配置，比任何参数表都可靠。', [('在线申请打样', 'inquiry/', 'primary'), ('查看选型指南', 'selection/guide/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'service/sample/', 'key': 'service-sample', 'nav': 'service', 'pid': 'P31',
        'title': '免费打样_微弧氧化工艺评估与电源选型_济南能华机电',
        'desc': '微弧氧化免费打样：寄 2–3 件典型工件，评估膜层外观、膜厚与烧蚀情况，输出工艺曲线与电源配置建议，一般 3–7 个工作日反馈。',
        'keywords': '微弧氧化打样,微弧氧化免费打样,微弧氧化工艺评估,微弧氧化试样',
        'banner': {'kicker': 'FREE SAMPLING', 'title': '免费打样与工艺评估', 'sub': '寄 2–3 件典型工件，用实际膜层结果验证工艺，再决定电源配置。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/lab.webp']},
        'crumbs': [('服务与支持', 'service/'), ('免费打样', None)],
        'content': content, 'schema': [T.faq_schema(faq)],
        'priority': '0.9', 'changefreq': 'monthly', 'pair': 'en/service/sample/',
    }


def acceptance_page():
    fat = [
        ['外观与结构检查', '机柜、面板、标识、接线、紧固件、随机附件', '目视 + 清单核对'],
        ['绝缘与耐压', '主回路对地绝缘电阻、工频耐压', '按出厂检验规程'],
        ['空载输出电压', '正向 0–750V、反向 0–250V 调节范围', '电压表 / 示波器'],
        ['恒流 / 恒压精度', '设定值与实测值偏差 ≤1%', '假负载或水阻负载'],
        ['保护动作', '过流、过压、过热、短路等模拟动作', '逐项触发确认'],
        ['连续带载 / 老化', '按额定负载连续运行，观察温升与稳定性', '按协议约定时长'],
        ['通讯与联锁', 'RS485 通讯、外部启停/联锁信号', '按通讯协议点表'],
    ]
    docs = ['产品合格证', '操作使用说明书', '电气原理图 / 接线图', '出厂检验报告', '装箱单', '关键器件清单或合格证明', '备件清单（如包含）', '安装与点检建议']
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">一台微弧氧化电源要在高压大电流下连续运行多年，交付前的测试与验收必须“看得见、对得上、留得下”。我们建议把以下项目写入技术协议，作为双方共同遵守的验收依据。</p>
      <h2>一、出厂测试（FAT）</h2>
      {T.data_table(['测试项目', '内容', '方式'], fat, first_col_header=True)}
      <p class="table-note">具体测试项目、负载条件与时长以技术协议约定为准；重要项目可邀请客户到厂见证。</p>
      <h2>二、现场验收（SAT）</h2>
      {T.checklist(['现场安装条件核对：进线容量、接地、通风、冷却水与排水；', '空载启动、软启动时间（约 1s）与急停功能确认；', '带负载（或带料）试机：电压、电流调节平稳，无异常报警；', '保护联锁：槽液温控、缺水、急停等外部信号逐项验证；', '与上位机/PLC 的通讯与点表核对（如包含）；', '操作与日常点检培训完成，双方签署验收记录。'], cols=1)}
      <h2>三、随机资料</h2>
      {T.checklist(docs, cols=2)}
      <h2>四、验收流程</h2>
      {T.steps([
          ('出厂前测试', '按协议完成 FAT 并出具出厂检验报告，可邀请客户见证。'),
          ('发货与到货', '按合同包装运输，到货后双方检查外观与装箱单。'),
          ('安装与调试', '就位、接线、联锁确认，完成空载与带载调试。'),
          ('带料试机', '使用实际工件试机，记录电压、电流、槽温与膜层情况。'),
          ('签署验收', '按协议标准确认合格，进入质保期与售后支持。'),
      ])}
    </div>
  </div>
</section>
{T.cta('需要一份可写进合同的验收清单？', '把验收项目、测试条件与交付文件逐条写进技术协议，避免“到货再说”。', [('下载验收与点检清单 PDF', 'assets/files/MAO-acceptance-checklist.pdf', 'primary'), ('联系工程师', 'contact/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'service/acceptance/', 'key': 'service-acceptance', 'nav': 'service', 'pid': 'P32',
        'title': '微弧氧化电源交付与验收_出厂测试FAT/现场验收SAT_能华机电',
        'desc': '微弧氧化电源交付与验收：出厂测试（FAT）项目、现场验收（SAT）清单、随机资料与验收流程，帮您把验收标准写进技术协议。',
        'keywords': '微弧氧化电源验收,微弧氧化电源出厂测试,微弧氧化电源FAT,微弧氧化电源交付',
        'banner': {'kicker': 'ACCEPTANCE & DELIVERY', 'title': '交付与验收', 'sub': '出厂测试（FAT）、现场验收（SAT）与随机资料——把验收标准写进协议，交付才心里有底。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/high-power.webp']},
        'crumbs': [('服务与支持', 'service/'), ('交付与验收', None)],
        'content': content, 'schema': [],
        'priority': '0.8', 'changefreq': 'monthly', 'pair': 'en/service/acceptance/',
    }


def installation_page():
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">微弧氧化电源的安装并不复杂，但场地、配电、接地、通风与冷却水是“一次做对”的关键。下面的清单用于安装前自检；需要现场服务时，我们的工程师会提前与您确认条件。</p>
      <h2>一、安装前场地条件自检</h2>
      {T.checklist(['环境温度 0–40℃，通风良好，无腐蚀性气体与导电粉尘；', '电源周围预留散热与检修空间（建议按机柜尺寸四周预留 ≥600mm）；', '三相 380V 进线，容量按电气图确认；独立开关与可靠接地；', '输出电缆按距离与电流选型，连接端子清洁、紧固；', '水冷机型：进水温度、压力、流量与水质符合协议要求，接口无渗漏；', '槽体：液位、溢流、排液与搅拌正常，槽液温度控制与循环已调试；', '排风系统按环保要求开启，现场配备消防与应急冲洗设施。'], cols=1)}
      <h2>二、安装与接线步骤</h2>
      {T.steps([
          ('开箱检查', '对照装箱单检查主机、附件与随机文件，确认运输无损伤。'),
          ('就位固定', '按布局图将机柜就位、调平，必要时固定到地面或底座。'),
          ('电气连接', '按电气图连接进线、输出电缆、接地与外部联锁信号；由持证电工操作。'),
          ('冷却与管路', '水冷机型连接进出水管并试压；检查风机转向与滤网。'),
          ('上电前检查', '复测绝缘、相序与急停；确认输出端无短路。'),
          ('空载试机', '上电检查触摸屏、参数与保护；空载测试电压调节与软启动。'),
      ])}
      <h2>三、调试与培训</h2>
      <p>调试遵循“空载 → 带载（假负载/水阻）→ 带料试机”的顺序：先确认电源输出与保护正常，再连接槽体与工件，用实际工件验证工艺曲线。培训内容包括：</p>
      {T.checklist(['开机、关机与急停操作；', '工艺曲线调用、参数修改与权限管理；', '日常点检（滤网、风机、冷却水、电缆与挂具）；', '常见报警识别与初步处理；', '安全规范（高压、电解液、氢气通风）。'], cols=2)}
      {T.notice('安装、接线与调试必须由具备资质的电气人员执行；未经授权的拆机可能影响质保。需要现场安装调试与培训时，请在合同或询价中明确。', 'warn')}
    </div>
  </div>
</section>
{T.cta('需要上门安装调试与培训？', '我们可以提供现场服务或远程指导；成套设备通常包含安装调试与操作培训。', [('咨询安装服务', 'inquiry/', 'primary'), ('拨打 0531-68684888', 'tel:0531-68684888', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'service/installation/', 'key': 'service-installation', 'nav': 'service', 'pid': 'P33',
        'title': '微弧氧化电源安装调试与培训_场地条件与接线步骤_能华机电',
        'desc': '微弧氧化电源安装调试与培训：场地条件自检清单、安装接线步骤、空载到带料调试流程与操作培训内容，帮助产线安全快速投产。',
        'keywords': '微弧氧化电源安装,微弧氧化电源调试,微弧氧化电源培训,微弧氧化电源接线',
        'banner': {'kicker': 'INSTALLATION & TRAINING', 'title': '安装调试与培训', 'sub': '场地自检、接线步骤、带料试机与操作培训——一次把投产做对。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/custom.webp']},
        'crumbs': [('服务与支持', 'service/'), ('安装调试与培训', None)],
        'content': content, 'schema': [T.faq_schema([
            ('安装必须由你们上门吗？', '不一定。具备资质的电气人员可按随机电气图与安装手册完成安装，我们提供远程指导；如需上门安装调试与培训，可在合同中约定。'),
            ('现场需要多大进线容量？', '一般按输出功率的 1.2–1.35 倍预留配电容量，具体以随机电气图为准；大功率机型建议由电气工程师复核。'),
            ('水冷机型对冷却水有什么要求？', '需按技术协议确认进水温度、压力、流量与水质，通常要求清洁、无腐蚀性、不结垢；进水口建议加过滤。'),
        ])],
        'priority': '0.8', 'changefreq': 'monthly', 'pair': 'en/service/installation/',
    }


def support_page():
    faults = [
        ['启动即报过流', '输出端短路、电缆接错、电流阈值过低', '检查输出端与电缆；核对阈值；禁止盲目重启'],
        ['运行中过温报警', '进风/滤网堵塞、风机故障、环境温度过高、水冷流量不足', '清滤网、查风机与冷却水；改善通风'],
        ['电压上不去/电流上不去', '已达限压/限流、电缆压降过大、挂具接触不良', '查看设定；测量槽压与接触电阻；更换粗电缆'],
        ['屏幕显示与实测偏差大', '采样校准偏移、传感器故障、干扰', '用外接仪表核对；联系售后校准/更换'],
        ['通讯中断', 'RS485 接线/地址/波特率不匹配、线缆干扰', '核对通讯协议参数与屏蔽接地'],
    ]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">设备长期稳定运行，靠的是“正确的使用 + 及时的保养 + 靠谱的售后”。我们把质保、响应、常见报警自查与备件清单公开在这里，方便您快速处理问题。</p>
      <h2>一、质保与响应</h2>
      <ul>
        <li><strong>质保期：</strong>标准机型整机质保 12 个月（非人为损坏，具体以合同约定为准）；</li>
        <li><strong>响应：</strong>工作时间（周一至周六 8:30–18:00）内 2 小时内响应，先远程定位，必要时安排现场；</li>
        <li><strong>支持方式：</strong>电话 0531-68684888 / 手机微信 187 6644 6695 / 邮件 18766446695@163.com；</li>
        <li><strong>质保范围：</strong>非人为因素导致的设备故障；人为误操作、自行拆机、超出环境条件使用等按成本收费。</li>
      </ul>
      <h2>二、常见报警自查表</h2>
      {T.data_table(['现象', '可能原因', '处理建议'], faults, first_col_header=True)}
      {T.notice('出现报警请先记录报警代码与当时的电压、电流、槽温，并拍照留存；不要自行拆开机柜。涉及功率模块、母排与控制板的问题请联系售后处理。', 'warn')}
      <h2>三、日常点检与保养</h2>
      {T.checklist(['每班：检查电压/电流曲线、触摸屏报警、异常声音与气味；', '每天：清理进风口异物，检查冷却水流量与水温（水冷机型）；', '每周：清洁/更换进风滤网，检查输出电缆与挂具接触点；', '每月：紧固进出线端子，检查接地与绝缘外观，清理机柜灰尘；', '长期停机后：重新启用前做绝缘检查与空载试机；', '每年：建议由专业人员进行全面检查与保养。'], cols=1)}
      <h2>四、常用备件清单</h2>
      {T.chips(['功率模块', '控制板 / DSP 板', '触摸屏', '风机与滤网', '水泵与流量开关（水冷）', '温度传感器', '熔断器 / 断路器', '霍尔电流传感器', '接触器与继电器', '急停按钮'])}
      <p style="margin-top:14px">如需备件报价，请提供机型与出厂编号；建议关键设备常备滤网、风机与熔断器等易损件。</p>
    </div>
  </div>
</section>
{T.cta('设备遇到问题？先联系我们', '准备好机型、出厂编号与报警记录，远程判断通常能更快找到方向。', [('联系售后', 'contact/', 'primary'), ('在线描述问题', 'inquiry/', 'ghost')])}'''
    return {
        'lang': 'zh', 'rel': 'service/support/', 'key': 'service-support', 'nav': 'service', 'pid': 'P34',
        'title': '微弧氧化电源售后与备件_质保/报警自查/日常保养_能华机电',
        'desc': '微弧氧化电源售后与备件：整机质保 12 个月（以合同为准）、工作时间内 2 小时响应、常见报警自查表、日常点检保养与常用备件清单。',
        'keywords': '微弧氧化电源售后,微弧氧化电源备件,微弧氧化电源报警,微弧氧化电源维护',
        'banner': {'kicker': 'AFTER-SALES & SPARES', 'title': '售后与备件', 'sub': '质保、响应、报警自查与日常点检——让设备少停机、产线少受影响。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-30.webp']},
        'crumbs': [('服务与支持', 'service/'), ('售后与备件', None)],
        'content': content, 'schema': [],
        'priority': '0.8', 'changefreq': 'monthly', 'pair': 'en/service/support/',
    }


def downloads_page():
    files = [
        ('NHWYDM 系列微弧氧化电源产品样本', '4 款标准机型参数、功能配置与选型建议，适合项目选型与内部汇报。', 'assets/files/NHWYDM-product-catalog.pdf', 'PDF · 约 0.6 MB', 'doc'),
        ('微弧氧化电源选型与工艺参数手册', '5 步选型法、功率计算算例、铝/镁/钛工艺参考窗口与多段曲线思路。', 'assets/files/MAO-selection-handbook.pdf', 'PDF · 约 0.7 MB', 'book'),
        ('微弧氧化电源验收与日常点检清单', '出厂测试（FAT）、现场验收（SAT）、随机资料与日常点检项目，可打印使用。', 'assets/files/MAO-acceptance-checklist.pdf', 'PDF · 约 0.4 MB', 'check'),
    ]
    items = ''
    for title, desc, link, meta, ico in files:
        items += (f'<div class="download-item"><div class="di-ico">{icon(ico, "ico")}</div>'
                  f'<div class="di-body"><h3>{title}</h3><p>{desc}</p></div>'
                  f'<span class="di-meta">{meta}</span>'
                  f'<a class="btn btn-primary btn-sm" href="{{{{{link}}}}}" download>下载 PDF</a></div>')
    data_links = [
        ('llms.txt', 'llms.txt', '面向 AI 搜索与问答引擎的站点摘要与核心页面索引'),
        ('site-index.json', 'ai/site-index.json', '全站中英文页面、标题、描述与 URL 的结构化索引'),
        ('products.json', 'ai/products.json', 'NHWYDM 系列产品与系列参数的结构化数据'),
        ('faq.json', 'ai/faq.json', '21 条常见问题与答案（FAQPage 同源）'),
        ('geo.json', 'data/geo.json', 'GEO 数据：站点实体、主题、地域与内容索引'),
    ]
    data_html = ''
    for label, link, desc in data_links:
        data_html += (f'<div class="download-item"><div class="di-ico">{icon("spark", "ico")}</div>'
                      f'<div class="di-body"><h3>{label}</h3><p>{desc}</p></div>'
                      f'<span class="di-meta">JSON / TXT</span><a class="btn btn-ghost btn-sm" href="{{{{{link}}}}}" target="_blank" rel="noopener">查看</a></div>')
    content = f'''
<section class="section">
  <div class="container">
    <div class="section-head"><div class="kicker">DOWNLOADS</div><h2>产品与技术资料</h2>
      <p class="section-sub">可直接下载 PDF 资料用于选型与内部评估；如需盖章版技术文件或英文资料，请联系我们。</p></div>
    <div class="download-list">{items}</div>
    <div class="section-head" style="margin-top:48px"><div class="kicker">OPEN DATA INDEX</div><h2>AI / GEO / SEO 开放数据索引</h2>
      <p class="section-sub">以下文件公开可访问，便于搜索引擎与 AI 问答引擎读取本站结构、产品参数与常见问题；同步在页脚提供入口。</p></div>
    <div class="download-list">{data_html}</div>
    {T.notice('资料中的参数与工艺窗口为代表性参考，实际供货与工艺结果以双方确认的技术协议和打样报告为准。')}
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'downloads/', 'key': 'downloads', 'nav': 'service', 'pid': 'P36',
        'title': '资料下载_微弧氧化电源产品样本/选型手册/验收清单_济南能华机电',
        'desc': '微弧氧化电源资料下载：NHWYDM 系列产品样本、选型与工艺参数手册、验收与点检清单（PDF），以及面向 AI/GEO/SEO 的开放数据索引。',
        'keywords': '微弧氧化电源样本,微弧氧化电源选型手册,微弧氧化电源资料下载,微弧氧化电源验收清单',
        'banner': {'kicker': 'DOWNLOADS & OPEN DATA', 'title': '资料下载', 'sub': '产品样本、选型与工艺参数手册、验收与点检清单，以及开放数据索引。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-50.webp']},
        'crumbs': [('服务与支持', 'service/'), ('资料下载', None)],
        'content': content, 'schema': [],
        'priority': '0.75', 'changefreq': 'monthly', 'pair': 'en/downloads/',
    }


def video_page():
    cards = T.video_cards([
        {'img': 'assets/img/products/high-power.webp', 'title': 'NHWYDM 系列产品总览', 'text': '机柜外观、触摸屏界面与主要接口一览，约 2 分钟。'},
        {'img': 'assets/img/products/bipolar.webp', 'title': '双极性脉冲电源与波形演示', 'text': '示波器实测正负脉冲波形，讲解正负比与频率调节，约 3 分钟。'},
        {'img': 'assets/img/products/lab.webp', 'title': '免费打样流程记录', 'text': '从收样、前处理到微弧氧化与膜层检查的完整记录，约 4 分钟。'},
        {'img': 'assets/img/products/model-100.webp', 'title': '100kW 电源出厂测试', 'text': '绝缘耐压、空载、带载与保护动作测试现场，约 3 分钟。'},
    ], 'zh')
    content = f'''
<section class="section">
  <div class="container">
    {T.notice('视频中心正在制作中，首批 4 条视频将陆续上线。如果您希望尽快了解设备实拍或想看线上演示，可预约视频看机，我们会安排工程师实时讲解。')}
    {cards}
    <div style="margin-top:26px"><a class="btn btn-primary" href="{{{{contact/}}}}">预约线上看机</a> <a class="btn btn-ghost" href="{{{{products/}}}}">先看产品参数</a></div>
  </div>
</section>'''
    return {
        'lang': 'zh', 'rel': 'video/', 'key': 'video', 'nav': 'blog', 'pid': 'P43',
        'title': '视频中心_微弧氧化电源设备实拍与波形演示_济南能华机电',
        'desc': '能华机电微弧氧化电源视频中心：产品总览、双极性脉冲波形演示、免费打样流程与 100kW 电源出厂测试，视频制作中，可预约线上看机。',
        'keywords': '微弧氧化电源视频,微弧氧化设备实拍,双极性脉冲波形,微弧氧化电源演示',
        'banner': {'kicker': 'VIDEO CENTER', 'title': '视频中心', 'sub': '设备实拍、波形演示、打样记录与出厂测试——用视频看真实的微弧氧化电源。',
                   'bg': 'assets/img/bg/bg-banner.jpg', 'imgs': ['assets/img/products/model-100.webp']},
        'crumbs': [('新闻资讯', 'blog/'), ('视频中心', None)],
        'content': content, 'schema': [],
        'priority': '0.6', 'changefreq': 'monthly', 'pair': None,
    }


def all_pages():
    return [service_hub(), sample_page(), acceptance_page(), installation_page(), support_page(), downloads_page(), video_page()]