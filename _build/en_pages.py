# -*- coding: utf-8 -*-
"""英文站（/en）：首页、产品、应用/行业、技术、选型、服务、案例、博客、关于与联系。"""
import site_core as C
import templates as T
from icons import icon

BG = 'assets/img/bg/bg-banner.jpg'


def _page(rel, key, nav, title, desc, keywords, kicker, h1, sub, crumbs, content,
          schema=None, pid=None, priority='0.7', changefreq='monthly', pair=None, imgs=None, og_type=None, og_image=None, extra=None):
    p = {
        'lang': 'en', 'rel': rel, 'key': key, 'nav': nav, 'title': title, 'desc': desc, 'keywords': keywords,
        'banner': {'kicker': kicker, 'title': h1, 'sub': sub, 'bg': BG, 'imgs': imgs or []},
        'crumbs': crumbs, 'content': content, 'schema': schema or [],
        'priority': priority, 'changefreq': changefreq, 'pair': pair,
    }
    if pid:
        p['pid'] = pid
    if og_type:
        p['og_type'] = og_type
    if og_image:
        p['og_image'] = og_image
    if extra:
        p.update(extra)
    return p


def _en_series_intro(key):
    data = {
        'lab': {
            'name': 'Laboratory R&D Type', 'sub': 'NHWYDM-L · 20–30 kW', 'img': 'assets/img/products/lab.webp',
            'lead': 'A compact, wide-range micro-arc oxidation power supply for universities, research institutes and corporate R&D centres. Positive 0–750 V and negative 0–250 V output, 30 Hz–3 kHz pulse frequency and touch-screen controlled multi-stage recipes make process development repeatable.',
            'bullets': ['20 kW (0–20 A) and 30 kW (0–30 A) standard models', 'Constant voltage / constant current / constant power modes', 'Multi-stage recipe storage and data-friendly operation', 'Optional bipolar configuration for process comparison'],
            'faq': [('What area can a 20 kW lab power supply handle?', 'At 10 A/dm², 650 V with 20% margin, 20 kW covers roughly 1.5 dm² per rack; 30 kW covers roughly 2.5 dm². Actual values depend on material and current density.'),
                    ('Can I upgrade a lab model to bipolar?', 'Bipolar output requires a negative power stage and independent control; it is better specified at order as an NHWYDM-B configuration.')],
        },
        'production': {
            'name': 'Standard Production Type', 'sub': 'NHWYDM · 20–100 kW', 'img': 'assets/img/products/production.webp',
            'lead': 'The NHWYDM series is the workhorse for production lines: 20, 30, 50 and 100 kW models with 0–750 V positive / 0–250 V negative output, DSP + PLC + touch screen control and complete protection for repeatable batch production.',
            'bullets': ['20 / 30 / 50 / 100 kW, positive current 0–20 / 30 / 50 / 100 A', 'Square-wave pulse, frequency 30 Hz–3 kHz, duty cycle up to 70%', 'Regulation accuracy ≤ 1%, soft start 1 s', 'Forced air cooling (50 kW water cooling optional, 100 kW air + water optional)'],
            'faq': [('Which model should I choose for 2 dm²?', 'At 10 A/dm² and 650 V, 2 dm² needs about 20 A / 13 kW; with margin a 30 kW model (NHWYDM750-30) is a safe choice.'),
                    ('Is single-phase 220 V input possible?', 'The standard input is 3-phase 380 V ±15%, 50/60 Hz. Single-phase 220 V can be customised for laboratory models.')],
        },
        'high-power': {
            'name': 'High-Power Line Type', 'sub': 'NHWYDM-H · 120–300 kW', 'img': 'assets/img/products/high-power.webp',
            'lead': 'For large parts and continuous lines, the NHWYDM-H series delivers 120, 240 or 300 kW with forced air + water cooling, multi-stage recipes and external interlocks to the bath, cooling and exhaust systems.',
            'bullets': ['120 / 240 / 300 kW output, 0–750 V positive, 0–250 V negative', 'Combined air + water cooling for continuous duty', 'Multi-stage recipe management and historical curves', 'External interlock ready for temperature, flow and pump signals'],
            'faq': [('Do high-power models need water cooling?', 'Yes. 120–300 kW models use combined air + water cooling; site chilled water conditions are confirmed before order.'),
                    ('Can one power supply drive two baths?', 'It can be evaluated with a switching arrangement, but most lines prefer one power supply per bath for independent recipes and availability.')],
        },
        'bipolar': {
            'name': 'Bipolar Pulse Custom Type', 'sub': 'NHWYDM-B · 20–300 kW', 'img': 'assets/img/products/bipolar.webp',
            'lead': 'NHWYDM-B adds an independently adjustable negative pulse to the positive pulse: positive 0–750 V, negative 0–250 V and a positive/negative ratio of 1:1–15:1. It is designed for complex parts, magnesium and titanium alloys and denser, more uniform coatings.',
            'bullets': ['Positive / negative amplitude, width and ratio independently adjustable', 'Positive/negative ratio 1:1–15:1 (customisable)', 'Frequency 30 Hz–3 kHz, duty cycle up to 70%', '20–300 kW configurations with air or water cooling'],
            'faq': [('When is bipolar worth the extra cost?', 'Complex shapes, magnesium or titanium parts, high-end appearance and dense coatings benefit most; validate with a side-by-side coupon test first.'),
                    ('Does the negative pulse reduce growth rate?', 'Depending on energy, the growth rate can drop slightly, while the process window becomes wider and burning is easier to control.')],
        },
        'turnkey': {
            'name': 'Turnkey Systems', 'sub': 'MAO-T · Power + Bath + Cooling + Control', 'img': 'assets/img/products/turnkey.webp',
            'lead': 'A complete micro-arc oxidation cell: power supply, PP tank, cooling and temperature control, agitation, exhaust connection, control and interlocks, installation and training. One responsibility from design to acceptance.',
            'bullets': ['Power supply, tank, cooling, agitation and exhaust integrated', 'Temperature and flow interlocks with the power supply', 'Layout, piping and electrical design coordinated', 'Installation, commissioning, training and acceptance support'],
            'faq': [('Can you integrate with our existing tank?', 'Yes. We review the tank, cathode arrangement, cooling and cabling, then propose a retrofit scope or a new cell.'),
                    ('What site information is needed?', 'Power capacity, floor area, water supply and drainage, exhaust conditions and production rhythm.')],
        },
        'custom': {
            'name': 'Custom Solutions', 'sub': 'OEM / ODM', 'img': 'assets/img/products/custom.webp',
            'lead': 'Non-standard voltage, current, waveform, frequency, communication, enclosure or cooling requirements are engineered against a technical agreement. Typical projects include special voltage ranges, multi-channel outputs and integration with existing lines.',
            'bullets': ['Special output voltage / current / waveform ranges', 'RS485, industrial bus or upper-computer integration', 'Enclosure, cooling and protection class customisation', 'OEM / ODM co-development with NDAs'],
            'faq': [('What is the lead time for custom units?', 'It depends on scope and component lead time; drawing review, factory testing and shipping milestones are fixed in the technical agreement.'),
                    ('Do you sign NDAs?', 'Yes, we can sign a mutual NDA before receiving drawings and process details.')],
        },
    }
    return data[key]


def _en_products():
    pages = []
    # Overview
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">NH POWER builds micro-arc oxidation (MAO) power supplies from 20 kW to 300 kW: laboratory models for process development, standard production models, high-power line models, bipolar pulse models, turnkey cells and custom solutions. Every unit offers positive 0–750 V and negative 0–250 V output with constant voltage, constant current and constant power control.</p>
    {T.series_tabs(lang='en')}
    {T.series_grid(lang='en')}
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">STANDARD MODELS</div><h2>NHWYDM750 Series at a Glance</h2></div>
    {T.data_table(['Model', 'Rated power', 'Positive voltage', 'Negative voltage', 'Positive current', 'Cooling', 'Typical use'], [
        ['NHWYDM750-20', '20 kW', '0–750 V', '0–250 V', '0–20 A', 'Forced air', 'Lab / pilot line'],
        ['NHWYDM750-30', '30 kW', '0–750 V', '0–250 V', '0–30 A', 'Forced air', 'R&amp;D / small batch'],
        ['NHWYDM750-50', '50 kW', '0–750 V', '0–250 V', '0–50 A', 'Forced air (water optional)', 'Standard production line'],
        ['NHWYDM750-100', '100 kW', '0–750 V', '0–250 V', '0–100 A', 'Forced air / air + water', 'Large parts / volume line'],
    ], first_col_header=True)}
    <p class="table-note">Actual supply is subject to the signed technical agreement.</p>
  </div>
</section>
{T.cta('Not sure which model fits your parts?', 'Send part material, dimensions and target coating thickness; our engineers reply within one business day with a configuration proposal.', [('Request a Quote', 'en/inquiry/', 'primary'), ('Open the Calculator', 'en/selection/calculator/', 'ghost-light')])}'''
    pages.append(_page('en/products/', 'en-products', 'products', 'Micro-Arc Oxidation Power Supply 20–300 kW | NH POWER', 'Micro-arc oxidation power supplies from 20 kW to 300 kW: lab, standard production, high-power, bipolar pulse, turnkey and custom solutions. 0–750 V positive / 0–250 V negative output.', 'micro arc oxidation power supply, MAO power supply, plasma electrolytic oxidation power supply, bipolar pulse power supply', 'PRODUCTS', 'Micro-Arc Oxidation Power Supplies', '20–300 kW, positive 0–750 V / negative 0–250 V, 30 Hz–3 kHz pulse, CV/CC/CP control, bipolar and turnkey options.', [('Products', None)], content, priority='0.9', pair='products/', imgs=['assets/img/products/model-50.webp', 'assets/img/products/production.webp']))
    # Series
    for key in ['lab', 'production', 'high-power', 'bipolar', 'turnkey', 'custom']:
        d = _en_series_intro(key)
        rel = f'en/products/{key}/'
        if key in ('lab', 'production', 'high-power'):
            models_html = T.data_table(['Model', 'Rated power', 'Positive current', 'Cooling', 'Typical use'], [
                [m['model'], m['power'], m['ipos'], m['cool_en'], m['scene_en']] for m in C.MODELS
            ], first_col_header=True)
        else:
            models_html = T.data_table(['Configuration', 'Range', 'Key points'], [
                ['Rated power', '20–300 kW', 'Matched to rack area and current density'],
                ['Voltage', '0–750 V positive / 0–250 V negative', 'Wide range for different materials and coating thickness'],
                ['Pulse', '30 Hz–3 kHz, duty up to 70%', 'Positive/negative ratio 1:1–15:1 for bipolar models'],
                ['Cooling', 'Forced air / air + water', 'Selected by duty cycle and site conditions'],
            ], first_col_header=True)
        faq_html = T.faq_list(d['faq'], lang='en', open_first=True)
        content = f'''
<section class="section">
  <div class="container">
    <div class="product-hero">
      <div class="ph-media"><img src="{{{{{d['img']}}}}}" alt="{d['name']}" width="480" height="500"></div>
      <div class="ph-info">
        <div class="ph-model-tag">{d['sub']}</div>
        <div class="ph-title">{d['name']}</div>
        <p class="ph-lead">{d['lead']}</p>
        <div class="ph-quick">{T.checklist(d['bullets'], cols=1)}</div>
        <div class="ph-actions"><a class="btn btn-primary" href="{{{{en/inquiry/}}}}">Request a Quote</a><a class="btn btn-ghost" href="{{{{en/service/sample/}}}}">Free Sampling</a></div>
        <p class="ph-note">Actual supply is subject to the signed technical agreement.</p>
      </div>
    </div>
    <div class="section-head" style="margin-top:34px"><div class="kicker">CONFIGURATION</div><h2>Typical configurations</h2></div>
    {models_html}
    <div class="section-head" style="margin-top:44px"><div class="kicker">TECHNICAL DATA</div><h2>Common technical specifications</h2></div>
    {T.spec_table(C.COMMON_SPEC_ROWS_EN)}
    <div class="section-head" style="margin-top:44px"><div class="kicker">FAQ</div><h2>{d['name']} FAQ</h2></div>
    {faq_html}
  </div>
</section>
{T.cta('Discuss your application with an engineer', 'Send your part drawings and production target, and receive a configuration proposal within one business day.', [('Request a Quote', 'en/inquiry/', 'primary'), ('All Products', 'en/products/', 'ghost-light')])}'''
        pages.append(_page(rel, 'en-prod-' + key, 'products', f"{d['name']} Micro-Arc Oxidation Power Supply | NH POWER", d['lead'][:150], f'{d["name"]}, MAO power supply, micro arc oxidation power supply', 'PRODUCTS · ' + d['sub'], d['name'], d['sub'] + ' · ' + d['lead'][:90] + '.', [('Products', 'products/'), (d['name'], None)], content, schema=[T.faq_schema(d['faq'], 'en')], priority='0.85', pair=f'products/{key}/', imgs=[d['img']]))
    # Compare
    rows = [[m['model'], m['power'], m['vpos'], m['vneg'], m['ipos'], m['cool_en'], m['scene_en']] for m in C.MODELS]
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">Compare the four standard NHWYDM750 models. All models share the same 0–750 V positive / 0–250 V negative output, 30 Hz–3 kHz pulse frequency, DSP + PLC + touch screen control and ≤1% regulation accuracy; the main differences are rated power, maximum current and cooling.</p>
    {T.data_table(['Model', 'Rated power', 'Positive voltage', 'Negative voltage', 'Positive current', 'Cooling', 'Typical use'], rows, first_col_header=True)}
    <p class="table-note">Actual supply is subject to the signed technical agreement. 120–300 kW and bipolar configurations are available on request.</p>
    <h2 style="font-size:24px;margin:36px 0 14px">Common technical specifications</h2>
    {T.spec_table(C.COMMON_SPEC_ROWS_EN)}
    <h2 style="font-size:24px;margin:36px 0 14px">Rough area guide (at 10 A/dm², 650 V, 20% margin)</h2>
    {T.data_table(['Model', 'Approximate coating area per rack'], [['NHWYDM750-20', '≈ 1.5 dm²'], ['NHWYDM750-30', '≈ 2.5 dm²'], ['NHWYDM750-50', '≈ 4.0 dm²'], ['NHWYDM750-100', '≈ 8.0 dm²']], first_col_header=True)}
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px"><a class="btn btn-primary" href="{{{{en/inquiry/}}}}">Request a Quote</a><a class="btn btn-ghost" href="{{{{en/selection/calculator/}}}}">Open the Calculator</a><a class="btn btn-ghost" href="{{{{en/selection/guide/}}}}">Selection Guide</a></div>
  </div>
</section>
{T.cta('Need a model above 100 kW?', 'NHWYDM-H 120–300 kW and NHWYDM-B bipolar models are configured per project.', [('Contact Engineering', 'en/contact/', 'primary'), ('High-Power Type', 'en/products/high-power/', 'ghost-light')])}'''
    pages.append(_page('en/products/compare/', 'en-products-compare', 'products', 'Micro-Arc Oxidation Power Supply Model Comparison (20/30/50/100 kW) | NH POWER', 'Compare NHWYDM750-20, -30, -50 and -100 micro-arc oxidation power supplies: power, voltage, current, cooling, typical use and approximate coating area.', 'MAO power supply comparison, micro arc oxidation power supply models, NHWYDM750', 'PRODUCTS · COMPARE', 'Model Comparison', 'Four standard models side by side: power, current, cooling and approximate coating area.', [('Products', 'products/'), ('Model Comparison', None)], content, priority='0.8', pair='products/compare/', imgs=['assets/img/products/model-30.webp']))
    # Models
    for m in C.MODELS:
        rel = 'en/products/' + m['key'] + '/'
        spec_rows = [('Rated power', m['power']), ('Max positive current', m['ipos']), ('Cooling', m['cool_en']), ('Typical use', m['scene_en'])] + C.COMMON_SPEC_ROWS_EN
        area = {'nhwydm750-20': '≈ 1.5 dm²', 'nhwydm750-30': '≈ 2.5 dm²', 'nhwydm750-50': '≈ 4.0 dm²', 'nhwydm750-100': '≈ 8.0 dm²'}[m['key']]
        content = f'''
<section class="section">
  <div class="container">
    <div class="product-hero">
      <div class="ph-media"><img src="{{{{{m['img']}}}}}" alt="{m['model']} micro-arc oxidation power supply" width="480" height="500"></div>
      <div class="ph-info">
        <div class="ph-model-tag">{m['model']} · {m['power']}</div>
        <div class="ph-title">{m['model']} Micro-Arc Oxidation Power Supply</div>
        <p class="ph-lead">{m['summary_en']}</p>
        <div class="ph-quick">{T.checklist([f"{m['power']} rated power, positive {m['ipos']}, negative 0–250 V", '0–750 V positive output, continuously adjustable', 'CV / CC / CP modes, soft start 1 s, accuracy ≤ 1%', f"Cooling: {m['cool_en']}", f"Approximate coating area per rack: {area} (at 10 A/dm², 650 V, 20% margin)"], cols=1)}</div>
        <div class="ph-actions"><a class="btn btn-primary" href="{{{{en/inquiry/}}}}">Request a Quote</a><a class="btn btn-ghost" href="{{{{en/products/compare/}}}}">Compare Models</a></div>
        <p class="ph-note">Actual supply is subject to the signed technical agreement.</p>
      </div>
    </div>
    <div class="section-head" style="margin-top:30px"><div class="kicker">SPECIFICATIONS</div><h2>Technical data</h2></div>
    {T.spec_table(spec_rows)}
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">RELATED</div><h2>Other models and resources</h2></div>
    {T.cards_grid([T.icon_card(o.get('icon', 'bolt'), o['model'], f"{o['power']} · {o['ipos']} · {o['scene_en']}", 'en/products/' + o['key'] + '/', 'View details') for o in C.MODELS if o['key'] != m['key']], 3)}
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px"><a class="btn btn-ghost" href="{{{{en/products/}}}}">All Products</a><a class="btn btn-ghost" href="{{{{en/selection/guide/}}}}">Selection Guide</a><a class="btn btn-ghost" href="{{{{en/selection/calculator/}}}}">Calculator</a></div>
  </div>
</section>'''
        prod_schema = {'@context': 'https://schema.org', '@type': 'Product', 'name': f"{m['model']} Micro-Arc Oxidation Power Supply", 'description': m['summary_en'], 'brand': {'@type': 'Brand', 'name': 'NH POWER'}, 'manufacturer': {'@id': C.BASE_URL + '/#organization'}, 'image': C.BASE_URL + '/' + m['img'], 'url': T.url_for(rel), 'category': 'Micro-arc oxidation power supply'}
        pages.append(_page(rel, 'en-model-' + m['key'], 'products', f"{m['model']} {m['power']} Micro-Arc Oxidation Power Supply | NH POWER", f"{m['model']}: {m['power']}, positive 0–750 V / negative 0–250 V, positive current {m['ipos']}, {m['cool_en']}. {m['summary_en']}", f"{m['model']}, {m['power']} micro arc oxidation power supply, MAO power supply", f"MODEL · {m['model']}", m['model'], f"{m['power']} · {m['ipos']} · {m['cool_en']}", [('Products', 'products/'), (m['model'], None)], content, schema=[prod_schema], priority='0.85', pair='products/' + m['key'] + '/', imgs=[m['img']]))
    return pages


