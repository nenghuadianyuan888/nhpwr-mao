# -*- coding: utf-8 -*-
"""微弧氧化电源官网 · 服务器端每日自动撰稿（10 篇/天，无需人工供稿）。

用法：
    python3 daily_gen.py [--date YYYY-MM-DD] [--count 10] [--out ../_build/queue/<date>.json]
规则：
    - 每篇标题含当篇关键词，正文首段也出现该关键词（与官网发布口径一致）；
    - 题材由「6 种文章体裁 × 16 种工件场景 × 轮换副题」组合，按日期推进，不重复；
    - 数值为与官网产品口径一致的示例工艺窗口，正文注明"以技术协议与打样为准"。
"""
import argparse, datetime, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
IMGS = ['model-20', 'model-30', 'model-50', 'model-100', 'lab', 'production', 'high-power', 'bipolar', 'turnkey', 'custom']
COVER = {k: f'assets/img/products/{k}.webp' for k in IMGS}

# 工件场景：slug, 材质, 工件, 典型功率, 单挂面积 dm², 电流密度 A/dm², 电压 V, 频率 Hz, 正向占空比 %, 正负脉冲比, 槽液温度 ℃, 目标膜厚 μm, 处理时间 min, 覆盖图
SCEN = [
    ('al-radiator', '6061 铝合金', '铝散热器', '50kW', '4.0', '12', '520', '500', '25', '4:1', '28', '25', '35', 'model-50'),
    ('al-housing', '6063 铝合金', '3C 铝外壳', '30kW', '1.6', '10', '480', '800', '20', '3:1', '25', '15', '22', 'model-30'),
    ('al-wheel', 'A356 铸造铝合金', '汽车铝轮毂', '100kW', '6.5', '14', '560', '300', '35', '5:1', '32', '35', '45', 'model-100'),
    ('al-diecast', 'ADC12 压铸铝', '压铸铝壳体', '30kW', '2.0', '11', '500', '1000', '18', '2:1', '26', '20', '28', 'model-30'),
    ('al-profile', '6063 铝型材', '铝型材结构件', '50kW', '3.2', '13', '540', '600', '28', '4:1', '30', '30', '38', 'production'),
    ('al-lithium', '铝锂合金', '航空航天铝锂合金件', '50kW', '1.2', '9', '500', '1200', '15', '2:1', '24', '18', '30', 'lab'),
    ('al-7075', '7075 高强铝合金', '7075 承力结构件', '30kW', '1.2', '8', '470', '600', '22', '3:1', '25', '20', '32', 'model-30'),
    ('mg-casting', 'AZ91D 镁合金', '镁合金压铸件', '30kW', '2.5', '8', '450', '700', '16', '3:1', '22', '20', '26', 'model-30'),
    ('mg-notebook', 'AZ31 镁合金', '镁合金笔记本外壳', '20kW', '1.0', '7', '420', '1000', '14', '2:1', '20', '12', '18', 'model-20'),
    ('mg-auto', 'AM60B 镁合金', '汽车镁合金方向盘骨架', '50kW', '3.5', '9', '470', '450', '20', '4:1', '24', '25', '32', 'model-50'),
    ('ti-medical', 'TC4 钛合金', '钛合金医疗器械零件', '30kW', '1.5', '8', '480', '800', '18', '3:1', '26', '25', '40', 'bipolar'),
    ('ti-implant', 'TA2 纯钛', '钛合金植入体', '20kW', '0.8', '7', '440', '1000', '15', '2:1', '24', '20', '35', 'lab'),
    ('ti-housing', 'TC4 钛合金', '钛合金轻量化壳体', '50kW', '2.2', '9', '500', '600', '22', '4:1', '27', '30', '42', 'model-50'),
    ('ag-casing', '5A06 铝合金', '舰船铝合金壳体', '100kW', '7.0', '13', '550', '400', '30', '5:1', '30', '40', '50', 'high-power'),
    ('cu-connector', 'T2 铜排', '铜排连接件', '20kW', '0.6', '6', '400', '600', '15', '1:1', '25', '10', '15', 'custom'),
    ('al-marine', '5083 铝合金', '船用铝合金件', '50kW', '3.0', '10', '500', '500', '22', '3:1', '28', '20', '30', 'turnkey'),
]

