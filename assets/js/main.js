/* 能华机电 · 微弧氧化电源官网 交互脚本（原生 JS，无外部依赖） */
(function () {
  'use strict';

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  document.addEventListener('DOMContentLoaded', function () {

    var EN = (document.documentElement.lang || '').indexOf('en') === 0;

    /* ---------- 移动端导航 ---------- */
    var header = $('#siteHeader');
    var navToggle = $('#navToggle');
    if (header && navToggle) {
      navToggle.addEventListener('click', function () {
        var open = header.classList.toggle('nav-open');
        navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      document.addEventListener('click', function (e) {
        if (header.classList.contains('nav-open') && !header.contains(e.target)) {
          header.classList.remove('nav-open');
          navToggle.setAttribute('aria-expanded', 'false');
        }
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && header.classList.contains('nav-open')) {
          header.classList.remove('nav-open');
          navToggle.setAttribute('aria-expanded', 'false');
        }
      });
    }

    /* ---------- 首页 Hero 轮播 ---------- */
    var hero = $('.hero');
    if (hero) {
      var slides = $$('.hero-slide', hero);
      var dots = $$('.hero-dot', hero);
      var cur = 0, timer = null, DURATION = 6800;

      function go(n, user) {
        if (slides.length < 1) return;
        cur = (n + slides.length) % slides.length;
        slides.forEach(function (s, i) {
          s.classList.toggle('active', i === cur);
          s.setAttribute('aria-hidden', i === cur ? 'false' : 'true');
        });
        dots.forEach(function (d, i) {
          d.classList.toggle('active', i === cur);
          d.setAttribute('aria-current', i === cur ? 'true' : 'false');
        });
      }
      function start() {
        if (slides.length < 2) return;
        stop();
        timer = setInterval(function () { go(cur + 1); }, DURATION);
      }
      function stop() { if (timer) { clearInterval(timer); timer = null; } }

      var prev = $('[data-hero-prev]', hero), next = $('[data-hero-next]', hero);
      if (prev) prev.addEventListener('click', function () { go(cur - 1, true); start(); });
      if (next) next.addEventListener('click', function () { go(cur + 1, true); start(); });
      dots.forEach(function (d, i) {
        d.addEventListener('click', function () { go(i, true); start(); });
      });
      hero.addEventListener('mouseenter', stop);
      hero.addEventListener('mouseleave', start);
      hero.addEventListener('focusin', stop);
      hero.addEventListener('focusout', start);
      document.addEventListener('visibilitychange', function () {
        if (document.hidden) stop(); else start();
      });
      // 触屏滑动
      var tx = 0;
      hero.addEventListener('touchstart', function (e) { tx = e.touches[0].clientX; stop(); }, { passive: true });
      hero.addEventListener('touchend', function (e) {
        var dx = e.changedTouches[0].clientX - tx;
        if (Math.abs(dx) > 42) go(cur + (dx < 0 ? 1 : -1), true);
        start();
      }, { passive: true });

      go(0);
      start();
    }

    /* ---------- 悬浮客服 ---------- */
    var widget = $('#floatConsult');
    var tab = $('#floatTab');
    var closeBtn = $('#floatClose');
    if (widget && tab) {
      function setOpen(open) {
        widget.classList.toggle('open', open);
        tab.setAttribute('aria-expanded', open ? 'true' : 'false');
      }
      tab.addEventListener('click', function (e) {
        e.stopPropagation();
        setOpen(!widget.classList.contains('open'));
      });
      if (closeBtn) closeBtn.addEventListener('click', function () { setOpen(false); });
      document.addEventListener('click', function (e) {
        if (widget.classList.contains('open') && !widget.contains(e.target)) setOpen(false);
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') setOpen(false);
      });
      // 桌面端 hover 也可展开
      if (window.matchMedia && window.matchMedia('(hover:hover) and (min-width: 681px)').matches) {
        widget.addEventListener('mouseenter', function () { setOpen(true); });
        widget.addEventListener('mouseleave', function () { setOpen(false); });
      }
    }
    var topBtn = $('#floatTop');
    if (topBtn) topBtn.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });

    /* ---------- 文章分类筛选 ---------- */
    var filterBtns = $$('.filter-btn');
    if (filterBtns.length) {
      filterBtns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          var cat = btn.getAttribute('data-filter');
          filterBtns.forEach(function (b) { b.classList.toggle('active', b === btn); });
          var cards = $$('.blog-card[data-cat]');
          var shown = 0;
          cards.forEach(function (c) {
            var ok = (cat === 'all') || (c.getAttribute('data-cat') === cat);
            c.style.display = ok ? '' : 'none';
            if (ok) shown++;
          });
          var empty = $('#blogEmpty');
          if (empty) empty.style.display = shown ? 'none' : 'block';
        });
      });
    }

    /* ---------- 选型计算器 ---------- */
    var calc = $('#maoCalc');
    if (calc) {
      var areaEl = $('#calcArea'), jEl = $('#calcJ'), vEl = $('#calcV');
      var outI = $('#calcCurrent'), outP = $('#calcPower'), outRec = $('#calcRecPower'), outModel = $('#calcModel'), outHint = $('#calcHint');
      var T = EN ? {
        badModel: 'Please enter a valid area, current density and voltage',
        badHint: 'Example: total workpiece area 1.5 dm² (about 0.015 m²), current density 12 A/dm², voltage 600 V.',
        models: ['NHWYDM750-20 (20 kW)', 'NHWYDM750-30 (30 kW)', 'NHWYDM750-50 (50 kW)', 'NHWYDM750-100 (100 kW)', 'High-power production / turnkey (120–300 kW custom)', 'Multi-unit parallel / custom turnkey system'],
        hints: [
          'For labs and pilot lines; single-rack area about 1–2.5 dm² (at 12 A/dm²).',
          'For R&D centres and small-batch, multi-variety production; keep 20%–30% power margin.',
          'Mainstream choice for standard production lines; one or two racks; watch tank temperature rise and cooling.',
          'For large parts or high-volume lines; air + water cooling and tank temperature interlock recommended.',
          'Beyond the four standard models: share part drawings and takt time to evaluate bipolar output, multi-stage recipes and cooling.',
          'Required power exceeds 300 kW: consider parallel units or a custom turnkey design based on takt time, racking and tank layout.'
        ]
      } : {
        badModel: '请填写有效的面积、电流密度与电压',
        badHint: '示例：工件总表面积 1.5 dm²（约 0.015 m²），电流密度 12 A/dm²，电压 600 V。',
        models: ['NHWYDM750-20（20kW）', 'NHWYDM750-30（30kW）', 'NHWYDM750-50（50kW）', 'NHWYDM750-100（100kW）', '大功率产线型 / 成套方案（120–300kW 定制）', '多机并联 / 非标成套方案'],
        hints: [
          '适合实验室、中试线；单挂面积约 1–2.5 dm²（按 12 A/dm² 估算）。',
          '适合研发中心与小批量多品种生产；建议预留 20%–30% 功率余量。',
          '标准生产线主力功率段；可带单挂或双挂工件，注意槽体温升与冷却。',
          '适合大件或批量产线；建议采用风冷+水冷并配置槽液温控联锁。',
          '超出标准四款机型范围，建议提供工件图纸与节拍，评估双极性、多段工艺与冷却方案。',
          '所需功率超过 300kW，建议按产线节拍、挂具与槽体方案做非标定制与并联设计。'
        ]
      };
      function fmt(n, d) { return Number(n).toLocaleString(EN ? 'en-US' : 'zh-CN', { maximumFractionDigits: d === undefined ? 1 : d }); }
      function update() {
        var area = parseFloat(areaEl.value), j = parseFloat(jEl.value), v = parseFloat(vEl.value);
        if (!(area > 0) || !(j > 0) || !(v > 0)) {
          outI.textContent = '—'; outP.textContent = '—'; outRec.textContent = '—';
          outModel.textContent = T.badModel;
          outHint.textContent = T.badHint;
          return;
        }
        var I = area * j;                   // A
        var P = I * v / 1000;               // kW
        var rec = P * 1.25;                 // 预留 25% 余量
        var k;
        if (rec <= 20) k = 0;
        else if (rec <= 30) k = 1;
        else if (rec <= 50) k = 2;
        else if (rec <= 100) k = 3;
        else if (rec <= 300) k = 4;
        else k = 5;
        outI.textContent = fmt(I, 1) + ' A';
        outP.textContent = fmt(P, 1) + ' kW';
        outRec.textContent = fmt(rec, 1) + ' kW';
        outModel.textContent = T.models[k];
        outHint.textContent = T.hints[k];
      }
      [areaEl, jEl, vEl].forEach(function (el) { if (el) el.addEventListener('input', update); });
      update();
    }

    /* ---------- 在线询价表单（静态站：调用本地邮件客户端） ---------- */
    var form = $('#inquiryForm');
    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var msg = $('#formMessage');
        var name = (form.elements['name'] || {}).value || '';
        var phone = (form.elements['phone'] || {}).value || '';
        var consent = form.elements['consent'];
        if (!name.trim() || !phone.trim()) {
          showMsg(EN ? 'Please fill in your name and phone number.' : '请填写您的称呼与联系电话。', 'error'); return;
        }
        if (consent && !consent.checked) {
          showMsg(EN ? 'Please tick the privacy consent first. We use your information only to respond to this inquiry.' : '请先勾选同意隐私政策，我们承诺仅将信息用于本次询价沟通。', 'error'); return;
        }
        function showMsg(text, type) {
          if (!msg) return;
          msg.textContent = text;
          msg.className = 'form-message show ' + type;
        }
        function val(n) { return (form.elements[n] || {}).value || ''; }
        var subject = EN
          ? '[Website Inquiry] ' + (val('product') || 'MAO power supply') + ' - ' + name
          : '【官网询价】' + (val('product') || '微弧氧化电源') + ' - ' + name;
        var body = (EN ? [
          'Name: ' + name,
          'Company / Institution: ' + val('company'),
          'Phone: ' + phone,
          'Email: ' + val('email'),
          'WeChat / WhatsApp: ' + val('im'),
          'Product of interest: ' + val('product'),
          'Application / Material: ' + val('application'),
          'Part area / capacity: ' + val('capacity'),
          'Requirements: ' + val('message'),
          '',
          '(Sent from the website inquiry form)'
        ] : [
          '姓名：' + name,
          '公司/单位：' + val('company'),
          '联系电话：' + phone,
          '邮箱：' + val('email'),
          '微信/WhatsApp：' + val('im'),
          '感兴趣的产品：' + val('product'),
          '应用场景/材质：' + val('application'),
          '工件面积/产能：' + val('capacity'),
          '需求说明：' + val('message'),
          '',
          '（来自官网在线询价表单）'
        ]).join('\r\n');
        var mailto = 'mailto:18766446695@163.com?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
        showMsg(EN ? 'Opening your email client to send the inquiry… If nothing happens, please call or WhatsApp +86 187 6644 6695.' : '正在打开您的邮件客户端发送询价信息… 若未自动弹出，请直接致电 187 6644 6695 或添加微信。', 'ok');
        setTimeout(function () {
          window.location.href = mailto;
          var thanks = form.getAttribute('data-thanks');
          if (thanks) setTimeout(function () { window.location.href = thanks; }, 1400);
        }, 450);
      });
    }
  });
})();