def _en_apps():
    pages = []
    mats = {
        'aluminum': ('Aluminum Alloy', 'assets/img/products/production.webp', 'Aluminum is the most widely used substrate for micro-arc oxidation. The process forms an in-situ ceramic oxide layer (mainly Al₂O₃) with high hardness, corrosion resistance and electrical insulation, suitable for profiles, heat sinks, castings and machined parts.',
                     [['Current density', '8–20 A/dm²'], ['Voltage platform', '450–700 V'], ['Frequency', '50–2000 Hz'], ['Duty cycle', '10%–60%'], ['Electrolyte temperature', '10–35 °C'], ['Typical thickness', '10–60 μm']],
                     ['6063 / 6061 extrusions, ADC12 / A356 castings', 'Heat sinks, housings, frames, automotive parts', 'Hard anodizing replacement when higher hardness and corrosion resistance are needed']),
        'magnesium': ('Magnesium Alloy', 'assets/img/products/bipolar.webp', 'Magnesium alloys are lightweight but prone to corrosion. Micro-arc oxidation produces a ceramic coating that protects the substrate and is often used as a base for painting or electrophoresis. Thin-wall magnesium parts need low initial current and gentle staged voltage rise to avoid burning.',
                     [['Current density', '5–15 A/dm²'], ['Voltage platform', '350–600 V'], ['Frequency', '100–1000 Hz'], ['Duty cycle', '10%–40%'], ['Cooling & agitation', '15–30 °C'], ['Typical thickness', '5–30 μm']],
                     ['AZ91D / AM60 die castings, wrought magnesium', 'Laptops, phones, drones and lightweight housings', 'Low-current start at 5–8 A/dm² with staged voltage rise; bipolar negative pulse is recommended']),
        'titanium': ('Titanium Alloy', 'assets/img/products/custom.webp', 'Micro-arc oxidation of titanium alloys (e.g. TC4 / Ti-6Al-4V) produces a TiO₂-based ceramic layer for wear resistance, corrosion protection and surface modification. It is used on medical instruments, implants, aerospace parts and decorative hardware; multi-point titanium racks help uniform current distribution.',
                      [['Current density', '8–20 A/dm²'], ['Voltage platform', '450–700 V'], ['Frequency', '100–2000 Hz'], ['Duty cycle', '10%–50%'], ['Electrolyte temperature', '10–35 °C'], ['Typical thickness', '5–40 μm']],
                      ['TC4 / Ti-6Al-4V, pure titanium', 'Surgical instruments, implants, aerospace and decorative parts', 'Bipolar pulse and multi-stage recipes help coating uniformity on complex shapes']),
    }
    for key, (name, img, lead, rows, bullets) in mats.items():
        faq = [(f'What MAO parameters are typical for {name.lower()}?', 'See the reference table above. These are starting windows, not a fixed recipe; confirm by sampling your actual parts.'),
               ('Can you help with sampling?', 'Yes. Send 2–3 typical parts and we will run a free sampling trial and report the coating result and recommended configuration.')]
        content = f'''
<section class="section">
  <div class="container">
    <div class="two-col">
      <div class="prose">
        <p class="page-lead">{lead}</p>
        <h2>Reference process window</h2>
        {T.data_table(['Parameter', 'Typical range'], rows, first_col_header=True)}
        <p class="table-note">Reference values only; actual results depend on alloy grade, electrolyte and fixturing.</p>
        <h2>Typical parts and notes</h2>
        {T.checklist(bullets, cols=1)}
        <h2>FAQ</h2>
        {T.faq_list(faq, lang='en', open_first=True)}
      </div>
      <aside class="side-card blue">
        <h3>Free sampling for {name.lower()}</h3>
        <p>Send 2–3 typical parts; we evaluate coating appearance, thickness and burning risk, then recommend the power configuration.</p>
        <p style="margin-top:10px">Tel: <a href="tel:{C.TEL}">{C.TEL}</a><br>WhatsApp / WeChat: <a href="tel:{C.MOBILE}">{C.MOBILE_DISPLAY_EN}</a></p>
        <div style="margin-top:14px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-white btn-sm" href="{{{{en/inquiry/}}}}">Request Sampling</a></div>
      </aside>
    </div>
  </div>
</section>
{T.cta('Talk to an engineer about your parts', 'Send drawings or samples and production targets; we reply within one business day.', [('Request a Quote', 'en/inquiry/', 'primary'), ('Applications Overview', 'en/applications/', 'ghost-light')])}'''
        pages.append(_page(f'en/applications/{key}/', 'en-app-' + key, 'applications', f'{name} Micro-Arc Oxidation — Process Window & Power Supply | NH POWER', f'Micro-arc oxidation for {name.lower()}: benefits, typical process window, typical parts and power supply recommendations from NH POWER.', f'{name} micro arc oxidation, MAO {name.lower()} power supply, micro arc oxidation parameters', 'APPLICATIONS · MATERIAL', f'{name} Micro-Arc Oxidation', f'Ceramic coating for {name.lower()} parts: process window, typical applications and power supply configuration.', [('Applications', 'applications/'), (name, None)], content, schema=[T.faq_schema(faq, 'en')], priority='0.85', pair=f'applications/{key}/', imgs=[img]))
    # Overview
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">Micro-arc oxidation works on valve metals — aluminium, magnesium, titanium, zirconium and similar alloys. The right power supply depends on the material, part geometry and coating target. Start with your substrate below, or contact us with your drawings.</p>
    {T.cards_grid([T.icon_card('layers', 'Aluminum Alloy', 'Profiles, heat sinks, castings and machined parts: hard, corrosion-resistant ceramic coating.', 'en/applications/aluminum/', 'Learn more'), T.icon_card('shield', 'Magnesium Alloy', 'Corrosion protection for lightweight magnesium parts with low-current start and staged rise.', 'en/applications/magnesium/', 'Learn more'), T.icon_card('award', 'Titanium Alloy', 'Surface modification and colouring for medical, aerospace and decorative titanium parts.', 'en/applications/titanium/', 'Learn more')], 3)}
    <div class="section-head" style="margin-top:48px"><div class="kicker">INDUSTRIES</div><h2>Industries we serve</h2></div>
    {T.cards_grid([T.icon_card(a['icon'], a['en'], a['desc_en'], a['href_en'], 'View details') for a in C.APPLICATIONS_LIST[3:]], 3)}
  </div>
</section>
{T.cta('Not sure if your part can be treated?', 'Send 2–3 samples for a free trial; we report the coating result and recommended power supply.', [('Request Free Sampling', 'en/service/sample/', 'primary'), ('Request a Quote', 'en/inquiry/', 'ghost-light')])}'''
    pages.append(_page('en/applications/', 'en-apps', 'applications', 'Micro-Arc Oxidation Applications — Aluminum, Magnesium, Titanium | NH POWER', 'Micro-arc oxidation applications by material and industry: aluminum, magnesium and titanium alloys for aerospace, automotive, 3C electronics, medical and general industry.', 'micro arc oxidation applications, MAO aluminum magnesium titanium, MAO power supply applications', 'APPLICATIONS', 'Applications & Industries', 'Aluminum, magnesium and titanium alloys for aerospace, automotive, 3C electronics, medical devices and general industry.', [('Applications', None)], content, priority='0.9', pair='applications/', imgs=['assets/img/products/production.webp']))
    inds = {
        'aerospace': ('Aerospace', 'plane', 'Lightweight aluminium, magnesium and titanium structural parts need reliable wear and corrosion protection. MAO ceramic coatings are hard, adherent and electrically insulating, supporting surface protection of components such as brackets, housings and interior fittings.'),
        'automotive': ('Automotive & EV', 'car', 'Aluminium heat sinks, wheels, structural castings and magnesium components benefit from MAO for corrosion resistance, wear protection and insulation. Power supplies from 50 kW to 300 kW support batch and line production with repeatable recipes.'),
        '3c-electronics': ('3C Electronics', 'chip', 'Magnesium and aluminium housings for laptops, phones, wearables and drones require a premium finish with protection. Bipolar pulse and staged recipes help achieve uniform, fine coatings on thin walls and complex shapes.'),
        'medical': ('Medical Devices', 'medical', 'Titanium surgical instruments and implants use MAO surface modification for wear resistance and bio-interface properties. Recipes, records and reproducible output are important; validation and regulatory compliance remain the customer responsibility.'),
        'general-industrial': ('General Industry', 'gear', 'Hardware, molds, textile machinery parts and other aluminium or magnesium components use MAO when conventional anodizing does not provide enough hardness, wear resistance or corrosion protection.'),
    }
    for key, (name, ico, lead) in inds.items():
        content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:900px">
      <p class="page-lead">{lead}</p>
      <h2>How we support this industry</h2>
      {T.checklist(['Free sampling with your typical parts', 'Power configuration by part area, geometry and tact time', 'Standard 20–100 kW, high-power 120–300 kW and bipolar 20–300 kW options', 'Bipolar pulse and multi-stage recipes for complex or thin-wall parts', 'Turnkey cells and retrofit of existing lines', 'Installation, training, acceptance and after-sales support'], cols=2)}
      <h2>Recommended configurations</h2>
      {T.data_table(['Need', 'Recommended series', 'Power'], [['R&D / process validation', 'NHWYDM-L Laboratory R&D Type', '20–30 kW'], ['Batch production', 'NHWYDM Standard Production Type', '50–100 kW'], ['Large parts / continuous line', 'NHWYDM-H High-Power Line Type', '120–300 kW'], ['Complex parts / magnesium / titanium', 'NHWYDM-B Bipolar Pulse Type', '20–300 kW']], first_col_header=True)}
      <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:22px"><a class="btn btn-primary" href="{{{{en/inquiry/}}}}">Request a Quote</a><a class="btn btn-ghost" href="{{{{en/service/sample/}}}}">Free Sampling</a><a class="btn btn-ghost" href="{{{{en/applications/}}}}">All Applications</a></div>
    </div>
  </div>
</section>'''
        pages.append(_page(f'en/industries/{key}/', 'en-ind-' + key, 'applications', f'Micro-Arc Oxidation for {name} | NH POWER', f'MAO power supply solutions for {name.lower()}: {lead[:120]}', f'MAO power supply {name.lower()}, micro arc oxidation {name.lower()}', 'INDUSTRIES', f'Micro-Arc Oxidation for {name}', lead[:110] + '.', [('Applications', 'applications/'), (name, None)], content, priority='0.8', pair=f'industries/{key}/', imgs=['assets/img/products/production.webp']))
    return pages


def _en_tech():
    pages = []
    # hub
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">Micro-arc oxidation is not simply "high voltage in a bath": the load changes as the coating grows, and the process window spans voltage, current, frequency and pulse waveform. These guides explain the fundamentals and the tools to select the right power supply.</p>
    {T.cards_grid([T.icon_card('book', 'Working Principle', 'Plasma discharge, four stages and in-situ ceramic growth.', 'en/technology/principle/', 'Read more'), T.icon_card('ruler', 'Key Parameters', 'Voltage, current density, frequency, duty cycle and bipolar ratio.', 'en/technology/parameters/', 'Read more'), T.icon_card('pulse', 'Bipolar vs Unipolar', 'Waveform difference, coating impact and when bipolar pays off.', 'en/technology/bipolar-vs-unipolar/', 'Read more'), T.icon_card('layers', 'MAO vs Anodizing', 'Principle, coating, hardness, colour, cost and selection advice.', 'en/technology/mao-vs-anodizing/', 'Read more'), T.icon_card('chart', 'Process Reference', 'Typical parameter windows for aluminum, magnesium and titanium.', 'en/technology/process-reference/', 'Read more'), T.icon_card('target', 'Selection Guide', 'Five steps from part area to power configuration.', 'en/selection/guide/', 'Read more')], 3)}
    <div style="margin-top:24px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-primary" href="{{{{en/selection/guide/}}}}">Selection Guide</a><a class="btn btn-ghost" href="{{{{en/selection/calculator/}}}}">Online Calculator</a><a class="btn btn-ghost" href="{{{{en/selection/pricing/}}}}">Pricing Guide</a><a class="btn btn-ghost" href="{{{{en/faq/}}}}">FAQ</a></div>
  </div>