ROTA = ['', '（实战复盘）', '（工程师答疑）', '（产线版）', '（实验室版）', '（参数手册）', '（避坑指南）', '（案例拆解）']
DEFECTS = ['局部烧蚀发黑', '厚度不均', '表面粗糙起粉', '棱角处膜层偏薄', '色差明显']
COVERS = ['model-50', 'production', 'model-30', 'bipolar', 'model-100', 'lab', 'high-power', 'turnkey']


def pick(seed, arr):
    return arr[int(hashlib.md5(seed.encode('utf-8')).hexdigest()[:8], 16) % len(arr)]


def table(headers, rows):
    h = ''.join(f'<th>{x}</th>' for x in headers)
    r = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    return f'<table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'


def g_params(s, seed, suffix):
    mat, part, pw, area, j, v, f, duty, ratio, temp, thk, t = s[1], s[2], s[3], s[4], s[5], s[6], s[7], s[8], s[9], s[10], s[11], s[12]
    kw = f'{part}微弧氧化电源参数'
    title = f'{kw}怎么设？{thk}μm 膜层的参考窗口{suffix}'
    peak = round(float(area) * float(j), 1)
    kwrec = round(peak * float(v) / 1000 * 1.25, 1)
    opening = (f'<p>把{mat}{part}的微弧氧化做稳定，第一步不是反复试槽液，而是把{kw}框在一个可复现的窗口里。'
               f'下面按单挂 {area} dm²、目标膜厚 {thk} μm 给出 {pw} 机型的参考参数，起槽后按每 5 分钟一次取样微调。</p>')
    sec1 = (f'<h2>一、从面积算出电流和功率</h2><p>按 I = J × S 估算：单挂面积 {area} dm² × 电流密度 {j} A/dm² ≈ <strong>{peak} A</strong> 峰值电流；'
            f'电压平台按 {v} V 计，工艺功率约 {round(peak * float(v) / 1000, 1)} kW。选型时预留 25% 余量，推荐 {kwrec} kW 以上，'
            f'对应 {pw} 机型即可覆盖该工件并留出扩产空间。</p>')
    sec2 = ('<h2>二、电参数参考窗口</h2>' + table(['参数', '参考值', '作用与调整方向'], [
        ['电流密度', f'{j} A/dm²', '偏大则成膜快但粗糙，起弧阶段先降 20%'],
        ['电压平台', f'{v} V', '随膜厚增长逐步升高，末期靠恒压收尾'],
        ['脉冲频率', f'{f} Hz', '频率升高膜层更细，热输入略增'],
        ['正向占空比', f'{duty}%', '占空比越大平均功率越高，薄壁件取低值'],
        ['正负脉冲比', f'{ratio}', '负脉冲促进致密化，复杂件取更高负向占比'],
        ['槽液温度', f'{temp} ℃', '超过 35 ℃ 需加强冷却或降低占空比'],
    ]))
    sec3 = (f'<h2>三、分段曲线与收尾</h2><p>建议分三段走：0–5 min 以 {round(float(j) * 0.6, 1)} A/dm² 低电流起弧，让氧化膜均匀覆盖棱角；'
            f'5–{max(10, int(float(t)) - 8)} min 升到 {j} A/dm² 正常生长，电压由约 {round(float(v) * 0.7)} V 缓升到 {v} V；'
            f'最后阶段保持电压、逐步降低占空比收尾，总时长约 {t} min。全程用 {pw} 电源的恒流/恒压自动切换和软启动 1 s，避免上电冲击。</p>')
    sec4 = (f'<h2>四、怎么判断参数已经到位</h2><ul><li>起弧 2 min 内工件表面均匀泛白，无局部打火集中；</li>'
            f'<li>电流波动不超过设定值 ±5%，电压曲线平滑无台阶；</li><li>膜层测厚片在 {thk} μm 左右，色差和粗糙度在同批内一致。</li></ul>'
            f'<p>不同牌号、槽液配方与挂具都会影响实际窗口，以上数值为示例，实际供货与工艺参数以技术协议和免费打样结果为准。</p>')
    return kw, title, opening + sec1 + sec2 + sec3 + sec4, 'process', COVER['model-50' if pw in ('30kW', '50kW') else ('model-100' if pw == '100kW' else 'model-20')]


