# -*- coding: utf-8 -*-
"""生成 3 份可下载 PDF：产品样本、选型与工艺参数手册、验收与点检清单（HTML -> Chromium 打印）。"""
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_build', 'pdf_src')
OUT = os.path.join(ROOT, 'assets', 'files')
os.makedirs(SRC, exist_ok=True)
os.makedirs(OUT, exist_ok=True)

CSS = '''
@page { size: A4; margin: 16mm 14mm 16mm 14mm; }
* { box-sizing: border-box; }
body { font-family: "Noto Sans CJK SC", "Noto Sans SC", "WenQuanYi Micro Hei", sans-serif; color: #1d2a3a; font-size: 10.5pt; line-height: 1.7; margin: 0; }
.cover { background: linear-gradient(135deg,#0b2f5b 0%,#1860b2 60%,#2f7ad6 100%); color:#fff; padding: 34px 32px 30px; border-radius: 8px; margin-bottom: 20px; }
.cover .brand { font-size: 11pt; letter-spacing: 2px; opacity: .85; }
.cover h1 { font-size: 24pt; margin: 8px 0 6px; line-height: 1.3; }
.cover p { margin: 4px 0; opacity: .92; }
.cover .meta { margin-top: 14px; font-size: 9pt; opacity: .8; }
h2 { font-size: 14pt; color: #1860b2; border-left: 4px solid #1860b2; padding-left: 9px; margin: 20px 0 8px; page-break-after: avoid; }
h3 { font-size: 11.5pt; margin: 14px 0 6px; color: #16324f; page-break-after: avoid; }
p { margin: 6px 0; }
table { width: 100%; border-collapse: collapse; margin: 8px 0 12px; font-size: 9.3pt; page-break-inside: auto; }
th, td { border: 1px solid #cfdbe9; padding: 5px 7px; text-align: left; vertical-align: top; }
th { background: #eaf3fd; color: #123f70; font-weight: 700; }
tr { page-break-inside: avoid; }
tr:nth-child(even) td { background: #fafcff; }
ul, ol { margin: 6px 0 10px; padding-left: 20px; }
li { margin: 2px 0; }
.note { background: #fff8e8; border: 1px solid #f0d9a8; padding: 8px 11px; border-radius: 5px; font-size: 9.3pt; margin: 10px 0; }
.tip { background: #eef7ff; border: 1px solid #c6dff7; padding: 8px 11px; border-radius: 5px; font-size: 9.3pt; margin: 10px 0; }
.footer { margin-top: 18px; padding-top: 8px; border-top: 1px solid #dbe5f0; font-size: 8.5pt; color: #6b7a8d; display: flex; justify-content: space-between; }
.pb { page-break-before: always; }
.small { font-size: 8.8pt; color: #5d6c7e; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.card { border: 1px solid #cfdbe9; border-radius: 6px; padding: 9px 11px; margin: 5px 0; }
.card b { color: #1860b2; }
.check li { list-style: none; margin-left: -14px; }
.check li::before { content: "☐  "; color: #1860b2; font-weight: 700; }
'''

FOOT = f'济南能华机电设备有限公司（NH POWER）· 微弧氧化电源 · 电话 0531-68684888 · 手机/微信 187 6644 6695 · 济南市高新区联合财富广场1号楼1506'


def page(title, body):
    return f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{body}