</section>
{T.cta('Need a process starting point?', 'Tell us the material, coating target and part geometry; we reply within one business day.', [('Request a Quote', 'en/inquiry/', 'primary'), ('Free Sampling', 'en/service/sample/', 'ghost-light')])}'''
    pages.append(_page('en/technology/', 'en-tech', 'technology', 'MAO Technology & Selection Knowledge Center | NH POWER', 'Micro-arc oxidation principles, key parameters, bipolar vs unipolar, MAO vs anodizing, process reference, selection guide, calculator and FAQ.', 'micro arc oxidation principle, MAO parameters, MAO selection, bipolar pulse', 'TECHNOLOGY & SELECTION', 'Technology & Selection', 'From principle to parameters, from calculation to process window — practical MAO know-how.', [('Technology', None)], content, priority='0.85', pair='technology/', imgs=['assets/img/products/model-50.webp']))

    # principle
    faq = [('Is MAO the same as PEO?', 'Yes. Micro-Arc Oxidation (MAO) and Plasma Electrolytic Oxidation (PEO) refer to the same class of process.'),
           ('Why not use a normal DC supply?', 'MAO needs 350–750 V, fast current limiting and pulsed output; the load changes sharply before and after ignition, so a normal DC supply can trip or damage parts.')]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:900px">
      <p class="page-lead">Micro-arc oxidation (MAO) grows an in-situ ceramic oxide layer on valve metals such as aluminium, magnesium and titanium. In an electrolyte under high-voltage pulses, micro-discharges occur on the part surface; the localized high temperature and pressure oxidize and sinter the surface into a ceramic coating bonded to the substrate.</p>
      <h2>Four stages of the process</h2>
      {T.data_table(['Stage', 'What happens', 'Coating change', 'Power supply focus'], [
          ['1. Anodic oxidation', 'Voltage rises quickly; fine bubbles form uniformly', 'Thin dense initial oxide film', 'Constant-current limiting + soft start'],
          ['2. Spark discharge', 'Initial film breaks down; dense fine sparks appear', 'Porous structure starts; coating grows', 'Control current density and voltage rise rate'],
          ['3. Micro-arc discharge', 'Larger bright arcs with crackling sound', 'Rapid growth of ceramic layer (porous + dense layers)', 'CV/CC, frequency, duty cycle, bath temperature'],
          ['4. Arc extinction', 'Arcs become sparse and extinguish; current drops', 'Coating becomes complete and dense', 'Staged current ramp-down to avoid cracking'],
      ], first_col_header=True)}
      <h2>Coating structure</h2>
      <ul><li><strong>Outer porous layer:</strong> rough and porous; can be sealed, painted or used as a paint base.</li><li><strong>Inner dense layer:</strong> governs corrosion resistance, insulation and wear performance.</li><li><strong>Metallurgical bonding:</strong> grown from the substrate, so adhesion is strong.</li></ul>
      <h2>Role of the power supply</h2>
      {T.checklist(['High voltage: 0–750 V positive covers typical Al/Mg/Ti processes; 0–250 V negative for bipolar pulse.', 'Accurate current limiting and CV/CC/CP modes for ignition, growth and full-load operation.', 'Flexible pulse: frequency, duty cycle and positive/negative ratio control spark energy and heating.', 'Protection and recipe storage make the process repeatable and traceable.'], cols=1)}
      <h2>FAQ</h2>
      {T.faq_list(faq, lang='en', open_first=True)}
      <div style="margin-top:22px"><a class="btn btn-primary" href="{{{{en/selection/guide/}}}}">Selection Guide</a> <a class="btn btn-ghost" href="{{{{en/products/}}}}">View Products</a></div>
    </div>
  </div>
</section>'''
    pages.append(_page('en/technology/principle/', 'en-tech-principle', 'technology', 'Micro-Arc Oxidation Working Principle — Four Stages & Coating | NH POWER', 'How micro-arc oxidation works: plasma discharge, four process stages, coating structure and the role of the pulsed power supply.', 'micro arc oxidation principle, how MAO works, plasma electrolytic oxidation, MAO stages', 'TECHNOLOGY · PRINCIPLE', 'How Micro-Arc Oxidation Works', 'From plasma discharge to ceramic coating growth: four stages and the role of the power supply.', [('Technology', 'technology/'), ('Working Principle', None)], content, schema=[T.faq_schema(faq, 'en')], priority='0.85', pair='technology/principle/', imgs=['assets/img/products/high-power.webp']))

    # parameters
    faq = [('Is higher frequency always better?', 'Not necessarily. Higher frequency gives finer sparks and smoother surfaces, but too high reduces growth efficiency; balance it with duty cycle and bath condition.'),
           ('What is the difference between duty cycle and current density?', 'Current density relates output current to part area; duty cycle is the on-time ratio of each pulse. At the same current density, higher duty cycle increases average power and heating.')]
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">The parameters on the touch screen are not independent: voltage and current constrain each other, frequency and duty cycle together set average power, and the positive/negative ratio affects densification and heating. Here is what each one does.</p>
    {T.data_table(['Parameter', 'Meaning', 'Typical range', 'Effect on process', 'Setting advice'], [
        ['Positive voltage', 'Positive potential of the part (anode) vs cathode', '0–750 V', 'Ignition and coating growth energy; rises with coating thickness', 'Leave headroom; raise in stages'],
        ['Negative voltage', 'Negative potential of the part (bipolar)', '0–250 V (custom)', 'Energy of negative pulse and densification', 'Start low at 50–150 V'],
        ['Positive current / density', 'Output current; current per unit area', '0–20/30/50/100 A; 8–20 A/dm²', 'Growth rate and heating; too high burns parts', 'Calculate by area; keep 20–30% margin'],
        ['Pulse frequency', 'Pulse groups per second', '30 Hz–3 kHz', 'Higher frequency lowers single-pulse energy and refines structure', '200–1000 Hz typical; lower for ignition'],
        ['Duty cycle', 'On-time ratio of a pulse period', 'Positive 0–70%, negative 30% (custom)', 'Affects average power, growth rate and bath heating', 'Low first for thin walls and magnesium'],
        ['Positive/negative ratio', 'Ratio of positive to negative pulse energy/time', '1:1–15:1', 'More negative pulse improves density and suppresses burning, may lower rate', 'Start 1:1–3:1 for complex parts'],
        ['Output mode', 'CV / CC / CP control', 'Three modes', 'CC for ignition, CV/CC for growth, CP at full load', 'Switch by stage'],
        ['Soft start', 'Ramp time after start', '1 s', 'Reduces inrush and protects parts', 'Keep enabled'],
    ], first_col_header=True)}
    <p class="table-note">Typical range for NHWYDM series and common MAO processes; confirm by sampling.</p>
    <h2 style="font-size:24px;margin:34px 0 14px">Recommended tuning order</h2>
    {T.steps(['Set current density and area', 'Set the voltage platform', 'Adjust frequency and duty cycle', 'Try positive/negative ratio', 'Save a multi-stage recipe'], lang='en')}
    <h2 style="font-size:24px;margin:34px 0 14px">FAQ</h2>
    {T.faq_list(faq, lang='en', open_first=True)}
  </div>
</section>'''
    pages.append(_page('en/technology/parameters/', 'en-tech-parameters', 'technology', 'MAO Power Supply Parameters — Voltage, Current, Frequency, Duty Cycle | NH POWER', 'Understand micro-arc oxidation power supply parameters: positive/negative voltage, current density, pulse frequency, duty cycle, bipolar ratio and control modes.', 'MAO power supply parameters, micro arc oxidation voltage current frequency, duty cycle', 'TECHNOLOGY · PARAMETERS', 'Key Parameters Explained', 'Voltage, current, frequency, duty cycle and bipolar ratio — what each does and how to tune in order.', [('Technology', 'technology/'), ('Key Parameters', None)], content, schema=[T.faq_schema(faq, 'en')], priority='0.8', pair='technology/parameters/', imgs=['assets/img/products/model-30.webp']))

    # bipolar vs unipolar
    faq = [('Does bipolar consume more energy?', 'It outputs additional negative-pulse energy, so total energy can be slightly higher; if rework and scrap decrease, overall cost may still be lower. Compare on real parts.'),
           ('Is a higher negative voltage always better?', 'No. Negative voltage and pulse width must match part geometry, electrolyte and target coating; too high reduces growth rate and increases heating.')]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">A bipolar supply is not simply "more advanced"; it is a more flexible process tool. By alternating positive pulses with negative pulses, it adds adjustment dimensions for electric field distribution, coating density and heat control.</p>
      <h2>Unipolar vs bipolar pulse</h2>
      {T.data_table(['Dimension', 'Unipolar pulse', 'Bipolar pulse'], [
          ['Waveform', 'Positive pulses + zero-voltage gaps', 'Positive pulses + negative pulses alternating'],
          ['Equipment cost', 'Lower', 'Higher (negative power stage and independent control)'],
          ['Coating density', 'Meets conventional needs', 'Easier to obtain a dense inner layer with controllable roughness'],
          ['Growth rate', 'Higher', 'Depends on negative energy; slightly lower but wider window'],
          ['Heating & burning', 'Heat concentrates on the part surface', 'Negative phase helps equalize and reduce local burning'],
          ['Complex parts / deep holes', 'Edge discharge concentration', 'More uniform field distribution, friendlier to sharp edges and deep holes'],
          ['Typical use', 'Standard aluminium decorative and protective parts', 'Complex parts, magnesium, titanium, high-end coatings'],
      ], first_col_header=True)}
      <h2>When bipolar is worth it</h2>
      {T.checklist(['Complex parts with holes, deep cavities and sharp corners', 'Magnesium and titanium alloys sensitive to current distribution', 'High-end appearance, medical or aerospace parts requiring consistency', 'Existing line suffers uneven coatings and high rework', 'Process development with positive/negative pulse recipes'], cols=1)}
      <h2>FAQ</h2>
      {T.faq_list(faq, lang='en', open_first=True)}
      <div style="margin-top:22px"><a class="btn btn-primary" href="{{{{en/products/bipolar/}}}}">View Bipolar Series</a> <a class="btn btn-ghost" href="{{{{en/selection/guide/}}}}">Selection Guide</a></div>
    </div>
  </div>
</section>'''
    pages.append(_page('en/technology/bipolar-vs-unipolar/', 'en-tech-bipolar', 'technology', 'Bipolar vs Unipolar Pulse in Micro-Arc Oxidation | NH POWER', 'Compare bipolar and unipolar pulsed power supplies for micro-arc oxidation: waveform, coating density, growth rate, heating, complex parts and cost.', 'bipolar pulse MAO power supply, unipolar vs bipolar micro arc oxidation, positive negative pulse', 'TECHNOLOGY · BIPOLAR VS UNIPOLAR', 'Bipolar vs Unipolar Pulse', 'One extra negative pulse, a very different process window — which one should you choose?', [('Technology', 'technology/'), ('Bipolar vs Unipolar', None)], content, schema=[T.faq_schema(faq, 'en')], priority='0.85', pair='technology/bipolar-vs-unipolar/', imgs=['assets/img/products/bipolar.webp']))

    # MAO vs anodizing
    faq = [('Can MAO completely replace hard anodizing?', 'Not always. Hard anodizing remains cost-effective for some aluminium parts; MAO is preferred when higher hardness, corrosion resistance, insulation, or magnesium/titanium parts are required.'),
           ('Can MAO coatings be dyed?', 'MAO coatings are mainly grey, white, brown or black. Rich colours need process development with bath formulation, thickness and sealing/painting; confirm by sampling.')]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">Anodizing, hard anodizing and micro-arc oxidation are all common surface treatments for light alloys, but their principles, coatings and applications differ significantly.</p>
      {T.data_table(['Dimension', 'Anodizing', 'Hard anodizing', 'Micro-arc oxidation (MAO)'], [
          ['Voltage', '12–20 V DC', '25–60 V', '350–750 V pulsed'],
          ['Coating nature', 'Porous aluminium oxide', 'Thick hard oxide', 'In-situ ceramic layer'],
          ['Typical thickness', '5–20 μm', '20–60 μm', '10–60 μm'],
          ['Hardness', 'Low–medium', 'High', 'Very high (depends on material/process)'],
          ['Corrosion & wear', 'Fair; needs sealing', 'Good', 'Good; ideal for wear, corrosion and insulation'],
          ['Colour', 'Dyeable, rich colours', 'Grey/black tones', 'Grey, white, brown, black; colour development needed'],
          ['Dimensional change', 'Growth + penetration', 'Noticeable', 'Mainly outward growth; allow machining tolerance'],
          ['Equipment cost', 'Low', 'Medium', 'Higher (HV pulse supply + cooling/temperature control)'],
          ['Typical use', 'Decorative, appearance parts', 'Wear-resistant aluminium', 'Wear/corrosion/insulation, Mg/Ti alloys, high-end equipment'],
      ], first_col_header=True)}
      <h2>How to choose</h2>
      {T.checklist(['Rich colours, mirror or brushed finish → anodizing first', 'High wear resistance on aluminium with 30 μm+ → hard anodizing or MAO', 'High hardness + corrosion + electrical insulation, or Mg/Ti parts → MAO', 'Appearance plus corrosion → MAO + sealing + painting/electrophoresis'], cols=1)}
      <h2>FAQ</h2>
      {T.faq_list(faq, lang='en', open_first=True)}
      <div style="margin-top:22px"><a class="btn btn-primary" href="{{{{en/service/sample/}}}}">Free Sampling</a> <a class="btn btn-ghost" href="{{{{en/technology/principle/}}}}">Working Principle</a></div>
    </div>
  </div>
</section>'''
    pages.append(_page('en/technology/mao-vs-anodizing/', 'en-tech-anodizing', 'technology', 'Micro-Arc Oxidation vs Anodizing vs Hard Anodizing | NH POWER', 'Compare micro-arc oxidation, anodizing and hard anodizing: voltage, coating, thickness, hardness, corrosion, colour, tolerance and cost.', 'micro arc oxidation vs anodizing, MAO vs hard anodizing, anodizing comparison', 'TECHNOLOGY · MAO VS ANODIZING', 'MAO vs Anodizing', 'Three processes, three different jobs: choose by coating performance, appearance and cost.', [('Technology', 'technology/'), ('MAO vs Anodizing', None)], content, schema=[T.faq_schema(faq, 'en')], priority='0.8', pair='technology/mao-vs-anodizing/', imgs=['assets/img/products/model-50.webp']))

    # process reference
    content = f'''
<section class="section">
  <div class="container">
    {T.notice('<strong>Important:</strong> the ranges below are typical starting windows for evaluation, not a fixed recipe. Alloy grade, electrolyte, fixturing and agitation all affect results — always confirm with a sampling trial.', 'warn')}
    <div class="section-head"><div class="kicker">PROCESS WINDOW</div><h2>MAO parameter reference by material</h2></div>
    {T.data_table(['Material', 'Current density', 'Voltage', 'Frequency', 'Duty cycle', 'Bipolar ratio', 'Bath temp.', 'Time', 'Typical thickness'], [
        ['Aluminum alloy', '8–20 A/dm²', '450–700 V', '50–2000 Hz', '10%–60%', '1:1–10:1', '10–35 °C', '10–60 min', '10–60 μm'],
        ['Magnesium alloy', '5–15 A/dm²', '350–600 V', '100–1000 Hz', '10%–40%', '1:1–3:1', '15–30 °C', '10–40 min', '5–30 μm'],
        ['Titanium alloy', '8–20 A/dm²', '450–700 V', '100–2000 Hz', '10%–50%', '1:1–5:1', '10–35 °C', '10–30 min', '5–40 μm'],
    ], first_col_header=True)}
    <h2 style="font-size:24px;margin:34px 0 14px">Multi-stage recipe idea</h2>
    {T.data_table(['Stage', 'Control mode', 'Setting idea', 'Typical time'], [
        ['1. Ignition', 'CC', 'Limit at 8–10 A/dm² (5–8 for Mg); soft start 1 s; check uniform sparks', '1–3 min'],
        ['2. Growth', 'CC → CV', 'Staged voltage rise, 30–60 s per step; watch the tank voltage', '15–40 min'],
        ['3. Densification', 'CV', 'Hold voltage platform; add negative pulse if needed; monitor bath temperature', '5–15 min'],
        ['4. Extinction', 'Staged current ramp-down', 'Ramp down smoothly to avoid coating cracks', '1–2 min'],
    ], first_col_header=True)}
    <div style="margin-top:22px"><a class="btn btn-primary" href="{{{{en/service/sample/}}}}">Get a Recipe by Sampling</a> <a class="btn btn-ghost" href="{{{{en/selection/calculator/}}}}">Open the Calculator</a></div>
  </div>