def g_trouble(s, seed, suffix):
    mat, part, pw, area, j, v, f, duty, ratio, temp, thk = s[1], s[2], s[3], s[4], s[5], s[6], s[7], s[8], s[9], s[10], s[11]
    defect = pick(seed + 'd', DEFECTS)
    kw = '微弧氧化电源故障排查'
    title = f'{part}{defect}？{kw}先从这 5 点入手{suffix}'
    opening = (f'<p>{mat}{part}做微弧氧化时出现{defect}，很多现场第一反应是怀疑槽液或前处理，但按{kw}的顺序看，电源侧的原因往往占了六成。'
               f'下面以 {pw} 电源、单挂 {area} dm²、设定 {j} A/dm² / {v} V / {f} Hz 为例，给出五步排查法。</p>')
    sec1 = ('<h2>一、先看电流准不准</h2><p>用钳形表和电源面板读数比对，偏差超过 5% 就要核查分流器、电流采样线与输出铜排接触面。'
            '接触电阻变大时，面板显示已到设定值，工件实际得到的电流却不足，膜层自然偏薄或发花。</p>')
    sec2 = ('<h2>二、再看压降大不大</h2><p>分别测量电源输出端与槽体两端的电压。若线损超过 5 V，说明电缆偏细或接线端子氧化，'
            '应加大线径并缩短走线；双极性工况还要检查反向脉冲回路的连接是否牢固。</p>')
    sec3 = ('<h2>三、挂具与接触点</h2><p>挂具氧化膜、夹具虚接会造成单挂电流分布不均，表现就是局部{defect}。'
            '建议每班检查接触点，挂具定期退膜，必要时采用点接触或弹性夹紧结构。</p>').replace('{defect}', defect)
    sec4 = (f'<h2>四、参数是否太猛</h2><p>对照当前设定：{j} A/dm²、{duty}% 占空比、频率 {f} Hz。对棱角多或壁厚差异大的工件，'
            f'建议起弧段电流密度降到设定值的 60%，电压平台不超过 {round(float(v) * 0.9)} V，并确认软启动 1 s 已启用、'
            f'脉冲频率与占空比没有在运行中被误改。</p>')
    sec5 = (f'<h2>五、保护是否动作过</h2><p>查看历史告警：过流、过压、过热、短路、缺水五类保护中任何一项动作后，都会造成膜层曲线中断。'
            f'重点是冷却：{pw} 机型持续运行槽液温度应控制在 {temp} ℃ 上下，50kW 及以上建议确认水冷或风冷+水冷配置正常工作。</p>'
            f'<p>五步排查后仍无法解决，请保留告警记录、工件照片与当班参数，联系能华机电工程师远程判断；实际供货以技术协议为准。</p>')
    return kw, title, opening + sec1 + sec2 + sec3 + sec4 + sec5, 'ops', COVER['model-30' if pw == '30kW' else 'model-50']