<div class="footer"><span>{FOOT}</span><span>www.nhpwr.com</span></div></body></html>'''


def cover(kicker, title, sub, meta):
    return f'<div class="cover"><div class="brand">NH POWER · 能华机电 · 微弧氧化电源</div><h1>{title}</h1><p>{sub}</p><div class="meta">{kicker} ｜ {meta}</div></div>'


# ---------------------------------------------------------------------------
# 1. 产品样本
# ---------------------------------------------------------------------------
CATALOG = page('NHWYDM 系列微弧氧化电源产品样本', cover('PRODUCT CATALOG', 'NHWYDM 系列微弧氧化电源', '20–300kW 脉冲电源 · 正向 0–750V / 反向 0–250V', '版本 2026-12 · 济南能华机电设备有限公司') + '''
<h2>一、产品概述</h2>
<p>NHWYDM 系列微弧氧化电源是面向铝、镁、钛等阀金属表面处理的高压脉冲电源。输出正向 0–750V、反向 0–250V 连续可调，频率 30Hz–3kHz，支持恒压/恒流/恒功率控制，采用 DSP 数字控制 + PLC + 触摸屏，具备软启动、多段工艺曲线与完善保护，覆盖实验室研发、标准生产、大功率产线与双极性定制等场景。</p>
<h2>二、四款标准机型</h2>
<table><tr><th>型号</th><th>额定功率</th><th>正向电压</th><th>反向电压</th><th>正向电流</th><th>冷却方式</th><th>典型场景</th><th>建议单挂面积*</th></tr>
<tr><td>NHWYDM750-20</td><td>20 kW</td><td>0–750 V</td><td>0–250 V</td><td>0–20 A</td><td>强制风冷</td><td>实验室 / 中试线</td><td>≈1.5 dm²</td></tr>
<tr><td>NHWYDM750-30</td><td>30 kW</td><td>0–750 V</td><td>0–250 V</td><td>0–30 A</td><td>强制风冷</td><td>研发中心 / 小批量</td><td>≈2.5 dm²</td></tr>
<tr><td>NHWYDM750-50</td><td>50 kW</td><td>0–750 V</td><td>0–250 V</td><td>0–50 A</td><td>强制风冷（可选水冷）</td><td>标准生产线</td><td>≈4.0 dm²</td></tr>
<tr><td>NHWYDM750-100</td><td>100 kW</td><td>0–750 V</td><td>0–250 V</td><td>0–100 A</td><td>强制风冷 / 风冷+水冷</td><td>大件 / 批量产线</td><td>≈8.0 dm²</td></tr></table>
<p class="small">* 按电流密度 10A/dm²、工艺电压 650V、预留 20% 余量估算，仅作初步选型参考。</p>
<h2>三、通用技术参数</h2>
<table><tr><th>项目</th><th>参数</th></tr>
<tr><td>正向输出电压</td><td>0–750 V 连续可调</td></tr>
<tr><td>反向输出电压</td><td>0–250 V（双极性配置）</td></tr>
<tr><td>输出模式</td><td>恒压 / 恒流 / 恒功率</td></tr>
<tr><td>脉冲频率</td><td>30 Hz–3 kHz</td></tr>
<tr><td>占空比</td><td>正向 0–70%，反向 30%（正负互补，可定制）</td></tr>
<tr><td>正负脉冲比</td><td>1:1–15:1 可调</td></tr>
<tr><td>输出波形</td><td>方波</td></tr>
<tr><td>输入电源</td><td>三相 AC 380V ±15%，50/60 Hz（可定制单相 220V）</td></tr>
<tr><td>控制方式</td><td>DSP 数字控制 + PLC + 触摸屏</td></tr>
<tr><td>通讯接口</td><td>RS485（可选扩展工业总线）</td></tr>
<tr><td>软启动</td><td>1 s</td></tr>
<tr><td>稳压 / 稳流精度</td><td>≤ 1%</td></tr>
<tr><td>保护功能</td><td>过流、过压、过热、短路、缺水（水冷机型）等</td></tr>
<tr><td>使用环境</td><td>0–40℃，通风良好，无腐蚀性气体</td></tr>
<tr><td>外形尺寸 / 重量</td><td>以随机图纸与装箱单为准</td></tr></table>
<div class="pb"></div>
<h2>四、产品系列</h2>
<div class="card"><b>NHWYDM-L 实验室研发型（20–30kW）</b>：宽范围、调节细、体积紧凑，适合高校、研究院所与企业研发中心做工艺开发与参数验证。</div>
<div class="card"><b>NHWYDM 标准生产型（20–100kW）</b>：四款标准机型，触摸屏 + PLC，恒压/恒流/恒功率，批量生产重复性好。</div>
<div class="card"><b>NHWYDM-H 大功率产线型（120/240/300kW）</b>：风冷 + 水冷，多段曲线，外部联锁，面向大件与连续产线。</div>
<div class="card"><b>NHWYDM-B 双极性脉冲定制型（20–300kW）</b>：正负脉冲独立可调，正负脉冲比 1:1–15:1，适合复杂结构件、镁合金、钛合金与膜层致密化。</div>
<div class="card"><b>MAO-T 成套设备（交钥匙）</b>：电源、槽体、冷却温控、搅拌循环、排风与控制联锁一体化集成、安装调试与培训。</div>
<div class="card"><b>非标定制（OEM / ODM）</b>：特殊电压、电流、波形、频率、通讯、防护等级与既有槽体对接，按技术协议设计。</div>
<h2>五、选型 5 步法</h2>
<ol><li><b>定材质与目标</b>：铝合金 / 镁合金 / 钛合金牌号，目标膜厚与性能。</li>
<li><b>算成膜面积</b>：单件有效面积 × 每挂件数 = 单挂面积（dm²，1 dm² = 0.01 m²）。</li>
<li><b>算峰值电流</b>：I = J × S；J 参考：铝 8–20、镁 5–15、钛 8–20 A/dm²。</li>
<li><b>定电压与功率</b>：P = U × I ÷ 1000，再乘 1.2–1.3 余量系数。</li>
<li><b>定配置</b>：单极/双极、冷却方式、控制与通讯、保护与联锁、成套范围与服务。</li></ol>
<h2>六、服务与联系方式</h2>
<ul><li>免费打样：寄 2–3 件典型工件，评估膜层并给出配置建议（一般 3–7 个工作日反馈）。</li>
<li>交付与验收：出厂测试（FAT）、现场验收（SAT）与随机资料清单可写入技术协议。</li>
<li>安装调试与培训：远程指导或现场服务；整机质保 12 个月（以合同为准）。</li></ul>
<p><b>济南能华机电设备有限公司</b><br>地址：山东省济南市高新区联合财富广场1号楼1506<br>电话：0531-68684888　手机/微信：187 6644 6695　邮箱：18766446695@163.com<br>WhatsApp：+86 187 6644 6695</p>
<div class="note">本样本参数为代表性参考，实际供货以双方确认的技术协议为准。</div>
''')

# ---------------------------------------------------------------------------
# 2. 选型与工艺手册
# ---------------------------------------------------------------------------
HANDBOOK = page('微弧氧化电源选型与工艺参数手册', cover('SELECTION & PROCESS HANDBOOK', '微弧氧化电源选型与工艺参数手册', '5 步选型法 · 功率计算算例 · 铝/镁/钛工艺窗口 · 多段曲线思路', '版本 2026-12 · 济南能华机电设备有限公司') + '''
<h2>一、选型 5 步法</h2>
<ol><li><b>定材质与目标</b>：明确牌号、膜厚、耐磨/耐蚀/绝缘/外观诉求，以及深孔、尖角、薄壁等结构特征。</li>
<li><b>算成膜面积</b>：单挂有效成膜面积 = 单件有效面积 × 每挂件数（dm²）。只计需成膜表面，挂具接触点与屏蔽处不计。</li>
<li><b>算峰值电流</b>：I = J × S。参考电流密度：铝合金 8–20、镁合金 5–15、钛合金 8–20 A/dm²。</li>
<li><b>定电压平台与功率</b>：P = U × I ÷ 1000（kW），再乘 1.2–1.3 余量系数（建议预留 25%）。</li>
<li><b>选定配置</b>：输出模式、脉冲能力、单/双极、冷却方式、控制与通讯、保护联锁、成套范围与服务。</li></ol>
<div class="tip"><b>核心公式：</b>峰值电流 I(A) = J(A/dm²) × S(dm²)；功率 P(kW) = U(V) × I(A) ÷ 1000；建议选型功率 = P × 1.25。</div>
<h2>二、功率计算算例</h2>
<table><tr><th>算例</th><th>面积 S</th><th>J</th><th>峰值电流 I</th><th>电压 U</th><th>功率 P</th><th>×1.25</th><th>建议机型</th></tr>
<tr><td>实验室铝试片</td><td>1.5 dm²</td><td>12 A/dm²</td><td>18 A</td><td>600 V</td><td>10.8 kW</td><td>13.5 kW</td><td>NHWYDM750-20</td></tr>
<tr><td>铝压铸件（1 挂 3 件）</td><td>2.4 dm²</td><td>12 A/dm²</td><td>28.8 A</td><td>650 V</td><td>18.7 kW</td><td>23.4 kW</td><td>NHWYDM750-30</td></tr>
<tr><td>铝散热器（1 挂 2 件）</td><td>4.0 dm²</td><td>12 A/dm²</td><td>48 A</td><td>680 V</td><td>32.6 kW</td><td>40.8 kW</td><td>NHWYDM750-50</td></tr>
<tr><td>镁合金笔电外壳</td><td>8.0 dm²</td><td>10 A/dm²</td><td>80 A</td><td>550 V</td><td>44.0 kW</td><td>55.0 kW</td><td>NHWYDM750-100</td></tr></table>
<h2>三、三大材质工艺参数参考窗口</h2>
<table><tr><th>材质</th><th>电流密度</th><th>电压平台</th><th>脉冲频率</th><th>占空比</th><th>正负脉冲比（双极）</th><th>槽液温度</th><th>处理时间</th><th>典型膜厚</th></tr>
<tr><td>铝合金</td><td>8–20 A/dm²</td><td>450–700 V</td><td>50–2000 Hz</td><td>10%–60%</td><td>1:1–10:1</td><td>10–35 ℃</td><td>10–60 min</td><td>10–60 μm</td></tr>
<tr><td>镁合金</td><td>5–15 A/dm²</td><td>350–600 V</td><td>100–1000 Hz</td><td>10%–40%</td><td>1:1–3:1</td><td>15–30 ℃</td><td>10–40 min</td><td>5–30 μm</td></tr>
<tr><td>钛合金</td><td>8–20 A/dm²</td><td>450–700 V</td><td>100–2000 Hz</td><td>10%–50%</td><td>1:1–5:1</td><td>10–35 ℃</td><td>10–30 min</td><td>5–40 μm</td></tr></table>
<div class="note">以上为常用工艺参考窗口，用于初步评估与参数起点，不是固定配方；正式生产前请用实际工件打样确认。</div>
<div class="pb"></div>
<h2>四、多段工艺曲线思路</h2>
<table><tr><th>阶段</th><th>控制方式</th><th>设置思路</th><th>参考时长</th></tr>
<tr><td>① 起弧</td><td>恒流</td><td>8–10 A/dm² 限流（镁 5–8）；软启动 1s；观察火花均匀</td><td>1–3 min</td></tr>
<tr><td>② 生长</td><td>恒流 → 恒压</td><td>分段升压，每段 30–60s；保持槽压稳步上升</td><td>15–40 min</td></tr>
<tr><td>③ 致密化</td><td>恒压</td><td>电压平台保持；按需加入负脉冲；监控槽温</td><td>5–15 min</td></tr>
<tr><td>④ 熄弧</td><td>分段降流</td><td>按斜率降流，避免骤停造成膜层开裂</td><td>1–2 min</td></tr></table>
<h2>五、核心参数速查</h2>
<table><tr><th>参数</th><th>范围</th><th>作用与建议</th></tr>
<tr><td>正向电压</td><td>0–750 V</td><td>决定起弧与膜层生长能量；宽范围留足余量，分段升压</td></tr>
<tr><td>反向电压</td><td>0–250 V</td><td>双极性负脉冲能量；从 50–150V 低值试探</td></tr>
<tr><td>脉冲频率</td><td>30 Hz–3 kHz</td><td>升高使组织细密但效率下降；常规 200–1000Hz</td></tr>
<tr><td>占空比</td><td>正向 0–70%，反向 30%</td><td>提高会增加平均功率与温升；薄壁/镁件先低后高</td></tr>
<tr><td>正负脉冲比</td><td>1:1–15:1</td><td>负脉冲占比越高，致密化与抑烧蚀越明显；复杂件 1:1–3:1 起调</td></tr>
<tr><td>输出模式</td><td>恒压 / 恒流 / 恒功率</td><td>起弧恒流限幅，生长恒压/恒流，满载恒功率接管</td></tr>
<tr><td>软启动</td><td>1 s</td><td>减小起弧冲击，保持启用</td></tr></table>
<h2>六、单极性与双极性怎么选</h2>
<table><tr><th>维度</th><th>单极性脉冲</th><th>双极性脉冲</th></tr>
<tr><td>波形</td><td>正向脉冲 + 零电压间隙</td><td>正向脉冲 + 反向脉冲交替</td></tr>
<tr><td>设备成本</td><td>较低</td><td>较高</td></tr>
<tr><td>膜层致密性</td><td>常规需求可满足</td><td>更易获得致密内层</td></tr>
<tr><td>复杂件 / 深孔</td><td>边角易集中放电</td><td>电场分布更均匀</td></tr>
<tr><td>适合场景</td><td>常规装饰、防护、批量稳定件</td><td>复杂件、镁合金、钛合金、高端膜层</td></tr></table>
<div class="pb"></div>
<h2>七、选型检查清单（可打印勾选）</h2>
<ul class="check"><li>材质与牌号明确（铝合金 / 镁合金 / 钛合金）</li><li>单件尺寸、成膜面积与单挂件数已确认</li><li>目标膜厚、性能与外观要求明确</li><li>峰值电流 I = J × S 已计算，并核对机型最大电流</li><li>工艺电压 × 峰值电流的功率已核算，余量 20%–30%</li><li>是否需要双极性（复杂件 / 镁合金 / 致密化）已评估</li><li>冷却方式与现场通风、冷却水条件已确认</li><li>控制与通讯要求（RS485、上位机/MES）已确认</li><li>保护与联锁（过流、过压、过热、短路、缺水、槽温、循环泵）已确认</li><li>成套范围（槽体、冷却、搅拌、排风、安装调试、培训）已确认</li><li>是否需要先做免费打样验证</li></ul>
<h2>八、常见误区</h2>
<ul><li>只看功率不看最大电流；</li><li>把挂具与槽液算进成膜面积；</li><li>不留余量，订单稍增即降载；</li><li>用阳极氧化经验套微弧氧化，忽视高压保护与电缆压降。</li></ul>
<h2>九、联系我们</h2>
<p><b>济南能华机电设备有限公司</b><br>地址：山东省济南市高新区联合财富广场1号楼1506<br>电话：0531-68684888　手机/微信：187 6644 6695<br>邮箱：18766446695@163.com　WhatsApp：+86 187 6644 6695</p>
''')

# ---------------------------------------------------------------------------
# 3. 验收与点检清单
# ---------------------------------------------------------------------------
CHECKLIST = page('微弧氧化电源验收与日常点检清单', cover('ACCEPTANCE & INSPECTION CHECKLIST', '微弧氧化电源验收与日常点检清单', '出厂测试 FAT · 现场验收 SAT · 随机资料 · 日常点检', '版本 2026-12 · 济南能华机电设备有限公司') + '''
<div class="tip">使用说明：本清单用于技术协议沟通、到货验收与日常点检；具体测试项目、负载条件与时长以双方签署的技术协议为准。</div>
<h2>一、出厂测试（FAT）</h2>
<table><tr><th style="width:24%">测试项目</th><th>内容</th><th style="width:22%">方式 / 记录</th><th style="width:9%">确认</th></tr>
<tr><td>外观与结构</td><td>机柜、面板、标识、接线、紧固件、随机附件</td><td>目视 + 清单核对</td><td>☐</td></tr>
<tr><td>绝缘与耐压</td><td>主回路对地绝缘电阻、工频耐压</td><td>按出厂检验规程</td><td>☐</td></tr>
<tr><td>空载输出电压</td><td>正向 0–750V、反向 0–250V 调节范围</td><td>电压表 / 示波器</td><td>☐</td></tr>
<tr><td>恒流 / 恒压精度</td><td>设定值与实测值偏差 ≤1%</td><td>假负载或水阻负载</td><td>☐</td></tr>
<tr><td>保护动作</td><td>过流、过压、过热、短路等模拟动作</td><td>逐项触发确认</td><td>☐</td></tr>
<tr><td>连续带载 / 老化</td><td>按额定负载连续运行，观察温升与稳定性</td><td>按协议约定时长</td><td>☐</td></tr>
<tr><td>通讯与联锁</td><td>RS485 通讯、外部启停/联锁信号</td><td>按通讯协议点表</td><td>☐</td></tr></table>
<h2>二、现场验收（SAT）</h2>
<ul class="check"><li>进线容量、相序、接地符合电气图要求</li><li>输出电缆截面与长度匹配，连接端子清洁、紧固</li><li>冷却水管路无渗漏，流量/温度正常（水冷机型）；风机转向与滤网正常</li><li>空载启动、软启动（约 1s）与急停功能确认</li><li>带负载（或带料）试机：电压、电流调节平稳，无异常报警</li><li>保护联锁：槽液温控、缺水、急停等外部信号逐项验证</li><li>RS485 通讯、上位机/PLC 点表核对（如包含）</li><li>操作与日常点检培训完成，签署验收记录</li></ul>
<h2>三、随机资料核对</h2>
<ul class="check"><li>产品合格证</li><li>操作使用说明书</li><li>电气原理图 / 接线图</li><li>出厂检验报告</li><li>装箱单</li><li>关键器件清单或合格证明</li><li>备件清单（如包含）</li><li>安装与点检建议</li></ul>
<div class="pb"></div>
<h2>四、日常点检与保养</h2>
<table><tr><th style="width:14%">周期</th><th>点检项目</th><th style="width:10%">确认</th></tr>
<tr><td>每班</td><td>检查电压/电流曲线、触摸屏报警、异常声音与气味；记录槽液温度</td><td>☐</td></tr>
<tr><td>每天</td><td>清理进风口异物；检查冷却水流量与水温（水冷机型）</td><td>☐</td></tr>
<tr><td>每周</td><td>清洁/更换进风滤网；检查输出电缆与挂具接触点</td><td>☐</td></tr>
<tr><td>每月</td><td>紧固进出线端子；检查接地与绝缘外观；清理机柜灰尘</td><td>☐</td></tr>
<tr><td>长期停机后</td><td>重新启用前做绝缘检查与空载试机</td><td>☐</td></tr>
<tr><td>每年</td><td>建议由专业人员进行全面检查与保养</td><td>☐</td></tr></table>
<h2>五、常见报警自查表</h2>
<table><tr><th style="width:20%">现象</th><th style="width:34%">可能原因</th><th>处理建议</th></tr>
<tr><td>启动即报过流</td><td>输出端短路、电缆接错、电流阈值过低</td><td>检查输出端与电缆；核对阈值；禁止盲目重启</td></tr>
<tr><td>运行中过温报警</td><td>滤网堵塞、风机故障、环境温度过高、水冷流量不足</td><td>清滤网、查风机与冷却水；改善通风</td></tr>
<tr><td>电压/电流上不去</td><td>已达限压/限流、电缆压降大、挂具接触不良</td><td>核对设定；测量槽压与接触电阻；更换粗电缆</td></tr>
<tr><td>显示与实测偏差大</td><td>采样校准偏移、传感器故障、干扰</td><td>用外接仪表核对；联系售后校准/更换</td></tr>
<tr><td>通讯中断</td><td>接线/地址/波特率不匹配、线缆干扰</td><td>核对协议参数与屏蔽接地</td></tr></table>
<div class="note"><b>安全提示：</b>出现报警请先记录报警代码、电压、电流、槽温并拍照留存；不要自行拆开机柜。安装、接线与调试必须由具备资质的电气人员执行。</div>
<h2>六、售后信息</h2>
<ul><li>整机质保 12 个月（非人为损坏，具体以合同约定为准）；</li><li>工作时间：周一至周六 8:30–18:00；工作时间内 2 小时内响应（以合同为准）；</li><li>服务热线：0531-68684888　手机/微信：187 6644 6695　邮箱：18766446695@163.com；</li><li>济南能华机电设备有限公司 · 山东省济南市高新区联合财富广场1号楼1506。</li></ul>
''')


def build(name, html):
    src = os.path.join(SRC, name + '.html')
    out = os.path.join(OUT, name + '.pdf')
    with open(src, 'w', encoding='utf-8') as f:
        f.write(html)
    cmd = ['chromium', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
           f'--print-to-pdf={out}', 'file://' + src]
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    ok = os.path.exists(out) and os.path.getsize(out) > 5000
    print(name, 'OK' if ok else 'FAIL', os.path.getsize(out) if os.path.exists(out) else 0, r.stderr.decode()[-200:] if not ok else '')
    return ok


if __name__ == '__main__':
    ok1 = build('NHWYDM-product-catalog', CATALOG)
    ok2 = build('MAO-selection-handbook', HANDBOOK)
    ok3 = build('MAO-acceptance-checklist', CHECKLIST)
    print('ALL OK' if (ok1 and ok2 and ok3) else 'SOME FAILED')