</section>'''
    pages.append(_page('en/technology/process-reference/', 'en-tech-process', 'technology', 'Micro-Arc Oxidation Process Parameters — Al / Mg / Ti Reference | NH POWER', 'Reference process windows for aluminum, magnesium and titanium micro-arc oxidation: current density, voltage, frequency, duty cycle, temperature and thickness.', 'micro arc oxidation parameters, aluminum MAO parameters, magnesium MAO parameters, titanium MAO', 'TECHNOLOGY · PROCESS REFERENCE', 'Process Parameter Reference', 'Typical parameter windows for aluminum, magnesium and titanium, plus multi-stage recipe ideas.', [('Technology', 'technology/'), ('Process Reference', None)], content, priority='0.8', pair='technology/process-reference/', imgs=['assets/img/products/model-30.webp', 'assets/img/products/model-100.webp']))

    # selection guide
    faq = [('Should I always keep 20–30% margin?', 'Yes, it is recommended for area growth, more racks or higher-thickness processes; too much margin is also uneconomical.'),
           ('Can your engineers calculate it for me?', 'Yes. Send material, part dimensions, rack count, target thickness and takt time, and we reply within one business day.')]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">A practical five-step method to select a micro-arc oxidation power supply: material and target, coating area, peak current, voltage and power, then configuration. You can also use the <a href="{{{{en/selection/calculator/}}}}">online calculator</a>.</p>
      <h2>Step 1 — Material and target</h2>
      {T.checklist(['Substrate: aluminium, magnesium or titanium, and the exact alloy grade', 'Target: coating thickness, wear/corrosion/insulation/appearance requirements', 'Geometry: deep holes, blind holes, sharp corners, thin walls (bipolar may be needed)'], cols=1)}
      <h2>Step 2 — Coating area</h2>
      <p>Calculate single-part effective area × parts per rack × racks in bath, in dm²: <strong>1 dm² = 0.01 m² = 100 cm²</strong>. Example: a 200 mm × 150 mm aluminium plate coated on both sides = 2 × (2 × 1.5) = 6 dm².</p>
      <h2>Step 3 — Peak current</h2>
      <p><strong>I = J × S</strong> (A). Reference J: aluminium 8–20, magnesium 5–15, titanium 8–20 A/dm². Example: 4 dm² at 12 A/dm² = 48 A.</p>
      {T.data_table(['Example', 'Area S', 'J', 'Peak current I', 'Voltage U', 'Power P', '×1.25 margin', 'Recommended model'], [
          ['Lab coupon', '1.5 dm²', '12 A/dm²', '18 A', '600 V', '10.8 kW', '13.5 kW', 'NHWYDM750-20'],
          ['Al die casting (3 per rack)', '2.4 dm²', '12 A/dm²', '28.8 A', '650 V', '18.7 kW', '23.4 kW', 'NHWYDM750-30'],
          ['Al heat sink (2 per rack)', '4.0 dm²', '12 A/dm²', '48 A', '680 V', '32.6 kW', '40.8 kW', 'NHWYDM750-50'],
          ['Mg laptop housing', '8.0 dm²', '10 A/dm²', '80 A', '550 V', '44.0 kW', '55.0 kW', 'NHWYDM750-100'],
      ], first_col_header=True)}
      <h2>Step 4 — Voltage platform and power</h2>
      <p><strong>P = U × I ÷ 1000</strong> (kW), then multiply by a 1.2–1.3 margin factor. The rated 750 V is the maximum voltage; check both maximum current and power at the actual process voltage.</p>
      <h2>Step 5 — Configuration</h2>
      {T.checklist(['CV / CC / CP modes', 'Pulse: 30 Hz–3 kHz, duty cycle, positive/negative ratio 1:1–15:1', 'Unipolar or bipolar', 'Cooling: forced air or air + water', 'Control & interface: touch screen + PLC, recipe storage, RS485', 'Protection: over-current, over-voltage, over-temperature, short circuit, water shortage', 'Scope: bath, cooling, agitation, exhaust, installation & training', 'Service: sampling, acceptance, warranty, spares'], cols=2)}
      <h2>FAQ</h2>
      {T.faq_list(faq, lang='en', open_first=True)}
      <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:22px"><a class="btn btn-primary" href="{{{{en/selection/calculator/}}}}">Open the Calculator</a><a class="btn btn-ghost" href="{{{{en/products/compare/}}}}">Compare Models</a><a class="btn btn-ghost" href="{{{{en/inquiry/}}}}">Ask an Engineer</a></div>
    </div>
  </div>
</section>'''
    pages.append(_page('en/selection/guide/', 'en-selection-guide', 'technology', 'How to Select a Micro-Arc Oxidation Power Supply — 5 Steps | NH POWER', 'Five-step MAO power supply selection guide: material, coating area, peak current, voltage and power, configuration. Includes worked examples and an online calculator.', 'how to select MAO power supply, micro arc oxidation power supply selection, MAO power calculation', 'SELECTION GUIDE', 'Power Supply Selection Guide', 'Five steps from part area to power configuration, with worked examples.', [('Technology', 'technology/'), ('Selection Guide', None)], content, schema=[T.faq_schema(faq, 'en')], priority='0.9', pair='selection/guide/', imgs=['assets/img/products/high-power.webp']))

    # calculator
    faq = [('What is the "recommended power" in the calculator?', 'It is the estimated process power multiplied by 1.25 (25% margin) to show which power class fits; final selection must also check maximum current and voltage platform.'),
           ('How do I convert drawing dimensions to dm²?', '1 m² = 100 dm², 1 dm² = 0.01 m² = 100 cm². Example: 200 mm × 150 mm both sides = 600 cm² = 6 dm².')]
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead" style="max-width:900px">Enter the <strong>total coating area per rack</strong>, <strong>current density</strong> and <strong>process voltage</strong> to estimate peak current, process power, recommended power with 25% margin and a reference model. For preliminary selection only.</p>
    <div class="calc-card" id="maoCalc">
      <div class="calc-grid">
        <div>
          <div class="form-grid" style="grid-template-columns:1fr">
            <div class="form-field"><label for="calcArea">Total coating area per rack S (dm²) <span class="req">*</span></label><input id="calcArea" type="number" min="0.05" step="0.05" value="1.5" inputmode="decimal"><span class="form-hint">1 dm² = 0.01 m² = 100 cm².</span></div>
            <div class="form-field"><label for="calcJ">Current density J (A/dm²) <span class="req">*</span></label><input id="calcJ" type="number" min="1" step="0.5" value="12" inputmode="decimal"><span class="form-hint">Reference: Al 8–20, Mg 5–15, Ti 8–20 A/dm².</span></div>
            <div class="form-field"><label for="calcV">Process voltage U (V) <span class="req">*</span></label><input id="calcV" type="number" min="100" max="750" step="10" value="600" inputmode="decimal"><span class="form-hint">Typical 450–700 V.</span></div>
            <div class="form-hint">Formula: I = J × S; P = U × I ÷ 1000; recommended power = P × 1.25.</div>
          </div>
        </div>
        <div class="calc-result" aria-live="polite">
          <h3>Preliminary estimate</h3>
          <div class="cr-row"><span>Peak current I</span><b id="calcCurrent">—</b></div>
          <div class="cr-row"><span>Process power P</span><b id="calcPower">—</b></div>
          <div class="cr-row"><span>Recommended power (25% margin)</span><b id="calcRecPower">—</b></div>
          <div class="cr-rec">Reference model: <b id="calcModel">—</b></div>
          <p class="cr-note" id="calcHint">—</p>
          <a class="btn btn-white btn-sm" href="{{{{en/inquiry/}}}}">Send this to an engineer</a>
        </div>
      </div>
    </div>
    {T.notice('Preliminary estimate only. Final selection must check maximum current, rated power, voltage platform, cooling and future expansion; ask our engineers to verify against your drawings.', 'info')}
    <h2 style="font-size:24px;margin:34px 0 14px">FAQ</h2>
    {T.faq_list(faq, lang='en', open_first=True)}
  </div>
</section>'''
    pages.append(_page('en/selection/calculator/', 'en-selection-calculator', 'technology', 'MAO Power Supply Online Calculator — Current, Power, Model | NH POWER', 'Online micro-arc oxidation power supply calculator: enter coating area, current density and voltage to estimate peak current, power and model.', 'MAO power supply calculator, micro arc oxidation power calculation, MAO current density', 'ONLINE CALCULATOR', 'Power Supply Selection Calculator', 'Enter area, current density and voltage to estimate peak current, power and reference model.', [('Technology', 'technology/'), ('Calculator', None)], content, schema=[T.faq_schema(faq, 'en')], priority='0.85', pair='selection/calculator/', imgs=['assets/img/products/model-50.webp']))

    # pricing
    faq = [('Why not show a fixed price?', 'Configuration drives price: power, bipolar, cooling, control scope and service vary widely. We prefer to give a comparable itemised quotation based on your process.'),
           ('Can we sample before deciding?', 'Yes. A free sampling trial with 2–3 typical parts is the best way to confirm feasibility before choosing power and configuration.')]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">There is no single list price for a micro-arc oxidation power supply: two units both called "50 kW" can differ by 2× depending on unipolar or bipolar, air or water cooling, tank/control scope, warranty and training. These are the eight factors that move the price.</p>
      {T.data_table(['#', 'Factor', 'Why it matters', 'Tell us when enquiring'], [
          ['1', 'Rated power', 'Power devices, transformer, cooling and cabinet size scale with power', 'Part area, current density, voltage platform'],
          ['2', 'Voltage / current range', 'Wide 750 V / 250 V ranges cost more than a single range', 'Max positive/negative voltage and current'],
          ['3', 'Unipolar / bipolar', 'Bipolar needs a negative power stage and independent control', 'Whether negative pulses are needed'],
          ['4', 'Pulse capability', 'Frequency limits, duty range and minimum pulse width affect component choice', 'Frequency range, duty cycle, recipes'],
          ['5', 'Control & communication', 'Touch screen, PLC, recipe storage, data logging, RS485/bus', 'Upper computer/MES integration and data export'],
          ['6', 'Cooling', 'Air is simpler; air + water adds heat exchanger and control', 'Site conditions, bath temperature, duty cycle'],
          ['7', 'Protection & safety', 'Over-current, over-voltage, over-temperature, short circuit, water shortage, E-stop, interlocks', 'Site electrical and safety practices'],
          ['8', 'Scope & service', 'Tank, cooling, agitation, exhaust, installation, training, warranty, spares', 'Required turnkey scope and after-sales'],
      ], first_col_header=True)}
      <h2>Prepare these six items for an accurate quote</h2>
      {T.checklist(['Substrate and alloy grade', 'Single-part dimensions and coating area (dm²)', 'Target coating thickness, performance and appearance', 'Parts per rack, takt time or daily capacity', 'Site power (380 V/220 V, capacity)', 'Bipolar, turnkey and on-site installation needs'], cols=2)}
      <h2>FAQ</h2>
      {T.faq_list(faq, lang='en', open_first=True)}
      <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:22px"><a class="btn btn-primary" href="{{{{en/inquiry/}}}}">Request an Itemised Quote</a><a class="btn btn-ghost" href="{{{{en/selection/calculator/}}}}">Estimate a Model</a><a class="btn btn-ghost" href="{{{{en/service/sample/}}}}">Free Sampling</a></div>
    </div>
  </div>
</section>'''
    pages.append(_page('en/selection/pricing/', 'en-selection-pricing', 'technology', 'Micro-Arc Oxidation Power Supply Price & Configuration Guide | NH POWER', 'What determines the price of a micro-arc oxidation power supply: power, voltage range, unipolar or bipolar, pulse capability, control, cooling, protection and scope.', 'micro arc oxidation power supply price, MAO power supply cost, MAO equipment quote', 'PRICING & CONFIGURATION', 'Price & Configuration Guide', 'No one-size-fits-all price: the eight factors behind a quotation and how to compare quotes.', [('Technology', 'technology/'), ('Pricing Guide', None)], content, schema=[T.faq_schema(faq, 'en')], priority='0.8', pair='selection/pricing/', imgs=['assets/img/products/turnkey.webp']))
    return pages


def _en_service():
    pages = []
    # hub
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">Buying a power supply is only the start. From free sampling and configuration to installation, training and long-term support, we follow a transparent process you can verify step by step.</p>
    {T.cards_grid([T.icon_card('flask', 'Free Sampling', 'Send 2–3 typical parts; we evaluate coating results and recommend power configuration.', 'en/service/sample/', 'Learn more'), T.icon_card('doc', 'Acceptance & Delivery', 'Factory acceptance test (FAT), site acceptance (SAT) and handover documents.', 'en/service/acceptance/', 'Learn more'), T.icon_card('wrench', 'Installation & Training', 'Site checklist, installation steps, commissioning and operator training.', 'en/service/installation/', 'Learn more'), T.icon_card('headset', 'After-sales & Spares', 'Warranty, response, alarm troubleshooting and common spares.', 'en/service/support/', 'Learn more'), T.icon_card('download', 'Downloads', 'Catalogue, selection & process handbook, acceptance checklist (PDF).', 'en/downloads/', 'View downloads'), T.icon_card('chat', 'FAQ', 'Common questions on selection, process, pricing, delivery and service.', 'en/faq/', 'Read FAQ')], 3)}
    <div class="stat-row">
      <div class="stat-box"><b>1 business day</b><span>Selection & quotation response</span></div>
      <div class="stat-box"><b>3–7 days</b><span>Typical sampling turnaround</span></div>
      <div class="stat-box"><b>12 months</b><span>Standard warranty*</span></div>
      <div class="stat-box"><b>2 hours</b><span>Working-hour response*</span></div>
    </div>
    <p class="table-note">* Warranty and response times are subject to contract terms; sampling time depends on parts and coating target.</p>
  </div>
</section>
{T.cta('Not sure where to start?', 'Start with a free sampling trial, or talk to an engineer about your parts and capacity.', [('Free Sampling', 'en/service/sample/', 'primary'), ('Contact Us', 'en/contact/', 'ghost-light')])}'''
    pages.append(_page('en/service/', 'en-service', 'service', 'Services & Support — Sampling, Acceptance, Training, After-sales | NH POWER', 'NH POWER services: free sampling, acceptance & delivery, installation & training, after-sales & spares, downloads and FAQ for micro-arc oxidation power supplies.', 'MAO power supply service, micro arc oxidation sampling, MAO installation training', 'SERVICE & SUPPORT', 'Services & Support', 'From one sample to a full production line: free sampling, acceptance, installation, training and after-sales.', [('Services', None)], content, priority='0.85', pair='service/', imgs=['assets/img/products/production.webp', 'assets/img/products/lab.webp']))

    # sample
    faq = [('Is sampling free?', 'Sampling and basic inspection of regular parts are free; third-party testing or special electrolyte systems are discussed in advance.'),
           ('How long does it take?', 'Usually 3–7 working days after we receive the parts and confirm requirements.'),
           ('Can sampling results be scaled to production?', 'They are a solid starting point; tank, rack, agitation and takt differ on a line, so a line trial with the same batch is recommended and our engineers will assist.')]
    content = f'''
<section class="section">
  <div class="container">
    <div class="two-col">
      <div class="prose">
        <p class="page-lead">The most reliable way to know whether MAO works for your parts is to test your actual parts. We offer free sampling and process evaluation so you can reduce risk before purchasing.</p>
        <h2>What you get</h2>
        {T.checklist(['Record of appearance, coating thickness and burning condition', 'A practical recipe and parameter starting point', 'Recommended model, power and configuration for your material and area', 'Notes for scaling up to production', 'Parts can be returned at your courier cost or handled as agreed'], cols=1)}
        <h2>Sampling process</h2>
        {T.steps(['Contact and confirm: send material grade, dimensions, target thickness/performance and quantity.', 'Ship parts: 2–3 typical parts or coupons; contact us first for oversized or special parts.', 'Pre-treatment and coating: degreasing, activation and staged MAO recipe.', 'Inspection and record: appearance, thickness (where available), burning and colour difference.', 'Report: sampling results, analysis and recommended power configuration and recipe.'], lang='en')}
        <h2>Tell us before shipping</h2>
        {T.data_table(['Information', 'Example'], [['Material & grade', '6063 aluminium profile / AZ91D magnesium die casting / TC4 titanium'], ['Dimensions & area', '200 × 80 × 30 mm, about 2.4 dm² per part'], ['Target', '20–30 μm, neutral salt spray 96 h, grey-white appearance'], ['Pre-treatment & condition', 'Degreased or sandblasted? Any oxide scale or paint?'], ['Other', 'Masking needs, quantity and return address']], first_col_header=True)}
        {T.notice('Sampling is a process validation and does not replace final confirmation under mass-production conditions. For regulated uses such as medical devices, the customer is responsible for regulatory and registration validation.', 'warn')}
      </div>
      <aside class="side-card blue">
        <h3>Request free sampling</h3>
        <p>Tel: <a href="tel:{C.TEL}">{C.TEL}</a><br>Mobile / WeChat: <a href="tel:{C.MOBILE}">{C.MOBILE_DISPLAY_EN}</a></p>
        <div class="aside-contact"><img src="{{{{assets/img/wechat-qr.png}}}}" alt="WeChat QR code" width="88" height="91" loading="lazy"><span>Scan to add WeChat<br><b>{C.MOBILE_DISPLAY_ZH}</b></span></div>
        <div style="margin-top:16px"><a class="btn btn-white btn-sm" href="{{{{en/inquiry/}}}}">Register Sampling</a></div>
      </aside>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">FAQ</div><h2>Sampling FAQ</h2></div>
    {T.faq_list(faq, lang='en', open_first=True)}
  </div>