def g_select(s, seed, suffix):
    mat, part, pw, area, j, v, thk, t = s[1], s[2], s[3], s[4], s[5], s[6], s[11], s[12]
    kw = '微弧氧化电源选型'
    title = f'{part}{kw}算例：{area} dm² 单挂该配多大功率{suffix}'
    peak = round(float(area) * float(j), 1); p = round(peak * float(v) / 1000, 2); rec = round(p * 1.25, 1)
    opening = (f'<p>做{kw}时，最容易犯的错是只按工件外形尺寸猜功率。以{mat}{part}为例，单挂有效成膜面积 {area} dm²，'
               f'电流密度 {j} A/dm²，工艺电压 {v} V，三步就能算出该配多大。{"直接推荐 " + pw + " 机型。" if True else ""}</p>')
    sec1 = (f'<h2>第一步：算峰值电流</h2><p>微弧氧化的电流按“接触槽液的总面积”计，不是按投影面积。该工件单挂 {area} dm²，'
            f'峰值电流 I = {area} × {j} ≈ <strong>{peak} A</strong>。</p>')
    sec2 = (f'<h2>第二步：算工艺功率</h2><p>功率 P = U × I ÷ 1000 = {v} × {peak} ÷ 1000 ≈ {p} kW。'
            f'注意电源的最大电流与最高电压必须同时满足，只看 kW 数会出现“功率够但电流不够”的假象。</p>')
    sec3 = (f'<h2>第三步：留余量再定机型</h2><p>考虑挂具、夹具以及扩产批量，按 25% 余量推荐 {rec} kW。'
            f'对照能华 NHWYDM750 系列：20kW 对应最大 20A，30kW 对应 30A，50kW 对应 50A，100kW 对应 100A；'
            f'该工件推荐 {pw} 机型，正向 0–750V、反向 0–250V 均可覆盖。</p>')
    sec4 = ('<h2>选型时还要确认的三件事</h2><ul><li>槽体容积与冷却方式：功率越大，槽液升温越快，需同步评估水冷或板换；</li>'
            '<li>挂具数量与上下料节拍：决定单挂面积是否会在旺季翻倍；</li><li>工艺是否需要反向脉冲与多段曲线，决定选标准型还是双极性定制型。</li></ul>'
            '<p>把工件图纸、材质、膜厚目标和节拍发给工程师，可获配置建议与分项报价；以上为示例算例，实际以技术协议为准。</p>')
    return kw, title, opening + sec1 + sec2 + sec3 + sec4, 'selection', COVER['model-30' if pw == '30kW' else ('lab' if pw == '20kW' else 'production')]


def g_bipolar(s, seed, suffix):
    mat, part, pw, area, j, v, f, duty, ratio, temp, thk = s[1], s[2], s[3], s[4], s[5], s[6], s[7], s[8], s[9], s[10], s[11]
    kw = '双极性脉冲微弧氧化电源'
    title = f'{part}为什么适合{kw}？正负脉冲比与反向电压这样调{suffix}'
    neg = round(float(v) * 0.28)
    opening = (f'<p>{mat}{part}形状复杂、棱角和深孔多，单极性电源只输出正向脉冲，容易在尖角处集中放电。'
               f'改用{kw}后，正负脉冲比可在 1:1–15:1 之间独立调节，下面给出 {pw} 双极性机型的调参思路。</p>')
    sec1 = (f'<h2>一、正负脉冲各干什么</h2><p>正向脉冲负责阳极氧化、生长陶瓷膜；反向脉冲在不接阴极的情况下给工件表面“松一口气”，'
            f'缓解尖角集中放电，促进膜层致密化。对{part}这类工件，负脉冲还能明显抑制局部烧蚀和温升。</p>')
    sec2 = ('<h2>二、参考参数窗口</h2>' + table(['项目', '参考设置', '说明'], [
        ['正向电压', f'0–{v} V', '恒压/恒流/恒功率可选，起弧段取 70%'],
        ['反向电压', f'0–{round(float(v) * 0.5)} V', f'起弧后先设 {neg} V，按膜层反应该区间内增减'],
        ['正负脉冲比', f'{ratio} 起调', '复杂件、厚膜可提高负向占比至 1:1'],
        ['正向占空比', f'{duty}%', '反向占空比固定 30%，与正向独立'],
        ['脉冲频率', f'{f} Hz', '30Hz–3kHz 可调，高频细化膜层'],
    ]))
    sec3 = (f'<h2>三、分阶段配置建议</h2><p>起弧段（约 3–5 min）以低正向占空比、较小反向电压起步，让放电点均匀铺开；'
            f'生长段把正向电压升到 {v} V 平台，正负脉冲比维持在 {ratio}，频率保持 {f} Hz；致密化段再把反向电压抬到 {neg} V 左右，'
            f'直到膜厚达到 {thk} μm。全程槽液温度建议不超过 {int(temp) + 5} ℃。</p>')
    sec4 = ('<h2>四、哪些情况不建议上双极性</h2><p>形状简单、工艺单一、预算敏感的普通铝件，单极性标准机型就足够；'
            '双极性更适合复杂结构件、深孔盲孔件、镁合金或钛合金，以及对外观和膜层一致性要求高的场合。'
            '实际配置以技术协议和打样结果为准。</p>')
    return kw, title, opening + sec1 + sec2 + sec3 + sec4, 'process', COVER['bipolar']


def g_cooling(s, seed, suffix):
    mat, part, pw, area, j, v, duty, temp, t = s[1], s[2], s[3], s[4], s[5], s[6], s[8], s[10], s[12]
    kw = '微弧氧化电源冷却'
    title = f'{pw} {kw}怎么配？{part}连续生产的温升账{suffix}'
    loss = {'20kW': 0.8, '30kW': 1.3, '50kW': 2.4, '100kW': 4.2}[pw]
    opening = (f'<p>{part}要连续走 {t} min 一挂、一天十几挂，{kw}和槽液温控就决定了节拍能不能稳住。'
               f'以 {pw} 电源、单挂 {area} dm²、占空比 {duty}% 的工况为例，算一算热量从哪里来、该怎么散。</p>')
    sec1 = (f'<h2>一、热量有两处来源</h2><p>一是电源本身：高频变换与输出整流损耗通常按额定功率的 5%–8% 估算，{pw} 机型满负荷发热约 {loss}–{round(loss * 1.5, 1)} kW。'
            f'二是槽液：微弧氧化大部分输入能量转化为热，工艺功率 {round(float(area) * float(j) * float(v) / 1000, 1)} kW 中约七成进入槽液，{t} min 就足以把数百升槽液推高数度。</p>')
    sec2 = ('<h2>二、冷却配置怎么选</h2>' + table(['功率段', '电源散热', '槽液温控建议'], [
        ['20kW', '强制风冷', f'实验室小槽，室温通风即可，槽温控制在 {temp}±2 ℃'],
        ['30kW', '强制风冷', '建议配冷水机或板式换热，连续生产每班测温'],
        ['50kW', '风冷，可选水冷', '连续生产线建议水冷，并配槽液温控联锁'],
        ['100kW/以上', '可选风冷+水冷', '必须做槽液冷却与电源水冷双回路，建议加板式换热'],
    ]))
    sec3 = (f'<h2>三、现场要盯的四个点</h2><ul><li>进风/出水温度：电源进风口温度不超过 40 ℃，环境温度 0–40 ℃；</li>'
            f'<li>滤网与风道：铝屑、蒸汽容易堵滤网，建议每周清理；</li>'
            f'<li>槽液温度：超过 {int(temp) + 5} ℃ 时保护应可靠动作，缺水保护联锁要接入；</li>'
            f'<li>湿度与绝缘：车间湿度高于 80% 时要留意柜内凝露风险。</li></ul>'
            '<p>冷却配置不是越大越好，而是要跟节拍匹配。能华机电可按现场槽体、车间环境给出风冷/水冷选型建议；实际配置以技术协议为准。</p>')
    return kw, title, opening + sec1 + sec2 + sec3, 'ops', COVER['high-power' if pw in ('100kW', '50kW') else 'model-30']