</section>'''
    pages.append(_page('en/service/sample/', 'en-service-sample', 'service', 'Free Sampling — Micro-Arc Oxidation Process Evaluation | NH POWER', 'Free micro-arc oxidation sampling: send 2–3 typical parts, get coating evaluation, process recipe and power supply configuration within 3–7 working days.', 'micro arc oxidation sampling, free MAO sample coating, MAO process evaluation', 'FREE SAMPLING', 'Free Sampling & Process Evaluation', 'Send 2–3 typical parts, validate the process on real parts, then decide the power configuration.', [('Services', 'service/'), ('Free Sampling', None)], content, schema=[T.faq_schema(faq, 'en')], priority='0.9', pair='service/sample/', imgs=['assets/img/products/lab.webp']))

    # acceptance
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">A micro-arc oxidation power supply runs under high voltage and high current for years, so testing and acceptance before delivery must be visible, traceable and written down. We recommend including the following in the technical agreement.</p>
      <h2>Factory Acceptance Test (FAT)</h2>
      {T.data_table(['Test item', 'Content', 'Method'], [
          ['Appearance & structure', 'Cabinet, panels, labels, wiring, fasteners, accessories', 'Visual + checklist'],
          ['Insulation & dielectric', 'Main circuit to ground insulation resistance, power-frequency withstand', 'Factory test procedure'],
          ['No-load output voltage', 'Positive 0–750 V, negative 0–250 V adjustment range', 'Voltmeter / oscilloscope'],
          ['CV / CC accuracy', 'Set value vs measured deviation ≤1%', 'Dummy or water-resistive load'],
          ['Protection actions', 'Simulated over-current, over-voltage, over-temperature, short circuit', 'Trigger each item'],
          ['Continuous load / burn-in', 'Rated load run, observe temperature rise and stability', 'Duration as agreed'],
          ['Communication & interlock', 'RS485 communication, external start/stop and interlock signals', 'Per protocol point list'],
      ], first_col_header=True)}
      <h2>Site Acceptance Test (SAT)</h2>
      {T.checklist(['Site conditions: incoming capacity, earthing, ventilation, cooling water and drainage', 'No-load start, soft start (about 1 s) and emergency stop', 'On-load or on-part trial: smooth voltage/current regulation, no unexpected alarms', 'Interlocks: bath temperature, water shortage, E-stop signals verified', 'PLC / upper computer communication and point list check (if included)', 'Operator training and signed acceptance record'], cols=1)}
      <h2>Handover documents</h2>
      {T.checklist(['Certificate of conformity', 'Operation manual', 'Electrical schematic / wiring diagram', 'Factory inspection report', 'Packing list', 'Key component list or certificates', 'Spare parts list (if included)', 'Installation and inspection advice'], cols=2)}
      <div style="margin-top:22px"><a class="btn btn-primary" href="{{{{en/downloads/}}}}">Download Acceptance Checklist (PDF)</a> <a class="btn btn-ghost" href="{{{{en/contact/}}}}">Contact Us</a></div>
    </div>
  </div>
</section>'''
    pages.append(_page('en/service/acceptance/', 'en-service-acceptance', 'service', 'Delivery & Acceptance — FAT, SAT and Handover Documents | NH POWER', 'Micro-arc oxidation power supply delivery and acceptance: factory acceptance test (FAT), site acceptance test (SAT), handover documents and acceptance flow.', 'MAO power supply acceptance, micro arc oxidation FAT SAT, MAO power supply delivery', 'ACCEPTANCE & DELIVERY', 'Acceptance & Delivery', 'FAT, SAT and handover documents — write the acceptance standard into the agreement.', [('Services', 'service/'), ('Acceptance & Delivery', None)], content, priority='0.8', pair='service/acceptance/', imgs=['assets/img/products/high-power.webp']))

    # installation
    faq = [('Must installation be done by your engineers?', 'Not necessarily. Qualified electricians can install per the drawings and manual with our remote guidance; on-site commissioning and training can be included in the contract.'),
           ('What incoming capacity is needed?', 'Allow about 1.2–1.35× the output power; refer to the electrical drawing. For high-power models, have an electrical engineer verify.'),
           ('What cooling water quality is required for water-cooled models?', 'Clean, non-corrosive, non-scaling water at the temperature, pressure and flow agreed in the technical agreement; a filter at the inlet is recommended.')]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">Installation is not complicated, but site conditions, power distribution, earthing, ventilation and cooling water are key to getting it right the first time.</p>
      <h2>Pre-installation checklist</h2>
      {T.checklist(['Ambient temperature 0–40 °C, good ventilation, no corrosive gas or conductive dust', 'Clearance around the cabinet for cooling and service (≥600 mm recommended)', '3-phase 380 V supply, capacity per electrical drawing; dedicated switch and reliable earthing', 'Output cables sized for current and distance; clean and tight terminals', 'Water-cooled models: inlet temperature, pressure, flow and quality per agreement; no leakage', 'Tank: level, overflow, drainage and agitation ready; bath temperature control commissioned', 'Exhaust system running; firefighting and emergency rinse facilities available'], cols=1)}
      <h2>Installation and wiring steps</h2>
      {T.steps(['Unpacking check: host, accessories and documents against the packing list.', 'Positioning: place and level the cabinet, fix to floor or base if required.', 'Electrical connection: incoming supply, output cables, earthing and interlock signals by a qualified electrician.', 'Cooling & piping: connect water pipes and pressure test; check fan rotation and filters.', 'Pre-power check: insulation, phase sequence and E-stop; confirm no output short circuit.', 'No-load test: power on, check touch screen, parameters, protection and voltage regulation.'], lang='en')}
      <h2>Commissioning & training</h2>
      <p>Commissioning follows "no-load → on-load (dummy/water load) → on-part trial". Training covers start/stop and E-stop, recipe recall and parameter editing, daily inspection, alarm recognition and safety (high voltage, electrolyte, hydrogen ventilation).</p>
      {T.notice('Installation, wiring and commissioning must be performed by qualified electrical personnel. Unauthorised opening of the cabinet may affect the warranty.', 'warn')}
      <div style="margin-top:22px"><a class="btn btn-primary" href="{{{{en/inquiry/}}}}">Ask about Installation Service</a> <a class="btn btn-ghost" href="{{{{en/contact/}}}}">Contact Us</a></div>
    </div>
  </div>
</section>'''
    pages.append(_page('en/service/installation/', 'en-service-installation', 'service', 'Installation, Commissioning & Training | NH POWER', 'Micro-arc oxidation power supply installation: site checklist, wiring steps, commissioning from no-load to on-part trial and operator training.', 'MAO power supply installation, micro arc oxidation commissioning, MAO training', 'INSTALLATION & TRAINING', 'Installation & Training', 'Site checklist, wiring steps, on-part trial and operator training.', [('Services', 'service/'), ('Installation & Training', None)], content, schema=[T.faq_schema(faq, 'en')], priority='0.8', pair='service/installation/', imgs=['assets/img/products/custom.webp']))

    # support
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:920px">
      <p class="page-lead">Long-term reliability comes from correct use, timely maintenance and responsive support. Here are our warranty, response, alarm troubleshooting and spare parts information.</p>
      <h2>Warranty & response</h2>
      {T.checklist(['Standard warranty: 12 months for the whole unit (non-human damage; per contract).', 'Response: within 2 hours during working hours (Mon–Sat 8:30–18:00, GMT+8), remote diagnosis first, on-site if needed.', 'Channels: Tel 0531-68684888 / WeChat & WhatsApp +86 187 6644 6695 / Email 18766446695@163.com.', 'Warranty scope: non-human equipment faults; misoperation, unauthorised opening or use outside conditions are charged at cost.'], cols=1)}
      <h2>Common alarm self-check</h2>
      {T.data_table(['Symptom', 'Possible cause', 'Action'], [
          ['Over-current at start', 'Output short circuit, wrong wiring, threshold too low', 'Check output and cables; verify threshold; do not restart repeatedly'],
          ['Over-temperature during run', 'Blocked air inlet/filter, fan fault, high ambient, low water flow', 'Clean filter; check fan and cooling water; improve ventilation'],
          ['Voltage/current will not rise', 'At voltage/current limit, excessive cable drop, poor rack contact', 'Check settings; measure tank voltage and contact resistance; use thicker cable'],
          ['Display differs from measurement', 'Sampling calibration drift, sensor fault, interference', 'Verify with external meter; contact service for calibration/replacement'],
          ['Communication lost', 'RS485 wiring/address/baud mismatch, interference', 'Check protocol settings and shielded earthing'],
      ], first_col_header=True)}
      {T.notice('When an alarm occurs, record the code, voltage, current and bath temperature and take photos first. Do not open the cabinet; contact service for power module, busbar or control board issues.', 'warn')}
      <h2>Daily inspection and spares</h2>
      {T.checklist(['Each shift: curves, alarms, abnormal noise or smell', 'Daily: clean air inlet, check cooling water flow and temperature (water-cooled)', 'Weekly: clean/replace air filter; check output cables and rack contacts', 'Monthly: tighten terminals, check earthing, clean cabinet dust', 'After long shutdown: insulation check and no-load test before restart'], cols=1)}
      {T.chips(['Power modules', 'Control / DSP board', 'Touch screen', 'Fan & filter', 'Water pump & flow switch', 'Temperature sensor', 'Fuse / breaker', 'Hall current sensor', 'Contactors & relays'])}
      <div style="margin-top:22px"><a class="btn btn-primary" href="{{{{en/contact/}}}}">Contact After-sales</a> <a class="btn btn-ghost" href="{{{{en/inquiry/}}}}">Describe the Issue</a></div>
    </div>
  </div>
</section>'''
    pages.append(_page('en/service/support/', 'en-service-support', 'service', 'After-sales, Alarm Self-check & Spare Parts | NH POWER', 'Micro-arc oxidation power supply after-sales: 12-month warranty, 2-hour working response, common alarm troubleshooting, daily maintenance and spare parts.', 'MAO power supply after-sales, micro arc oxidation alarm, MAO power supply spares', 'AFTER-SALES & SPARES', 'After-sales & Spare Parts', 'Warranty, response, alarm self-check and daily inspection — fewer downtime hours.', [('Services', 'service/'), ('After-sales & Spares', None)], content, priority='0.8', pair='service/support/', imgs=['assets/img/products/model-30.webp']))

    # downloads
    files = [('NHWYDM Series Product Catalogue', 'Four standard models, specifications and selection advice.', 'assets/files/NHWYDM-product-catalog.pdf', 'PDF'),
             ('MAO Power Supply Selection & Process Handbook', 'Five-step selection, power calculation examples, Al/Mg/Ti process windows.', 'assets/files/MAO-selection-handbook.pdf', 'PDF'),
             ('Acceptance & Daily Inspection Checklist', 'FAT, SAT, handover documents and daily inspection items — printable.', 'assets/files/MAO-acceptance-checklist.pdf', 'PDF')]
    items = ''.join(f'<div class="download-item"><div class="di-ico">{icon("doc", "ico")}</div><div class="di-body"><h3>{t}</h3><p>{d}</p></div><span class="di-meta">{m}</span><a class="btn btn-primary btn-sm" href="{{{{{l}}}}}" download>Download</a></div>' for t, d, l, m in files)
    data_links = [('llms.txt', 'llms.txt', 'Site summary and key page index for AI search and answer engines'), ('site-index.json', 'ai/site-index.json', 'Structured index of all Chinese and English pages'), ('products.json', 'ai/products.json', 'Structured product and series data'), ('faq.json', 'ai/faq.json', 'Frequently asked questions and answers')]
    data_html = ''.join(f'<div class="download-item"><div class="di-ico">{icon("spark", "ico")}</div><div class="di-body"><h3>{label}</h3><p>{d}</p></div><span class="di-meta">JSON / TXT</span><a class="btn btn-ghost btn-sm" href="{{{{{link}}}}}" target="_blank" rel="noopener">View</a></div>' for label, link, d in data_links)
    content = f'''
<section class="section">
  <div class="container">
    <div class="section-head"><div class="kicker">DOWNLOADS</div><h2>Product & Technical Documents</h2></div>
    <div class="download-list">{items}</div>
    <div class="section-head" style="margin-top:48px"><div class="kicker">OPEN DATA INDEX</div><h2>AI / GEO / SEO Open Data</h2></div>
    <div class="download-list">{data_html}</div>
    {T.notice('Parameters and process windows in these documents are representative references; actual supply and results are subject to the signed technical agreement and sampling report.')}
  </div>
</section>'''
    pages.append(_page('en/downloads/', 'en-downloads', 'service', 'Downloads — Catalogue, Selection Handbook, Acceptance Checklist | NH POWER', 'Download NHWYDM product catalogue, MAO selection and process handbook and acceptance checklist (PDF), plus open AI/GEO/SEO data indexes.', 'MAO power supply catalogue, micro arc oxidation handbook, MAO acceptance checklist', 'DOWNLOADS & OPEN DATA', 'Downloads', 'Product catalogue, selection handbook, acceptance checklist and open data indexes.', [('Services', 'service/'), ('Downloads', None)], content, priority='0.7', pair='downloads/', imgs=['assets/img/products/model-50.webp']))

    # FAQ
    faqs = [
        ('How do I choose the power of a micro-arc oxidation power supply?', 'Estimate peak current = coating area × current density, power = process voltage × peak current, then add 20–30% margin. Use the online calculator or ask our engineers to verify with your drawings.'),
        ('How do I choose among 20, 30, 50 and 100 kW?', 'At 10 A/dm², 650 V and 20% margin, they cover roughly 1.5, 2.5, 4.0 and 8.0 dm² per rack. Actual choice depends on material, thickness target and current density.'),
        ('Bipolar or unipolar?', 'Unipolar suits standard aluminium parts with a stable process and tighter budget; bipolar is recommended for complex parts, magnesium, titanium and high densification requirements.'),
        ('What is the difference between MAO and anodizing?', 'MAO operates at about 350–750 V, tens of times higher than anodizing, and grows an in-situ ceramic layer with higher hardness, corrosion resistance and insulation; anodizing offers richer colours and lower cost.'),
        ('Why does the power supply need 0–750 V?', 'Tank voltage rises during ignition and growth, and different materials and thickness targets need different voltages; a wide range leaves headroom for the process.'),
        ('How do I tune frequency, duty cycle and bipolar ratio?', 'Fix a common frequency and duty cycle first, observe sparks and coating, then adjust in small steps. Higher frequency refines structure but lowers efficiency; more negative pulse improves density and suppresses burning but may lower growth rate.'),
        ('Magnesium parts burn easily — what should I do?', 'Start at low current (5–8 A/dm²), soft start 1 s, staged voltage rise, control bath temperature at 15–30 °C, and use bipolar negative pulses (1:1–3:1) if needed.'),
        ('What does a micro-arc oxidation power supply cost?', 'Price depends on power, voltage/current range, unipolar or bipolar, control, cooling, protection, scope and service. Send your process details for an itemised quotation within one business day.'),
        ('Can you sample our parts first?', 'Yes, sampling is free for typical parts. Send 2–3 parts; we usually feed back in 3–7 working days with coating results and recommended configuration.'),
        ('What is the warranty?', 'Standard models carry a 12-month warranty for non-human damage, subject to contract terms; remote support and on-site service are available.'),
        ('Do you support export and English communication?', 'Yes. We provide English documents and communication; voltage, frequency, labelling and compliance requirements for destination markets are evaluated per project.'),
        ('Can you integrate with our existing tank?', 'Yes. We review your tank, cathode arrangement, cooling and cabling, and propose a retrofit scope or a new cell.'),
    ]
    content = f'''
<section class="section">
  <div class="container">
    <div class="prose" style="max-width:900px">
      <p class="page-lead">Answers to the questions we hear most about micro-arc oxidation power supplies: selection, process, pricing, delivery and after-sales. Cannot find yours? Call {C.TEL} or WhatsApp {C.WHATSAPP}.</p>
      {T.faq_list(faqs, lang='en', open_first=True)}
      <div style="margin-top:22px"><a class="btn btn-primary" href="{{{{en/inquiry/}}}}">Ask a Question</a> <a class="btn btn-ghost" href="{{{{en/contact/}}}}">Contact Us</a></div>
    </div>
  </div>
</section>'''
    pages.append(_page('en/faq/', 'en-faq', 'service', 'Micro-Arc Oxidation Power Supply FAQ | NH POWER', 'Frequently asked questions about micro-arc oxidation power supplies: power selection, bipolar vs unipolar, process tuning, price factors, warranty and service.', 'MAO power supply FAQ, micro arc oxidation questions, MAO power supply selection', 'FAQ', 'Frequently Asked Questions', 'Selection, process, pricing, delivery and after-sales — the questions we hear most.', [('Services', 'service/'), ('FAQ', None)], content, schema=[T.faq_schema(faqs, 'en')], priority='0.85', pair='faq/', imgs=['assets/img/products/production.webp']))
    return pages