def g_energy(s, seed, suffix):
    mat, part, pw, area, j, v, duty, temp, t = s[1], s[2], s[3], s[4], s[5], s[6], s[8], s[10], s[12]
    kw = '微弧氧化电源能耗'
    title = f'{part}{kw}怎么算？单挂 {area} dm² 的电费与效率账{suffix}'
    p = round(float(area) * float(j) * float(v) / 1000, 2)
    kwh = round(p * int(t) / 60, 1)
    opening = (f'<p>报价时把电费算清，{mat}{part}的单件成本才有底。{kw}取决于工艺功率、占空比与运行时长，'
               f'下面用 {pw} 电源、单挂 {area} dm²、{t} min 一挂的工况算一笔账。</p>')
    sec1 = (f'<h2>一、单件耗电怎么估</h2><p>工艺功率 P = {area} × {j} × {v} ÷ 1000 ≈ {p} kW；'
            f'单挂运行 {t} min，理论耗电约 {kwh} kWh。实际上电源在起弧段并未满功率输出，'
            f'按峰值折算更准确的区间是 {round(kwh * 0.7, 1)}–{round(kwh * 1.1, 1)} kWh/挂，电费按当地工业电价乘一下即可。</p>')
    sec2 = ('<h2>二、钱主要花在哪</h2>' + table(['环节', '占比参考', '节能方向'], [
        ['成膜主反应', '约 55%–65%', '按合理电流密度运行，避免长期过功率'],
        ['槽液与线路发热', '约 20%–30%', '加大电缆线径、缩短走线、做好槽体保温'],
        ['电源变换损耗', '约 5%–8%', '选择高效率机型，减少空载与待机'],
        ['冷却系统', '约 5%–10%', '避免冷却过量，按节拍调档运行'],
    ]))
    sec3 = (f'<h2>三、三个容易忽略的省电细节</h2><ul><li>待机管理：午休与换班时把电源降回待机，不要让冷却与风机长时间满负荷空转；</li>'
            f'<li>挂具优化：挂满单挂面积，减少空挂，单位面积电耗可以下降一成以上；</li>'
            f'<li>功率因数与线路：三相 380V 进线，输入电压波动范围 ±15%，电压偏低会使电流增大、线损上升。</li></ul>'
            '<p>以上为按典型工况的估算，实际能耗与电价有关；需要按您的工件与节拍做详细测算，可联系工程师协助。</p>')
    return kw, title, opening + sec1 + sec2 + sec3, 'selection', COVER['turnkey' if pw == '100kW' else 'production']


TIPS = [
    '同一槽液连续多挂生产时，每挂之间补加纯水维持液位与浓度，比一次性加大补加量更稳。',
    '新槽液前 3–5 挂属于“养槽期”，参数可先按参考窗口下调 10%，待起弧均匀后再升回设定值。',
    '工件入槽前用纯水漂洗，避免把前处理残液带进微弧氧化槽，影响槽液电导率与成膜速率。',
    '挂具不用时及时冲洗并晾干，长期浸泡在槽液里的夹具接点更容易生成接触电阻。',
    '膜厚测厚片要取工件的平面、棱边、内孔三处，只测一面容易被“平均值”误导。',
    '夏季车间温度高，若槽液温度靠近上限，优先下调占空比而不是直接降电流密度。',
    '记录每挂的电压—时间曲线，比只记最终参数更能看出起弧是否正常、保护是否动作过。',
    '更换新批次材料时先做一件小样，确认起弧电压与膜层颜色后再批量上挂。',
    '电源柜与槽体之间保持足够距离，蒸汽与酸碱雾气是导致柜内元件腐蚀的常见原因。',
    '长时间停机后重新开机，先空载检查输出电压与冷却循环正常，再带载入槽。',
]


def g_fixture(s, seed, suffix):
    mat, part, pw, area, j, v = s[1], s[2], s[3], s[4], s[5], s[6]
    kw = '微弧氧化挂具设计'
    title = f'{part}批量生产的{kw}：接触点、装挂方式与电流分布{suffix}'
    opening = (f'<p>{mat}{part}上挂做 {pw} 线体时，{kw}往往比电源参数更影响良率。挂不牢、接不匀，再好的电源也只能“有力使不出”。'
               f'下面结合单挂 {area} dm²、{j} A/dm² 的工况讲清挂具的三件事。</p>')
    body = opening + (
        '<h2>一、接触点要“少而紧”</h2><p>铝件、镁件表面本身有氧化皮，挂点要选在非外观面、螺纹孔或工艺凸台处，'
        '采用弹性铜夹或点接触螺钉压紧，接触电阻控制在毫欧级。挂点松动时，电源面板显示电流正常，工件实际分到的电流却不足。</p>'
        '<h2>二、装挂看的是“有效面积”</h2><p>一挂多件时，件与件之间要留出放电和槽液循环的间距，避免相互遮挡。'
        f'单挂有效面积按 {area} dm² 估算电流，但若工件相互紧贴，实际暴露面积变小，电流密度会被动升高，棱角处就容易局部烧蚀。</p>'
        '<h2>三、挂具也要维护</h2><ul><li>每班检查夹点是否氧化、松动；</li><li>挂具氧化膜堆积后定期退膜再使用；</li>'
        '<li>主挂杆线径按最大电流选型，避免挂具本身发热。</li></ul>'
        '<p>挂具设计没有通用模板，建议提供工件图纸与上下料方式，由工艺人员协助出挂具示意；实际供货以技术协议为准。</p>')
    return kw, title, body, 'process', COVER['turnkey']


def g_electrolyte(s, seed, suffix):
    mat, part, pw, temp, t = s[1], s[2], s[3], s[10], s[12]
    kw = '微弧氧化槽液温度控制'
    title = f'{part}{kw}：{temp}℃ 窗口下电源与冷却怎么配合{suffix}'
    opening = (f'<p>微弧氧化槽液既是介质也是“散热器”，{mat}{part}生产中如果{kw}失守，膜层颜色、厚度甚至电源保护动作都会跟着波动。'
               f'以下结合 {pw} 机型、目标温度 {temp}℃ 的窗口说明如何配合。</p>')
    body = opening + (
        '<h2>一、为什么槽液温度这么关键</h2><p>温度偏低时起弧电压升高、成膜速度慢；温度偏高时膜层粗糙、孔隙率增大，'
        '严重时局部放电集中造成烧蚀。多数铝、镁、钛工艺把槽液温度控制在 20–35℃ 区间，具体随配方与材质调整。</p>'
        '<h2>二、热量从哪来，靠什么带走</h2><p>工艺功率中约七成转化为槽液热量。'
        f'以单挂 {t} min 的节拍计算，连续生产必须配冷水机或板式换热器；{pw} 及以上机型建议把槽液温控信号接入电源做联锁，'
        '超过上限自动降占空比或停机保护。</p>'
        '<h2>三、现场管理要点</h2><ul><li>每班至少两次实测槽液温度并记录；</li><li>搅拌与循环泵保持常开，避免槽内温差；</li>'
        '<li>蒸发补水用纯水，补加后充分循环再上挂。</li></ul>'
        '<p>槽液配方与温控方案需结合材质和膜层要求确定，可联系能华机电工艺工程师交流；实际参数以技术协议为准。</p>')
    return kw, title, body, 'app', COVER['model-50']


def g_pretreat(s, seed, suffix):
    mat, part, pw, thk = s[1], s[2], s[3], s[11]
    kw = '微弧氧化前处理工艺'
    title = f'{part}{kw}怎么做？决定 {thk}μm 膜层均匀度的第一步{suffix}'
    opening = (f'<p>很多{mat}{part}的膜层缺陷，其实在入槽之前就注定了。{kw}做得好不好，直接决定后面的电源参数能不能“照着曲线走”。'
               f'下面按 {pw} 线体的常见流程拆解。</p>')
    body = opening + (
        '<h2>一、除油：先去净，再谈别的</h2><p>压铸铝、机加工件表面常带脱模剂、切削液。采用碱性或中性脱脂剂加热浸泡，'
        '配合超声波或搅拌，水膜连续不断即视为除油到位。</p>'
        '<h2>二、碱蚀与酸洗出光</h2><p>碱蚀去掉自然氧化皮并轻微粗化表面，时间过长会造成尺寸损失与表面过腐蚀；'
        '酸洗出光后表面应呈均匀哑光。铝件碱蚀时间通常控制在数十秒到两分钟，压铸件要缩短并慎用强碱。</p>'
        '<h2>三、漂洗与入槽</h2><ul><li>碱蚀后先用热水再冷水漂洗；</li><li>最后一道用纯水漂洗，避免带入杂质离子；</li>'
        '<li>漂洗后尽快入槽，停放时间越长，表面再氧化越明显。</li></ul>'
        '<p>前处理是微弧氧化的“地基”，与电源波形、槽液配方需要一起调试；具体工艺请以打样结果与技术协议为准。</p>')
    return kw, title, body, 'app', COVER['production']