def _en_cases():
    import zh_company as Z
    pages = []
    cards = ''.join(f'<article class="case-card"><a class="cc-cover" href="{{{{en/cases/{c["slug"]}/}}}}" aria-label="{c["title_en"]}"><img src="{{{{{c["img"]}}}}}" alt="" loading="lazy"></a><div class="cc-body"><div class="cc-tag">{c["kind_en"]}</div><h3><a href="{{{{en/cases/{c["slug"]}/}}}}">{c["title_en"]}</a></h3><p>{c["excerpt_en"]}</p><a class="text-link" href="{{{{en/cases/{c["slug"]}/}}}}">View details {icon("arrow", "ico ico-sm")}</a></div></article>' for c in Z.CASES)
    content = f'''
<section class="section">
  <div class="container">
    {T.notice('Note: the case studies below are <strong>illustrative examples</strong> (anonymised, demo data) showing how a configuration is derived. They do not represent acceptance results of any specific customer. Replace with real project records before launch.', 'warn')}
    <div class="case-grid" style="margin-top:24px">{cards}</div>
  </div>
</section>
{T.cta('Want a case close to your process?', 'Tell us material, parts and capacity and we will prepare a targeted proposal (NDA available).', [('Contact an Engineer', 'en/inquiry/', 'primary'), ('View Products', 'en/products/', 'ghost-light')])}'''
    pages.append(_page('en/cases/', 'en-cases', 'cases', 'MAO Power Supply Case Studies & Project Records (Examples) | NH POWER', 'Illustrative micro-arc oxidation power supply cases: aluminium heat sink line, magnesium die casting sampling, titanium medical parts bipolar solution, 100 kW delivery record.', 'MAO power supply cases, micro arc oxidation applications, MAO project records', 'CASES & RECORDS', 'Case Studies', 'How the power configuration is derived from part and process requirements.', [('Cases', None)], content, priority='0.8', pair='cases/', imgs=['assets/img/products/production.webp', 'assets/img/products/model-100.webp']))

    en_bodies = {
        'aluminum-heatsink-line': ('<h2>Background (example)</h2><p>An aluminium processor planned a new MAO line for heat sinks of 300 × 120 × 40 mm, coated on both sides, 2 parts per rack and a 25-minute cycle, targeting 25–35 μm grey-white coating.</p><h2>Derivation</h2><p>Effective area per part is about 2.8 dm², so 5.6 dm² per rack. At 10 A/dm² and 650 V: I = 56 A, P = 36.4 kW; after optimisation the rack area was kept at 4.0 dm² and an <strong>NHWYDM750-50</strong> was selected with margin. Cooling and agitation were sized for 18–22 kW heat load to hold the bath at 15–30 °C.</p><h2>Recipe outline</h2><ul><li>Ignition: 9 A/dm² constant current for 2 min</li><li>Staged voltage rise to 650 V, then constant-voltage growth for 18 min</li><li>Staged current ramp-down for extinction</li><li>Bath over-temperature and pump-failure signals interlocked</li></ul><h2>Takeaways</h2><p>Heat sink fin area is easy to underestimate; cooling and agitation matter as much as the power supply; plan 100 kW headroom if rack count may grow.</p>'),
        'sample-magnesium-casting': ('<h2>Incoming parts (example)</h2><p>Three AZ91D magnesium die castings, about 160 × 90 × 12 mm, wall thickness 1.8–2.5 mm, with two M4 threaded holes and sharp corners.</p><h2>Process</h2><ol><li>Alkaline degreasing 5 min, weak acid activation 30 s, two DI water rinses</li><li>Low-current ignition at 5 A/dm², 200 Hz, 15% duty, soft start 1 s for 90 s</li><li>Voltage rise in 15 V steps every 30 s up to 380 V</li><li>Constant-voltage growth 12 min, then negative pulse at 2:1 ratio for 4 min; bath 22–26 °C</li><li>Staged ramp-down 60 s, rinse and dry</li></ol><h2>Result (example)</h2><p>Uniform silver-grey appearance, no burning at the threaded holes, coating about 12–16 μm, recommended NHWYDM750-30 with bipolar configuration and a 3-batch production trial.</p>'),
        'bipolar-ti-medical': ('<h2>Challenge (example)</h2><p>A medical device maker trialled TC4 titanium surgical parts with curved surfaces and holes, requiring a uniform ceramic layer, controlled dimensions and traceable process records.</p><h2>Configuration</h2><table class="data-table"><thead><tr><th>Item</th><th>Selection</th><th>Reason</th></tr></thead><tbody><tr><td>Model</td><td>NHWYDM-B 50 kW bipolar</td><td>3.2 dm² per rack with margin</td></tr><tr><td>Voltage</td><td>0–750 V / 0–250 V</td><td>Covers titanium process with headroom</td></tr><tr><td>Ratio</td><td>1:1–5:1 adjustable</td><td>Uniform field, densification</td></tr><tr><td>Control</td><td>DSP + PLC + touch screen, RS485, recipe storage</td><td>Traceability</td></tr></tbody></table><p>Process outline: 8 A/dm² ignition at 400 Hz / 20% duty; staged rise to 520 V and hold 12 min; 3:1 bipolar densification for 5 min; 60 s ramp-down. Validation and regulatory compliance for medical use remain with the customer.</p>'),
        'delivery-100kw': ('<h2>Order (example)</h2><p>An aluminium processor in East China ordered one NHWYDM750-100 (100 kW) for batch production, with site retrofit of the existing tank and cooling system.</p><h2>Factory acceptance test</h2><p>Appearance, insulation and dielectric, no-load 0–750 V / 0–250 V, CV/CC accuracy ≤1%, protection simulation and a 4-hour load run were completed and recorded.</p><h2>Site works</h2><ul><li>Incoming capacity, phase sequence and earthing verified</li><li>Output cables replaced, cathode and busbar connections checked</li><li>Bath temperature sensor and pump status interlocked and tested</li><li>No-load start, soft start, E-stop and alarms verified</li></ul><p>An on-part trial with the customer parts followed, then both parties signed the acceptance record against the technical agreement and the warranty period started.</p>'),
    }
    for c in Z.CASES:
        rel = 'en/cases/' + c['slug'] + '/'
        chips = ''.join(f'<span class="chip">{x}</span>' for x in c['meta_en'])
        content = f'''
<section class="section">
  <div class="container">
    <div class="article-layout">
      <article class="article-body">
        <div class="article-meta"><span class="am-cat">{c["kind_en"]}</span><span>{c["date"]}</span><span>NH POWER · Application Engineering</span></div>
        <div class="chips" style="margin-bottom:22px">{chips}</div>
        <div class="prose">{en_bodies[c["slug"]]}{T.notice('Illustrative example with anonymised demo data; not an acceptance result of any specific customer. Replace before launch.', 'warn')}</div>
        <div class="product-strip"><div class="ps-copy"><h3>Related product</h3><p>Explore the recommended power supply configuration and specifications.</p><a class="btn btn-primary" href="{{{{en/products/}}}}">View Products</a> <a class="btn btn-ghost" href="{{{{en/inquiry/}}}}">Request a Quote</a></div><div class="ps-imgs"><img src="{{{{{c["img"]}}}}}" alt="" loading="lazy"></div></div>
      </article>
      <aside class="article-aside">
        <div class="side-card blue"><h3>Have a similar project?</h3><p>Send your part details and capacity; our engineers reply within one business day.</p><p style="margin-top:10px">Tel: <a href="tel:{C.TEL}">{C.TEL}</a></p><div style="margin-top:12px"><a class="btn btn-white btn-sm" href="{{{{en/inquiry/}}}}">Contact Us</a></div></div>
        <div class="side-card"><h3>More cases</h3><ul class="aside-links">{''.join(f'<li><a class="text-link" href="{{{{en/cases/{x["slug"]}/}}}}">{x["crumb_en"]}</a></li>' for x in Z.CASES if x['slug'] != c['slug'])}</ul></div>
      </aside>
    </div>
  </div>
</section>'''
        pages.append(_page(rel, 'en-case-' + c['slug'], 'cases', c['title_en'].split(':')[0] + ' | NH POWER Case (Example)', c['excerpt_en'], 'MAO power supply case, ' + c['kind_en'].lower(), c['kind_en'].upper() + ' · CASE STUDY', c['title_en'], c['sub_en'], [('Cases', 'cases/'), (c['crumb_en'], None)], content, priority='0.65', pair='cases/' + c['slug'] + '/', imgs=[c['img']], og_type='article', og_image=c['img']))
    return pages


EN_POSTS = [
    {
        'slug': 'mao-process-and-power-supply', 'date': '2026-12-15', 'cover': 'assets/img/scenes/scene-cabinet.webp', 'cat': 'Technology',
        'title': 'Micro-Arc Oxidation Explained: Process, Coating and the Role of the Power Supply',
        'excerpt': 'What MAO is, the four stages of coating growth, the coating structure and why a high-voltage pulsed power supply is essential.',
        'body': '<p>Micro-arc oxidation (MAO), also called plasma electrolytic oxidation (PEO), grows a ceramic oxide layer in situ on valve metals such as aluminium, magnesium and titanium. The part is immersed in an electrolyte and connected as the anode; a pulsed power supply applies hundreds of volts between the part and the cathodes.</p><h2>Four stages</h2><ol><li><strong>Anodic oxidation:</strong> voltage rises, a thin oxide film forms.</li><li><strong>Spark discharge:</strong> the film breaks down and fine sparks appear.</li><li><strong>Micro-arc discharge:</strong> larger arcs grow the ceramic layer.</li><li><strong>Extinction:</strong> arcs fade and the coating densifies.</li></ol><h2>Coating structure</h2><p>An outer porous layer, an inner dense layer and a strong metallurgical bond with the substrate. The dense layer governs corrosion resistance and insulation.</p><h2>Why a dedicated power supply</h2><p>The load changes sharply as the coating grows. A MAO power supply must deliver 0–750 V positive and 0–250 V negative output, limit current quickly at ignition, support constant voltage / current / power modes and provide flexible pulse frequency, duty cycle and bipolar ratio.</p>',
    },
    {
        'slug': 'how-to-select-mao-power-supply', 'date': '2026-12-08', 'cover': 'assets/img/products/model-50.webp', 'cat': 'Selection',
        'title': 'How to Select a Micro-Arc Oxidation Power Supply in 5 Steps',
        'excerpt': 'From part material to power configuration: a practical five-step method with formula and worked example.',
        'body': '<p>Selecting a MAO power supply comes down to matching peak current and power at the process voltage, with margin for growth.</p><h2>The five steps</h2><ol><li><strong>Material and target:</strong> aluminium, magnesium or titanium; coating thickness and performance.</li><li><strong>Coating area:</strong> effective area per part × parts per rack, in dm².</li><li><strong>Peak current:</strong> I = J × S; typical J is 8–20 A/dm² for aluminium and titanium, 5–15 A/dm² for magnesium.</li><li><strong>Power:</strong> P = U × I ÷ 1000, then multiply by 1.2–1.3 for margin.</li><li><strong>Configuration:</strong> unipolar or bipolar, cooling, control, protection and scope.</li></ol><h2>Example</h2><p>A rack of aluminium heat sinks with 4 dm² at 12 A/dm² needs 48 A; at 680 V that is 32.6 kW, and with 25% margin 40.8 kW — an NHWYDM750-50 fits at 50 A / 50 kW. Always check both the current rating and the power rating.</p>',
    },
    {
        'slug': 'bipolar-vs-unipolar-pulse', 'date': '2026-11-30', 'cover': 'assets/img/products/bipolar.webp', 'cat': 'Technology',
        'title': 'Bipolar vs Unipolar Pulsed Power for Micro-Arc Oxidation',
        'excerpt': 'Waveform, coating density, growth rate, complex parts and cost — when a bipolar power supply is worth it.',
        'body': '<p>Unipolar pulsed supplies output positive pulses with zero-voltage gaps. Bipolar supplies add a negative pulse: the part briefly acts as a cathode, redistributing the electric field and heat at the surface.</p><h2>What the negative pulse does</h2><ul><li><strong>Peak shaving:</strong> reduces concentrated discharge on sharp edges and corners.</li><li><strong>Densification:</strong> helps densify the inner layer and relieve stress.</li><li><strong>Cooling:</strong> reduces heat accumulation, which helps magnesium and thin-wall parts.</li></ul><h2>When to choose bipolar</h2><p>Complex shapes with holes and deep cavities, magnesium and titanium alloys, high-end appearance or medical parts, and lines suffering uneven coatings or high rework. Validate with a side-by-side coupon test; the negative pulse can slightly reduce growth rate.</p>',
    },
    {
        'slug': 'troubleshooting-uneven-coating', 'date': '2026-11-22', 'cover': 'assets/img/scenes/scene-cabinet.webp', 'cat': 'Troubleshooting',
        'title': 'MAO Coating Uneven or Burning? Check These 5 Power-Side Causes First',
        'excerpt': 'Five power-supply related checks before changing your electrolyte: current display, cables, rack, parameters and records.',
        'body': '<p>Uneven coating and local burning are often blamed on the electrolyte first, but the power side is quicker to check.</p><ol><li><strong>Current display vs actual:</strong> verify with a clamp meter; recalibrate if drift is found.</li><li><strong>Output cables:</strong> undersized cables cause voltage drop and heat; check terminals and temperature rise.</li><li><strong>Rack contact:</strong> poor contact causes current concentration and burning; use multi-point contacts and clean contact points.</li><li><strong>Current density, frequency and duty cycle:</strong> too high current density or duty cycle overheats thin edges; lower first and adjust in small steps.</li><li><strong>Bath temperature and agitation:</strong> hotspots near the part cause uneven sparking; check circulation and temperature control.</li></ol><p>Also save the recipe and historical curve of each batch — the record is the fastest way to tell whether the problem is repeatable.</p>',
    },
]
EN_BY_SLUG = {p['slug']: p for p in EN_POSTS}


def _en_blog():
    pages = []
    cards = ''.join(f'<article class="blog-card" data-cat="{p["cat"].lower()}"><a class="bc-cover" href="{{{{en/blog/{p["slug"]}/}}}}" aria-label="{p["title"]}"><img src="{{{{{p["cover"]}}}}}" alt="{p["title"]}" loading="lazy" width="480" height="270"></a><div class="bc-body"><div class="bc-meta"><span class="bc-cat">{p["cat"]}</span><time datetime="{p["date"]}">{p["date"]}</time></div><h3><a href="{{{{en/blog/{p["slug"]}/}}}}">{p["title"]}</a></h3><p>{p["excerpt"]}</p><a class="text-link" href="{{{{en/blog/{p["slug"]}/}}}}">Read more {icon("arrow", "ico ico-sm")}</a></div></article>' for p in EN_POSTS)
    content = f'''
<section class="section">
  <div class="container">
    <div class="blog-toolbar"><span class="table-note" style="margin:0">Practical guides on MAO technology, selection, process and troubleshooting · {len(EN_POSTS)} articles</span></div>
    <div class="blog-grid">{cards}</div>
    {T.cta('Need a process answer for your parts?', 'Tell us the material, dimensions and target coating thickness; our engineers reply within one business day.', [('Request a Quote', 'en/inquiry/', 'primary'), ('Free Sampling', 'en/service/sample/', 'ghost-light')])}
  </div>
</section>'''
    pages.append(_page('en/blog/', 'en-blog', 'blog', 'Micro-Arc Oxidation Power Supply News & Technical Articles | NH POWER', 'Technical articles on micro-arc oxidation power supplies: working principle, selection, bipolar pulse and troubleshooting.', 'MAO power supply articles, micro arc oxidation technology, MAO selection guide', 'NEWS & ARTICLES', 'News & Technical Articles', 'Practical guides on MAO technology, selection, process and troubleshooting.', [('News', None)], content, priority='0.85', pair='blog/', imgs=['assets/img/products/model-50.webp']))
    for p in EN_POSTS:
        rel = f'en/blog/{p["slug"]}/'
        others = ''.join(f'<a class="related-post" href="{{{{en/blog/{o["slug"]}/}}}}"><span>{o["cat"]}</span><strong>{o["title"]}</strong></a>' for o in EN_POSTS if o['slug'] != p['slug'])
        content = f'''
<section class="section">
  <div class="container">
    <div class="article-layout">
      <article class="article-body">
        <div class="article-meta"><span class="am-cat">{p["cat"]}</span><time datetime="{p["date"]}">Published {p["date"]}</time><span>NH POWER · MAO Technology Team</span></div>
        <div class="prose">{p["body"]}</div>
        <div class="article-cta"><h3>Apply this to your own parts?</h3><p>Send material, dimensions and target thickness; we will recommend a power configuration. Or start with a free sampling trial.</p><a class="btn btn-white" href="{{{{en/inquiry/}}}}">Request a Quote</a> <a class="btn btn-ghost-light" href="{{{{en/service/sample/}}}}">Free Sampling</a></div>
      </article>
      <aside class="article-aside">
        <div class="side-card blue"><h3>Talk to an engineer</h3><p>Tel: <a href="tel:{C.TEL}">{C.TEL}</a><br>WhatsApp: <a href="{C.WHATSAPP_URL}" target="_blank" rel="noopener">{C.WHATSAPP}</a></p><div style="margin-top:12px"><a class="btn btn-white btn-sm" href="{{{{en/inquiry/}}}}">Contact Us</a></div></div>
        <div class="side-card"><h3>More articles</h3><ul class="aside-links">{''.join(f'<li><a class="text-link" href="{{{{en/blog/{o["slug"]}/}}}}">{o["title"]}</a></li>' for o in EN_POSTS if o['slug'] != p['slug'])}</ul></div>
      </aside>
    </div>
  </div>
</section>'''
        pages.append(_page(rel, 'en-blog-' + p['slug'], 'blog', p['title'] + ' | NH POWER', p['excerpt'], 'MAO power supply, ' + p['cat'].lower(), p['cat'].upper(), p['title'], p['excerpt'], [('News', 'blog/'), (p['cat'], None)], content, priority='0.7', pair=None, imgs=[p['cover']], og_type='article', og_image=p['cover']))
    return pages