def g_inspect(s, seed, suffix):
    mat, part, pw, thk = s[1], s[2], s[3], s[11]
    kw = '微弧氧化膜层检测'
    title = f'{part}{kw}怎么做？膜厚、硬度、耐蚀与外观四查法{suffix}'
    opening = (f'<p>做完{mat}{part}的微弧氧化，不能只看“颜色对不对”。{kw}建议按膜厚、硬度、耐蚀、外观四项逐批记录，'
               f'以下以目标膜厚 {thk}μm、{pw} 批产工况为例说明。</p>')
    body = opening + (
        '<h2>一、膜厚：三点取样</h2><p>用涡流测厚仪在平面、棱边、内孔各取 3 点，取平均值并记录极差。'
        f'目标 {thk}μm 时，极差超过 20% 就要回查挂具接触、电流分布与工件间距。</p>'
        '<h2>二、硬度与耐蚀</h2><p>微弧氧化陶瓷层显微硬度常见在 HV 500–1500 区间，随材质与膜层结构变化；'
        '耐蚀可用盐雾或点滴试验做批次对比，重点关注棱角与挂点位置是否先出现腐蚀点。</p>'
        '<h2>三、外观与记录</h2><ul><li>颜色均匀、无明显烧蚀斑与挂灰；</li><li>每批留存膜厚、硬度、盐雾数据与当班电源参数；</li>'
        '<li>异常批次先对比参数曲线，再判断是前处理、槽液还是电源侧原因。</li></ul>'
        '<p>检测指标与抽检频次可按客户验收标准约定；以上为通用做法，具体以技术协议为准。</p>')
    return kw, title, body, 'app', COVER['lab']


GENRES = [g_params, g_trouble, g_select, g_bipolar, g_cooling, g_energy, g_fixture, g_electrolyte, g_pretreat, g_inspect]


def build(date_str, count=10):
    d = datetime.date.fromisoformat(date_str)
    day_idx = (d - datetime.date(2026, 12, 27)).days
    posts = []
    for k in range(count):
        n = day_idx * count + k
        genre = GENRES[(day_idx * 7 + k) % len(GENRES)]
        s = SCEN[(day_idx * count + k) % len(SCEN)]
        suffix = ROTA[(day_idx // 2) % len(ROTA)] if k >= 5 else ''
        seed = f'{date_str}#{k}'
        kw, title, body, cat_key, cover = genre(s, seed, suffix)
        tip = pick(seed + 'tip', TIPS)
        body += f'<h2>工程师提示</h2><p>{tip}</p>'
        slug = f'{genre.__name__[2:]}-{s[0]}-{d.strftime("%Y%m%d")}'
        key = f'mao-{slug}'.replace('_', '-')
        excerpt = body.split('</p>')[0].replace('<p>', '')[:110].rstrip('；，。') + '…'
        posts.append({
            'key': key, 'title': title, 'crumb': title[:22],
            'seo_title': (title[:22] + '_微弧氧化电源'),
            'desc': excerpt, 'keywords': f'{kw},{kw}选型,微弧氧化电源参数,NHWYDM', 'cat_key': cat_key,
            'excerpt': excerpt, 'banner_sub': excerpt[:48], 'cover': cover,
            'body': body, 'product': 'products/', 'kw': kw,
        })
    return posts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--date', default=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime('%Y-%m-%d'))
    ap.add_argument('--count', type=int, default=10)
    ap.add_argument('--out', default='')
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()
    out = a.out or os.path.join(HERE, 'queue', a.date + '.json')
    if os.path.exists(out) and not a.force:
        print('队列已存在，跳过生成:', out); return 0
    posts = build(a.date, a.count)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(posts, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'生成 {len(posts)} 篇 → {out}')
    for p in posts:
        assert p['kw'] in p['title'], p['title']
        first = p['body'].split('</p>')[0]
        assert p['kw'] in first or p['kw'][:6] in first, (p['kw'], first[:60])
        print(' -', p['cat_key'], '|', p['title'])
    return 0


if __name__ == '__main__':
    sys.exit(main())