def _en_company(all_en_pages=None):
    pages = []
    # about
    content = f'''
<section class="section">
  <div class="container">
    <div class="about-intro-grid">
      <div>
        <div class="kicker">ABOUT NH POWER</div>
        <h2 style="font-size:30px;margin:8px 0 16px">Focused on MAO power supplies and surface treatment systems</h2>
        <div class="prose" style="max-width:620px">
          <p>{C.COMPANY_EN} is based in {C.ADDRESS_EN}. We develop and build micro-arc oxidation power supplies, bipolar pulsed power supplies and turnkey surface treatment systems for aluminium, magnesium and titanium alloys.</p>
          <p>Our range covers 20 kW to 300 kW, from laboratory process development to volume production lines, with non-standard engineering and turnkey delivery. Our team combines power electronics, PLC control and surface treatment process know-how, so we discuss parts and coating targets before proposing a configuration.</p>
        </div>
        <div class="about-tag-grid"><div class="about-tag"><strong>20–300 kW</strong><span>Power range</span></div><div class="about-tag"><strong>6 series</strong><span>Lab, production, high-power, bipolar, turnkey, custom</span></div><div class="about-tag"><strong>1-to-1</strong><span>Process &amp; selection support</span></div></div>
      </div>
      <div class="about-photo"><img src="{{{{assets/img/scenes/scene-workshop.webp}}}}" alt="NH POWER assembly workshop" width="864" height="864" loading="lazy"></div>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">HOW WE WORK</div><h2>What you can expect</h2></div>
    {T.steps(['Understand parts and process first — configuration follows.', 'Use data: sample parts to validate feasibility before scaling.', 'Write the boundaries clearly: parameters, scope, acceptance, documents and service in the technical agreement.', 'Stay for the long run: installation, training, inspection, spares and process improvement.'], lang='en')}
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px"><a class="btn btn-primary" href="{{{{en/about/factory/}}}}">Factory &amp; Equipment</a><a class="btn btn-ghost" href="{{{{en/contact/}}}}">Contact Us</a><a class="btn btn-ghost" href="{{{{en/service/sample/}}}}">Free Sampling</a></div>
  </div>
</section>'''
    pages.append(_page('en/about/', 'en-about', 'about', 'About NH POWER — Jinan Nenghua Mechanical & Electrical Equipment Co., Ltd.', 'Jinan Nenghua Mechanical & Electrical Equipment Co., Ltd. builds micro-arc oxidation power supplies (20–300 kW), bipolar pulse power supplies and turnkey systems.', 'NH POWER, Jinan Nenghua, MAO power supply manufacturer', 'ABOUT US', 'About NH POWER', 'MAO power supplies and turnkey surface treatment systems — power + process know-how for stable production.', [('About', None)], content, priority='0.8', pair='about/', imgs=['assets/img/products/turnkey.webp']))

    # factory
    content = f'''
<section class="section">
  <div class="container">
    <p class="page-lead">Our production and inspection follow four stages: assembly and wiring, electrical commissioning, factory acceptance testing and packing. The photos show our cabinets, internal wiring and production area.</p>
    <div class="gallery">
      <figure><img src="{{{{assets/img/scenes/scene-row.webp}}}}" alt="Rows of MAO power supply cabinets" loading="lazy"><figcaption><b>Cabinets ready for delivery</b> · standard assembly and pre-shipment checks</figcaption></figure>
      <figure><img src="{{{{assets/img/scenes/scene-cabinet.webp}}}}" alt="Cabinet internal wiring" loading="lazy"><figcaption><b>Inside a cabinet</b> · power modules, control boards and wiring</figcaption></figure>
      <figure><img src="{{{{assets/img/scenes/scene-workshop.webp}}}}" alt="NH POWER workshop" loading="lazy"><figcaption><b>Workshop</b> · cabinets in place and checks before delivery</figcaption></figure>
      <figure><img src="{{{{assets/img/scenes/scene-montage.webp}}}}" alt="Production area" loading="lazy"><figcaption><b>Production area</b> · multi-cabinet commissioning and testing</figcaption></figure>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <div class="section-head"><div class="kicker">QUALITY CONTROL</div><h2>From assembly to delivery</h2></div>
    {T.steps(['Incoming inspection: key components checked against the list and certificates.', 'Assembly & wiring: busbar, terminals, earthing, labels and separation of HV and LV wiring.', 'Electrical commissioning: insulation check, control logic, sampling calibration, soft start and protection thresholds.', 'Factory acceptance test: no-load, load, CV/CC accuracy, protection, continuous run and communication, recorded.', 'Packing & shipping: documents and accessories checked, packed per contract.'], lang='en')}
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px"><a class="btn btn-primary" href="{{{{en/contact/}}}}">Book a Factory Visit or Video Tour</a><a class="btn btn-ghost" href="{{{{en/service/acceptance/}}}}">Acceptance &amp; Delivery</a></div>
  </div>
</section>'''
    pages.append(_page('en/about/factory/', 'en-about-factory', 'about', 'Factory & Equipment — MAO Power Supply Assembly and Testing | NH POWER', 'NH POWER factory and testing: cabinet assembly and wiring, electrical commissioning, factory acceptance test and packing. Factory visits and video tours available.', 'MAO power supply factory, micro arc oxidation power supply manufacturer, MAO factory testing', 'FACTORY & EQUIPMENT', 'Factory & Equipment', 'Assembly, wiring, commissioning and factory testing before every cabinet ships.', [('About', 'about/'), ('Factory & Equipment', None)], content, priority='0.7', pair='about/factory/', imgs=['assets/img/products/high-power.webp'], extra={'banner': {'kicker': 'FACTORY & EQUIPMENT', 'title': 'Factory & Equipment', 'sub': 'Assembly, wiring, commissioning and factory testing before every cabinet ships.', 'bg': 'assets/img/scenes/scene-row.webp', 'class': 'workshop', 'imgs': ['assets/img/products/high-power.webp']}}))

    # contact
    content = f'''
<section class="section">
  <div class="container">
    <div class="contact-grid">
      <div>
        <div class="contact-cards">
          <div class="contact-card"><div class="ico-badge">{icon("pin", "ico")}</div><div><h3>Address</h3><p>{C.ADDRESS_EN}</p></div></div>
          <div class="contact-card"><div class="ico-badge">{icon("headset", "ico")}</div><div><h3>Service Hotline</h3><a href="tel:{C.TEL}">{C.TEL}</a><p>{C.HOURS_EN}</p></div></div>
          <div class="contact-card"><div class="ico-badge">{icon("phone", "ico")}</div><div><h3>Mobile / WeChat</h3><a href="tel:{C.MOBILE}">{C.WHATSAPP}</a><p>Add WeChat and send part photos for a quick evaluation</p></div></div>
          <div class="contact-card"><div class="ico-badge">{icon("mail", "ico")}</div><div><h3>Email</h3><a href="mailto:{C.EMAIL}">{C.EMAIL}</a><p>Technical documents, quotations and projects</p></div></div>
          <div class="contact-card"><div class="ico-badge">{icon("whatsapp", "ico")}</div><div><h3>WhatsApp</h3><a href="{C.WHATSAPP_URL}" target="_blank" rel="noopener">{C.WHATSAPP}</a><p>Fast chat for overseas customers</p></div></div>
          <div class="contact-card"><div class="ico-badge">{icon("doc", "ico")}</div><div><h3>Request a Quote</h3><a href="{{{{en/inquiry/}}}}">Fill in the inquiry form →</a><p>Configuration and quotation within 1 business day</p></div></div>
        </div>
        <div class="prose" style="margin-top:26px">
          <p>We welcome factory visits, video tours and on-site surveys. Please book in advance by phone, WeChat or email so that the right engineers can be arranged for your project.</p>
        </div>
      </div>
      <div class="qr-panel">
        <img src="{{{{assets/img/wechat-qr.png}}}}" alt="WeChat QR code" width="196" height="202" loading="lazy">
        <h3>Scan WeChat · Process Engineer</h3>
        <p>Please mention "MAO power supply + company name" when adding us.</p>
        <div style="margin-top:14px;display:grid;gap:10px"><a class="btn btn-primary" href="{{{{en/inquiry/}}}}">Request a Quote</a><a class="btn btn-ghost" href="tel:{C.MOBILE}">Call {C.MOBILE_DISPLAY_EN}</a></div>
      </div>
    </div>
  </div>
</section>'''
    pages.append(_page('en/contact/', 'en-contact', 'contact', 'Contact NH POWER — Jinan Nenghua Mechanical & Electrical Equipment Co., Ltd.', f'Contact NH POWER: {C.ADDRESS_EN}; Tel {C.TEL}; Mobile/WeChat/WhatsApp {C.WHATSAPP}; Email {C.EMAIL}. Request a quote or free sampling.', 'contact MAO power supply manufacturer, NH POWER contact, micro arc oxidation power supply supplier', 'CONTACT US', 'Contact Us', 'Phone, WeChat, WhatsApp, email or online inquiry — reply within one business day.', [('Contact', None)], content, schema=[{'@context': 'https://schema.org', '@type': 'ContactPage', 'name': 'Contact NH POWER', 'url': T.url_for('en/contact/')}], priority='0.8', pair='contact/', imgs=['assets/img/products/model-50.webp']))

    # inquiry
    prod_opts = ['Not sure yet / need a recommendation', 'Laboratory R&D Type (20–30 kW)', 'Standard Production Type (50–100 kW)', 'High-Power Line Type (120–300 kW)', 'Bipolar Pulse Custom Type', 'Turnkey System', 'Custom / Retrofit', 'Spare parts / Service / Other']
    app_opts = ['Aluminum alloy', 'Magnesium alloy', 'Titanium alloy', 'Other / not sure']
    po = ''.join(f'<option value="{x}">{x}</option>' for x in prod_opts)
    ao = ''.join(f'<option value="{x}">{x}</option>' for x in app_opts)
    content = f'''
<section class="section">
  <div class="container">
    <div class="contact-grid">
      <div class="form-card">
        <h2>Request a Quote</h2>
        <p class="form-sub">Please include part material, area and capacity if possible. Our engineers reply within 1 business day with a configuration proposal and itemised quotation. Fields marked <span style="color:#d04545">*</span> are required.</p>
        <form id="inquiryForm" class="form-grid" action="mailto:{C.EMAIL}" method="post" enctype="text/plain" data-thanks="../thanks/index.html" novalidate>
          <div class="form-field"><label for="f-name">Your name<span class="req">*</span></label><input id="f-name" name="name" type="text" placeholder="Mr. / Ms. / Dr." autocomplete="name" required></div>
          <div class="form-field"><label for="f-company">Company / Institution</label><input id="f-company" name="company" type="text" placeholder="Company or university" autocomplete="organization"></div>
          <div class="form-field"><label for="f-phone">Phone<span class="req">*</span></label><input id="f-phone" name="phone" type="tel" placeholder="Phone with country code" autocomplete="tel" required></div>
          <div class="form-field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" placeholder="For quotation and documents" autocomplete="email"></div>
          <div class="form-field"><label for="f-im">WeChat / WhatsApp</label><input id="f-im" name="im" type="text" placeholder="Optional"></div>
          <div class="form-field"><label for="f-product">Product of interest</label><select id="f-product" name="product">{po}</select></div>
          <div class="form-field"><label for="f-application">Substrate</label><select id="f-application" name="application">{ao}</select></div>
          <div class="form-field"><label for="f-capacity">Part area / capacity (optional)</label><input id="f-capacity" name="capacity" type="text" placeholder="e.g. 2 dm² per part, 4 per rack, 20 racks/day"></div>
          <div class="form-field full"><label for="f-message">Requirement<span class="req">*</span></label><textarea id="f-message" name="message" placeholder="Please describe material and grade, dimensions, target coating thickness/performance, existing equipment and site conditions." required></textarea></div>
          <label class="form-consent"><input type="checkbox" name="consent" required><span>I have read and agree to the <a href="{{{{en/privacy/}}}}" style="color:var(--blue)">Privacy Policy</a> and agree that my information is used for this inquiry only.</span></label>
          <div class="form-message" id="formMessage" role="alert"></div>
          <div class="form-actions"><button class="btn btn-primary" type="submit">Submit Inquiry</button><span class="form-hint">Submitting opens your email client to send to {C.EMAIL}. You can also call {C.TEL} or WhatsApp {C.WHATSAPP}.</span></div>
        </form>
      </div>
      <aside class="qr-panel">
        <img src="{{{{assets/img/wechat-qr.png}}}}" alt="WeChat QR code" width="196" height="202" loading="lazy">
        <h3>Faster: add us on WeChat</h3>
        <p>Scan to add our engineer and send part photos and dimensions.</p>
        <div style="margin-top:14px;display:grid;gap:10px"><a class="btn btn-primary" href="{C.WHATSAPP_URL}" target="_blank" rel="noopener">WhatsApp {C.WHATSAPP}</a><a class="btn btn-ghost" href="tel:{C.TEL}">Hotline {C.TEL}</a></div>
        <p style="margin-top:14px;font-size:12px">Working hours: {C.HOURS_EN}<br>Email: {C.EMAIL}</p>
      </aside>
    </div>
  </div>
</section>'''
    pages.append(_page('en/inquiry/', 'en-inquiry', 'contact', 'Request a Quote — Micro-Arc Oxidation Power Supply | NH POWER', 'Request a quote for a micro-arc oxidation power supply: send part material, area, coating target and capacity; reply within one business day.', 'MAO power supply quote, micro arc oxidation power supply inquiry, request quotation', 'REQUEST A QUOTE', 'Request a Quote', 'Tell us about your parts and process; receive a configuration proposal and itemised quote within 1 business day.', [('Contact', 'contact/'), ('Request a Quote', None)], content, priority='0.85', pair='inquiry/', imgs=['assets/img/products/model-50.webp']))

    # thanks
    content = f'''
<section class="section">
  <div class="container" style="max-width:860px">
    <div class="notfound" style="background:none;padding:20px 0 10px">
      <div style="font-size:64px;line-height:1;color:var(--blue)">{icon("check", "ico")}</div>
      <h2 style="font-size:30px;margin:16px 0 10px">Thank you for your inquiry!</h2>
      <p>We have received your inquiry request (if you sent it through your email client, please confirm the email was sent). Our engineers will contact you within <strong>one business day</strong> with a configuration proposal and quotation.</p>
      <div class="nf-actions" style="margin-top:22px"><a class="btn btn-primary" href="{{{{en/blog/}}}}">Read Technical Articles</a><a class="btn btn-ghost" href="{{{{en/products/}}}}">View Products</a><a class="btn btn-ghost" href="{{{{en/service/sample/}}}}">Free Sampling</a></div>
    </div>
    <div class="side-card blue" style="margin-top:16px"><h3>Need a faster reply?</h3><p>Tel: <a href="tel:{C.TEL}">{C.TEL}</a>　WhatsApp / WeChat: <a href="{C.WHATSAPP_URL}" target="_blank" rel="noopener">{C.WHATSAPP}</a><br>Email: <a href="mailto:{C.EMAIL}">{C.EMAIL}</a>　Working hours: {C.HOURS_EN}</p></div>
  </div>
</section>'''
    pages.append(_page('en/thanks/', 'en-thanks', 'contact', 'Thank You for Your Inquiry | NH POWER', 'Thank you for your inquiry. Our engineers will contact you within one business day.', '', 'THANK YOU', 'Inquiry Received', 'Thank you for your trust — we will get back to you shortly.', [('Contact', 'contact/'), ('Request a Quote', 'inquiry/'), ('Thank You', None)], content, priority='0.2', changefreq='yearly', pair='thanks/', extra={'noindex': True, 'banner': {'kicker': 'THANK YOU', 'title': 'Inquiry Received', 'sub': 'Thank you for your trust — we will get back to you shortly.', 'class': 'compact', 'bg': BG}}))

    # privacy
    addr = C.ADDRESS_EN
    body = f'''
<p>Effective date: December 26, 2026</p>
<p>{C.COMPANY_EN} ("we", "us") respects your personal information and privacy. This policy explains how we collect, use, store and protect information when you use this website or contact us by phone, WeChat, WhatsApp or email.</p>
<h2>1. Information we collect</h2><ul><li><strong>Information you provide:</strong> name, company, phone, email, WeChat/WhatsApp account, part and process requirements (from the inquiry form, phone, WeChat or email).</li><li><strong>Access and device information:</strong> server logs (IP address, browser type, access time and pages) may be recorded for security and stability. We do not currently use third-party advertising cookies.</li></ul>
<h2>2. How we use it</h2><ul><li>Respond to inquiries, provide selection advice, quotations, sampling and after-sales support;</li><li>Send project-related technical documents or product information with your consent;</li><li>Improve our website and services and ensure security;</li><li>Comply with legal obligations.</li></ul>
<h2>3. Sharing and disclosure</h2><p>We do not sell your personal information. We only share necessary information with service providers where required to fulfil your request (e.g., logistics or third-party testing), or where required by law or judicial authorities, and we require confidentiality.</p>
<h2>4. Storage and security</h2><p>We keep your information only as long as necessary for the purposes above and apply reasonable technical and organisational safeguards. Internet transmission is not absolutely secure; avoid sending sensitive commercial secrets through public channels. We can sign an NDA on request.</p>
<h2>5. Your rights</h2><p>You may request access to, correction or deletion of your personal information, or withdraw consent, by contacting us. Deleting information may affect our ability to provide quotations, sampling or support.</p>
<h2>6. Cookies and third-party links</h2><p>This website is mainly static. Links to third parties (such as WhatsApp) are governed by their own privacy policies.</p>
<h2>7. Updates</h2><p>We may update this policy and publish the latest version with its effective date on this page.</p>
<h2>8. Contact us</h2><p>{C.COMPANY_EN}<br>Address: {addr}<br>Tel: {C.TEL}　Mobile / WeChat / WhatsApp: {C.WHATSAPP}<br>Email: {C.EMAIL}</p>'''
    content = f'<section class="section"><div class="container"><div class="prose narrow">{body}</div></div></section>'
    pages.append(_page('en/privacy/', 'en-privacy', 'contact', 'Privacy Policy | NH POWER', 'Privacy policy of Jinan Nenghua Mechanical & Electrical Equipment Co., Ltd.: what information we collect, how we use, share and protect it, and your rights.', 'privacy policy, NH POWER privacy', 'PRIVACY POLICY', 'Privacy Policy', 'How we use and protect the personal information you provide.', [('Privacy Policy', None)], content, priority='0.3', changefreq='yearly', pair='privacy/'))

    # sitemap EN (built later by build with all en pages)
    return pages


def en_sitemap_page(en_pages):
    groups = [
        ('Home & Products', lambda r: r == 'en/' or r.startswith('en/products/')),
        ('Applications & Industries', lambda r: r.startswith('en/applications/') or r.startswith('en/industries/')),
        ('Technology & Selection', lambda r: r.startswith('en/technology/') or r.startswith('en/selection/') or r == 'en/faq/'),
        ('Services', lambda r: r.startswith('en/service/') or r == 'en/downloads/'),
        ('Cases & News', lambda r: r.startswith('en/cases/') or r.startswith('en/blog/')),
        ('About & Contact', lambda r: r.startswith('en/about/') or r in ('en/contact/', 'en/inquiry/', 'en/privacy/', 'en/sitemap/')),
    ]
    html = ''
    for name, pred in groups:
        lis = ''
        for p in en_pages:
            r = p['rel']
            if not pred(r):
                continue
            if r == 'en/':
                label = 'Home'
            elif r.startswith('en/blog/') and r != 'en/blog/':
                label = p['title'].split(' | ')[0]
            elif p.get('crumbs'):
                label = p['crumbs'][-1][0]
            else:
                label = p['banner']['title']
            lis += f'<li><a href="{{{{{r}}}}}"><span>{label}</span></a></li>'
        html += f'<div class="sitemap-card"><h2>{name}</h2><ul>{lis}</ul></div>'
    content = f'<section class="section"><div class="container"><p class="page-lead">All pages of the English site. Machine-readable index: <a href="{{{{sitemap.xml}}}}" style="color:var(--blue)">sitemap.xml</a> · <a href="{{{{llms.txt}}}}" style="color:var(--blue)">llms.txt</a> · <a href="{{{{}}}}" style="color:var(--blue)">Chinese edition</a></p><div class="sitemap-grid">{html}</div></div></section>'
    return _page('en/sitemap/', 'en-sitemap', None, 'Site Map | NH POWER', 'Site map of the NH POWER English website: products, applications, technology, selection tools, services, cases, news and contact.', 'site map, NH POWER sitemap', 'SITE MAP', 'Site Map', 'Index of all English pages.', [('Site Map', None)], content, priority='0.3', changefreq='weekly', pair='sitemap/')


def _en_home():
    from en_pages import EN_POSTS  # self reference safe

    def slide(active, bg, kicker, h1, sub, ctas, prods, alt):
        cs = ''.join(f'<a class="btn btn-{st}" href="{{{{{r}}}}}">{l}</a>' for l, r, st in ctas)
        ps = ''.join(f'<img src="{{{{{p}}}}}" alt="{alt}" loading="lazy">' for p in prods)
        return f'''
      <div class="hero-slide{' active' if active else ''}" aria-hidden="{'false' if active else 'true'}">
        <div class="hero-bg" style="background-image:url('{{{{{bg}}}}}')"></div>
        <div class="container hero-copy"><div class="hero-kicker">{kicker}</div><h1>{h1}</h1><p class="hero-sub">{sub}</p><div class="hero-cta">{cs}</div></div>
        <div class="hero-products">{ps}</div>
      </div>'''
    slides = (
        slide(True, 'assets/img/bg/bg-hero-1.jpg', 'MICRO-ARC OXIDATION POWER SUPPLY',
              'MAO Power Supplies 20–300 kW',
              'Positive 0–750 V, negative 0–250 V, 30 Hz–3 kHz pulse, CV / CC / CP — for aluminium, magnesium and titanium from lab to production line.',
              [('View Products', 'en/products/', 'primary'), ('Request a Quote', 'en/inquiry/', 'ghost-light')],
              ['assets/img/products/model-50.webp', 'assets/img/products/model-100.webp', 'assets/img/products/bipolar.webp'], 'Micro-arc oxidation power supply') +
        slide(False, 'assets/img/bg/bg-hero-2.jpg', 'PRODUCTION LINE · BIPOLAR PULSE',
              'Standard & Bipolar Pulse Models',
              'NHWYDM750-20/30/50/100 standard models and 20–300 kW bipolar supplies with independent positive / negative pulses, ratio 1:1–15:1.',
              [('Bipolar Pulse Type', 'en/products/bipolar/', 'primary'), ('Compare Models', 'en/products/compare/', 'ghost-light')],
              ['assets/img/products/production.webp', 'assets/img/products/model-30.webp', 'assets/img/products/lab.webp'], 'Standard production MAO power supply') +
        slide(False, 'assets/img/bg/bg-banner.jpg', 'FREE SAMPLING · CALCULATOR · TURNKEY',
              'Sample first, select with data, go turnkey',
              'Send 2–3 parts for a free sampling trial; estimate current, power and model online; get power supply, tank, cooling and training from one supplier.',
              [('Free Sampling', 'en/service/sample/', 'primary'), ('Open Calculator', 'en/selection/calculator/', 'ghost-light')],
              ['assets/img/products/turnkey.webp', 'assets/img/products/custom.webp', 'assets/img/products/model-20.webp'], 'Turnkey MAO system')
    )
    hero = f'''
<section class="hero" id="hero" aria-label="Micro-arc oxidation power supplies">
  {slides}
  <button class="hero-arrow hero-prev" type="button" data-hero-prev aria-label="Previous">{icon("arrow", "ico")}</button>
  <button class="hero-arrow hero-next" type="button" data-hero-next aria-label="Next">{icon("arrow", "ico")}</button>
  <div class="hero-dots" role="tablist" aria-label="Slides">
    <button class="hero-dot active" type="button" aria-label="Slide 1" aria-current="true"></button>
    <button class="hero-dot" type="button" aria-label="Slide 2" aria-current="false"></button>
    <button class="hero-dot" type="button" aria-label="Slide 3" aria-current="false"></button>
  </div>
</section>'''
    services = f'''
<section class="home-services">
  <div class="container">
    <div class="hs-head"><div class="kicker">PRODUCTS &amp; SOLUTIONS</div><h2>MAO Power Supply Products &amp; Services</h2><p class="hs-sub">From a single power supply to a complete process cell: choose products by power, waveform and process, and configuration by parts, material and capacity.</p></div>
    <div class="service-cols">
      <div class="service-col"><div class="sc-icon">{icon("bolt", "ico")}</div><h3>Power Supplies</h3><div class="sc-arrow">{icon("chev-down", "ico")}</div><ul><li><a href="{{{{en/products/lab/}}}}">Laboratory R&amp;D 20–30 kW</a></li><li><a href="{{{{en/products/production/}}}}">Standard Production 20–100 kW</a></li><li><a href="{{{{en/products/high-power/}}}}">High-Power Line 120–300 kW</a></li><li><a href="{{{{en/products/bipolar/}}}}">Bipolar Pulse Custom</a></li></ul></div>
      <div class="service-col"><div class="sc-icon">{icon("layers", "ico")}</div><h3>Applications</h3><div class="sc-arrow">{icon("chev-down", "ico")}</div><ul><li><a href="{{{{en/applications/aluminum/}}}}">Aluminum Alloy</a></li><li><a href="{{{{en/applications/magnesium/}}}}">Magnesium Alloy</a></li><li><a href="{{{{en/applications/titanium/}}}}">Titanium Alloy</a></li><li><a href="{{{{en/applications/}}}}">All Applications</a></li></ul></div>
      <div class="service-col"><div class="sc-icon">{icon("target", "ico")}</div><h3>Selection Tools</h3><div class="sc-arrow">{icon("chev-down", "ico")}</div><ul><li><a href="{{{{en/selection/guide/}}}}">5-Step Selection Guide</a></li><li><a href="{{{{en/selection/calculator/}}}}">Online Calculator</a></li><li><a href="{{{{en/technology/process-reference/}}}}">Process Reference</a></li><li><a href="{{{{en/faq/}}}}">FAQ</a></li></ul></div>
      <div class="service-col"><div class="sc-icon">{icon("headset", "ico")}</div><h3>Services</h3><div class="sc-arrow">{icon("chev-down", "ico")}</div><ul><li><a href="{{{{en/service/sample/}}}}">Free Sampling</a></li><li><a href="{{{{en/service/acceptance/}}}}">Acceptance &amp; Delivery</a></li><li><a href="{{{{en/service/installation/}}}}">Installation &amp; Training</a></li><li><a href="{{{{en/service/support/}}}}">After-sales &amp; Spares</a></li></ul></div>
    </div>
  </div>
</section>'''
    products = f'''
<section class="section" id="home-products">
  <div class="container">
    <div class="section-head center-head" style="text-align:center;margin-left:auto;margin-right:auto"><div class="kicker">PRODUCT CENTER</div><h2>Product Center</h2><p class="section-sub">Six product series for lab, production, high-power and custom requirements. Actual supply is subject to the signed technical agreement.</p></div>
    {T.series_tabs(lang='en')}
    {T.series_grid(lang='en')}
    <div style="text-align:center;margin-top:26px"><a class="btn btn-ghost" href="{{{{en/products/compare/}}}}">Compare standard models</a></div>
  </div>
</section>'''
    apps = ''.join(f'<a class="app-item" href="{{{{{a["href_en"]}}}}}"><span class="ai-ico">{icon(a["icon"], "ico")}</span><span><strong>{a["en"]}</strong><span>{a["desc_en"]}</span></span></a>' for a in C.APPLICATIONS_LIST)
    home_apps = f'''
<section class="home-apps">
  <div class="container">
    <div class="section-head"><div class="kicker">APPLICATIONS</div><h2>Applications &amp; Industries</h2><p class="section-sub">Aluminium, magnesium and titanium alloys, plus aerospace, automotive, 3C electronics, medical devices and general industry.</p></div>
    <div class="app-strip">{apps}</div>
  </div>
</section>'''
    about = f'''
<section class="about-band">
  <div class="about-band-bg" style="background-image:url('{{{{assets/img/bg/bg-about.jpg}}}}')"></div>
  <div class="container">
    <div class="about-head"><div class="kicker">ABOUT NH POWER</div><h2>About NH POWER</h2><div class="about-line"></div><p class="about-text">{C.COMPANY_EN} focuses on micro-arc oxidation power supplies, bipolar pulse power supplies and turnkey surface treatment systems, covering 20–300 kW, custom engineering, free sampling and full-lifecycle service. We understand parts and process first, then configure the power supply.</p></div>
    <div class="about-stats"><div class="about-stat"><b>20–300 kW</b><span>Power range</span></div><div class="about-stat"><b>6 series</b><span>Lab / production / high-power / bipolar / turnkey / custom</span></div><div class="about-stat"><b>12 months</b><span>Standard warranty (per contract)</span></div><div class="about-stat"><b>1 business day</b><span>Selection &amp; quotation response</span></div></div>
    <div class="about-links"><a href="{{{{en/about/}}}}"><span class="al-icon">{icon("users", "ico")}</span>About Us</a><a href="{{{{en/products/}}}}"><span class="al-icon">{icon("bolt", "ico")}</span>Products</a><a href="{{{{en/service/sample/}}}}"><span class="al-icon">{icon("flask", "ico")}</span>Free Sampling</a><a href="{{{{en/blog/}}}}"><span class="al-icon">{icon("book", "ico")}</span>Articles</a><a href="{{{{en/inquiry/}}}}"><span class="al-icon">{icon("chat", "ico")}</span>Request a Quote</a></div>
  </div>
</section>'''
    news_cards = ''
    md = {'01': 'Jan', '02': 'Feb', '03': 'Mar', '04': 'Apr', '05': 'May', '06': 'Jun', '07': 'Jul', '08': 'Aug', '09': 'Sep', '10': 'Oct', '11': 'Nov', '12': 'Dec'}
    for p in EN_POSTS[:3]:
        d = p['date']
        news_cards += (f'<article class="news-card"><div class="nc-date"><b>{d[5:]}</b><span>{d[:4]}</span><span class="nc-cat">{p["cat"]}</span></div>'
                       f'<h3 class="nc-title"><a href="{{{{en/blog/{p["slug"]}/}}}}">{p["title"]}</a></h3>'
                       f'<a class="nc-cover" href="{{{{en/blog/{p["slug"]}/}}}}" aria-label="{p["title"]}"><img src="{{{{{p["cover"]}}}}}" alt="{p["title"]}" loading="lazy"></a>'
                       f'<p class="nc-excerpt">{p["excerpt"]}</p><div class="nc-foot"><a class="news-more" href="{{{{en/blog/{p["slug"]}/}}}}">Read more {icon("arrow", "ico ico-xs")}</a></div></article>')
    news = f'''
<section class="home-news">
  <div class="container">
    <div class="news-head"><div class="news-title"><span class="nt-big">NEWS</span><span class="nt-cn">News &amp; Articles</span><span class="nt-en">MAO technology &amp; selection</span></div><a class="btn btn-ghost btn-sm" href="{{{{en/blog/}}}}">All articles {icon("arrow", "ico ico-sm")}</a></div>
    <div class="news-grid">{news_cards}</div>
  </div>
</section>'''
    content = hero + services + products + home_apps + about + news + T.cta('Not sure how much power you need?', 'Send material, dimensions, rack count and target thickness; our engineers reply within one business day with a configuration proposal.', [('Request a Quote', 'en/inquiry/', 'primary'), ('Call +86 531 6868 4888', 'tel:' + C.TEL, 'ghost-light')])
    return {
        'lang': 'en', 'rel': 'en/', 'key': 'en-home', 'nav': 'home',
        'title': 'Micro-Arc Oxidation Power Supply 20–300 kW | NH POWER',
        'desc': f'{C.COMPANY_EN} supplies micro-arc oxidation power supplies from 20 kW to 300 kW: 0–750 V positive / 0–250 V negative, 30 Hz–3 kHz pulse, CV/CC/CP, bipolar pulse, turnkey systems, free sampling. Tel {C.TEL}.',
        'keywords': 'micro arc oxidation power supply, MAO power supply, plasma electrolytic oxidation power supply, bipolar pulse power supply, MAO equipment manufacturer',
        'banner': None, 'crumbs': [], 'content': content,
        'schema': [{'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'Micro-Arc Oxidation Power Supply | NH POWER', 'url': C.BASE_URL + '/en/', 'isPartOf': {'@id': C.BASE_URL + '/#website'}, 'description': 'Micro-arc oxidation power supplies 20–300 kW for aluminum, magnesium and titanium surface treatment.'}],
        'priority': '1.0', 'changefreq': 'daily', 'pair': '',
    }


def all_pages():
    pages = [_en_home()]
    pages += _en_products()
    pages += _en_apps()
    pages += _en_tech()
    pages += _en_service()
    pages += _en_cases()
    pages += _en_blog()
    pages += _en_company()
    return pages