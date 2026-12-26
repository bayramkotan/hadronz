/* hadronz web edition — a browser front end on the same core as the npm package (js/hadronz.js). */
(function () {
  'use strict';
  const H = window.hadronz;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

  // ------------------------------------------------------------------ strings
  const S = {
    tr: {
      tag: 'parçacık fiziği · CERN · LHC', event: 'Olay görüntüsü', higgs: 'Higgs keşfi', chain: 'CERN zinciri',
      particles: 'Standart Model', process: 'Süreç', seed: 'Tohum', pileup: 'Pile-up', newev: 'Yeni olay',
      final: 'son durum parçacığı', charged: 'yüklü', mass: 'İstemli kütle', met: 'Kayıp enine enerji',
      channel: 'Kanal', lumi: 'Toplam ışınlık', sig: 'Yerel anlamlılık', comb: 'Birleşik (tüm kanallar)',
      events: 'olay', bg: 'arka plan', data: 'veri', discovery: 'KEŞİF', evidence: 'KANIT',
      stage: 'Aşama', ek: 'Kinetik enerji', speed: 'Hız (c)', gamma: 'γ', field: 'Dipol alanı', frev: 'Tur frekansı',
      behind: 'Işıktan geri', since: 'Çalışıyor', desktop: 'Masaüstü uygulaması: pip install hadronz',
      note: 'Basitleştirilmiş eğitim modelleri. Tam içerik (12 modül, ders adımları, sözlük, sınav) masaüstü uygulamasında.',
      clickp: 'Bir parçacığa tıklayın', pmass: 'Kütle', spin: 'Spin', charge: 'Yük', gen: 'Nesil', disc: 'Keşif',
      legend_e: 'elektron', legend_mu: 'müon', legend_g: 'foton', legend_h: 'hadron', legend_pu: 'pile-up',
      p_h_gg: 'H → γγ', p_h_4l: 'H → ZZ* → 4ℓ', p_z_mumu: 'Z → μμ', p_z_ee: 'Z → ee', p_w_munu: 'W → μν',
      p_w_enu: 'W → eν', p_ttbar: 't t̄', p_jpsi: 'J/ψ → μμ', p_dijet: 'QCD iki jet', p_minbias: 'Minimum bias',
      s_source: 'H⁻ kaynağı', s_linac4: 'Linac4', s_psb: 'PS Booster', s_ps: 'PS', s_sps: 'SPS', s_lhc: 'LHC',
    },
    en: {
      tag: 'particle physics · CERN · LHC', event: 'Event display', higgs: 'Higgs discovery', chain: 'CERN chain',
      particles: 'Standard Model', process: 'Process', seed: 'Seed', pileup: 'Pile-up', newev: 'New event',
      final: 'final-state particles', charged: 'charged', mass: 'Prompt mass', met: 'Missing transverse energy',
      channel: 'Channel', lumi: 'Integrated luminosity', sig: 'Local significance', comb: 'Combined (all channels)',
      events: 'events', bg: 'background', data: 'data', discovery: 'DISCOVERY', evidence: 'EVIDENCE',
      stage: 'Stage', ek: 'Kinetic energy', speed: 'Speed (c)', gamma: 'γ', field: 'Dipole field', frev: 'Revolution frequency',
      behind: 'Behind light', since: 'Running since', desktop: 'Desktop app: pip install hadronz',
      note: 'Simplified teaching models. The full content (12 modules, lesson steps, glossary, quiz) is in the desktop app.',
      clickp: 'Click a particle', pmass: 'Mass', spin: 'Spin', charge: 'Charge', gen: 'Generation', disc: 'Discovered',
      legend_e: 'electron', legend_mu: 'muon', legend_g: 'photon', legend_h: 'hadron', legend_pu: 'pile-up',
      p_h_gg: 'H → γγ', p_h_4l: 'H → ZZ* → 4ℓ', p_z_mumu: 'Z → μμ', p_z_ee: 'Z → ee', p_w_munu: 'W → μν',
      p_w_enu: 'W → eν', p_ttbar: 't t̄', p_jpsi: 'J/ψ → μμ', p_dijet: 'QCD dijet', p_minbias: 'Minimum bias',
      s_source: 'H⁻ source', s_linac4: 'Linac4', s_psb: 'PS Booster', s_ps: 'PS', s_sps: 'SPS', s_lhc: 'LHC',
    },
  };
  const CH_NAME = { gg: 'H → γγ', '4l': 'H → ZZ* → 4ℓ', ww: 'H → WW* → ℓνℓν', tautau: 'H → ττ', bb: 'VH, H → bb̄' };
  let lang = (navigator.language || 'en').toLowerCase().startsWith('tr') ? 'tr' : 'en';
  try { lang = localStorage.getItem('hadronz.lang') || lang; } catch (e) { /* storage may be blocked */ }
  const T = (k) => (S[lang] && S[lang][k]) || S.en[k] || k;

  const COL = {
    bg: '#0b0f17', panel: '#111826', line: '#1e2a3d', text: '#e7ecf5', muted: '#8a96ad', accent: '#f5a524',
    cyan: '#3fc1e6', pink: '#ff5c8a', green: '#3ddc97', violet: '#a78bfa', ecal: '#3fc1e6', hcal: '#f5a524',
    mu: '#ff5c8a', e: '#3ddc97', g: '#ffd75e', h: '#9fb4d6', pu: '#4a5670',
  };

  // ------------------------------------------------------------------ canvas helpers
  function setup(canvas) {
    const dpr = window.devicePixelRatio || 1;
    const r = canvas.getBoundingClientRect();
    canvas.width = Math.max(10, Math.round(r.width * dpr));
    canvas.height = Math.max(10, Math.round(r.height * dpr));
    const g = canvas.getContext('2d');
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { g, w: r.width, h: r.height };
  }
  function txt(g, s, x, y, o = {}) {
    g.font = `${o.weight || 500} ${o.size || 12}px ${o.font || 'Inter, system-ui, sans-serif'}`;
    g.fillStyle = o.color || COL.text;
    g.textAlign = o.align || 'left';
    g.textBaseline = o.base || 'alphabetic';
    g.fillText(s, x, y);
  }

  // ------------------------------------------------------------------ event display
  const LAYERS = [
    { r: 0.03, name: 'beampipe', col: '#3a4660' }, { r: 0.04, r1: 0.16, name: 'pixel', col: '#24344f' },
    { r: 0.2, r1: 1.1, name: 'strip', col: '#1b2840' }, { r: 1.29, r1: 1.77, name: 'ecal', col: '#123a4a' },
    { r: 1.8, r1: 2.95, name: 'hcal', col: '#3d2e12' }, { r: 2.95, r1: 3.8, name: 'solenoid', col: '#2b2f3a' },
    { r: 4.0, r1: 7.4, name: 'muon', col: '#3a1726' },
  ];
  const B = 3.8;
  const ev = { proc: 'h_gg', seed: 1, pu: 10, data: null, t: 0 };

  function kindOf(p) {
    const k = p.key;
    if (p.tag === 'pu') return 'pu';
    if (k === 'e-' || k === 'e+') return 'e';
    if (k === 'mu-' || k === 'mu+') return 'mu';
    if (k === 'gamma') return 'g';
    if (k.startsWith('nu') || k.startsWith('anti_nu')) return 'nu';
    return 'h';
  }

  function newEvent(seed) {
    ev.seed = seed === undefined ? ev.seed + 1 : seed;
    ev.data = H.generate(ev.proc, ev.seed, ev.pu);
    ev.t = 0;
    $('#ev-seed').value = ev.seed;
    eventInfo();
  }

  function eventInfo() {
    const s = H.summary(ev.data);
    let mx = 0, my = 0;
    for (const p of ev.data.particles) {
      if (p.final && kindOf(p) === 'nu') { mx += p.p4[1]; my += p.p4[2]; }
    }
    const met = Math.hypot(mx, my);
    $('#ev-info').innerHTML =
      `<div class="kv"><span>${T('final')}</span><b>${s.n_final}</b></div>` +
      `<div class="kv"><span>${T('charged')}</span><b>${s.n_charged}</b></div>` +
      `<div class="kv"><span>${T('mass')}</span><b class="acc">${s.prompt_mass > 0 ? s.prompt_mass.toFixed(1) + ' GeV' : '—'}</b></div>` +
      `<div class="kv"><span>${T('met')}</span><b>${met.toFixed(1)} GeV</b></div>`;
  }

  function drawEvent() {
    const c = $('#ev-canvas');
    const { g, w, h } = setup(c);
    g.fillStyle = COL.bg;
    g.fillRect(0, 0, w, h);
    const cx = w / 2, cy = h / 2;
    const R = Math.min(w, h) * 0.47;
    // fisheye-ish radial scale so the tracker gets room: r_screen = R * f(r)
    const f = (r) => R * Math.log1p(r * 2.2) / Math.log1p(7.4 * 2.2);
    for (const L of LAYERS.slice().reverse()) {
      if (L.r1) {
        g.beginPath();
        g.arc(cx, cy, f(L.r1), 0, 2 * Math.PI);
        g.arc(cx, cy, f(L.r), 0, 2 * Math.PI, true);
        g.fillStyle = L.col;
        g.fill('evenodd');
      } else {
        g.beginPath(); g.arc(cx, cy, f(L.r), 0, 2 * Math.PI);
        g.strokeStyle = L.col; g.lineWidth = 1.5; g.stroke();
      }
    }
    // muon chamber segments
    g.strokeStyle = '#5a2238'; g.lineWidth = 2;
    for (const rr of [4.4, 5.4, 6.4, 7.2]) {
      for (let k = 0; k < 12; k++) {
        const a0 = k * Math.PI / 6 + 0.04, a1 = (k + 1) * Math.PI / 6 - 0.04;
        g.beginPath(); g.arc(cx, cy, f(rr), a0, a1); g.stroke();
      }
    }
    if (!ev.data) return;
    const prog = Math.min(1, ev.t / 1.6);
    const parts = ev.data.particles.filter((p) => p.final);
    const order = ['pu', 'h', 'g', 'e', 'mu', 'nu'];
    parts.sort((a, b) => order.indexOf(kindOf(a)) - order.indexOf(kindOf(b)));
    let mx = 0, my = 0;
    for (const p of parts) {
      const k = kindOf(p);
      const [E, px, py, pz] = p.p4;
      const pt = Math.hypot(px, py);
      const eta = H.kin.eta(p.p4);
      if (k === 'nu') { mx += px; my += py; continue; }
      if (pt < 0.4 || Math.abs(eta) > 2.6) continue;
      const phi = Math.atan2(py, px);
      const col = COL[k];
      if (p.q === 0) {
        // neutral: straight dashed line to the calorimeter
        const rend = (k === 'g' ? 1.29 : 1.8) * prog;
        g.setLineDash([5, 4]);
        g.strokeStyle = col; g.globalAlpha = k === 'pu' ? 0.35 : 0.9; g.lineWidth = k === 'g' ? 2 : 1;
        g.beginPath(); g.moveTo(cx, cy);
        g.lineTo(cx + f(rend) * Math.cos(phi), cy - f(rend) * Math.sin(phi));
        g.stroke(); g.setLineDash([]); g.globalAlpha = 1;
      } else {
        // helix in the transverse plane: radius pt / (0.3 B) metres
        const rho = pt / (0.299792458 * B);
        const s = -Math.sign(p.q);
        const rmax = (k === 'mu' ? 7.4 : (k === 'e' ? 1.29 : 1.8)) * prog;
        g.strokeStyle = col; g.globalAlpha = k === 'pu' ? 0.35 : 0.95;
        g.lineWidth = k === 'pu' ? 0.8 : (pt > 10 ? 2.2 : 1.3);
        g.beginPath(); g.moveTo(cx, cy);
        let last = null;
        for (let i = 1; i <= 260; i++) {
          const a = i / 260 * Math.PI;           // turning angle
          const r = 2 * rho * Math.sin(a / 2);    // chord length = radius from origin
          if (r > rmax || a > Math.PI * 0.98) break;
          // outside the solenoid the field reverses (return yoke): approximate muons as straight
          const ang = phi + s * a / 2;
          last = [cx + f(r) * Math.cos(ang), cy - f(r) * Math.sin(ang)];
          g.lineTo(last[0], last[1]);
          if (k === 'mu' && r > 2.95) break;
        }
        if (k === 'mu' && last && prog > 0.5) {
          const a = Math.atan2(cy - last[1], last[0] - cx);
          g.lineTo(cx + f(7.4 * prog) * Math.cos(a), cy - f(7.4 * prog) * Math.sin(a));
        }
        g.stroke(); g.globalAlpha = 1;
      }
      // calorimeter deposit
      if (prog > 0.7 && k !== 'mu') {
        const inE = k === 'g' || k === 'e';
        const r0 = f(inE ? 1.29 : 1.8);
        const len = Math.min(f(inE ? 1.77 : 2.95) - r0, 6 + 9 * Math.log1p(E));
        g.strokeStyle = inE ? COL.ecal : COL.hcal;
        g.globalAlpha = k === 'pu' ? 0.3 : 0.95;
        g.lineWidth = E > 20 ? 5 : 3;
        g.beginPath();
        g.moveTo(cx + r0 * Math.cos(phi), cy - r0 * Math.sin(phi));
        g.lineTo(cx + (r0 + len) * Math.cos(phi), cy - (r0 + len) * Math.sin(phi));
        g.stroke(); g.globalAlpha = 1;
      }
    }
    const met = Math.hypot(mx, my);
    if (met > 15 && prog > 0.9) {
      const a = Math.atan2(my, mx);
      const len = Math.min(R * 0.95, f(1.8) + met * 1.2);
      g.strokeStyle = COL.violet; g.lineWidth = 3; g.setLineDash([10, 6]);
      g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + len * Math.cos(a), cy - len * Math.sin(a)); g.stroke();
      g.setLineDash([]);
      txt(g, `MET ${met.toFixed(0)} GeV`, cx + len * Math.cos(a), cy - len * Math.sin(a) - 8,
        { color: COL.violet, size: 12, weight: 700, font: 'JetBrains Mono, monospace', align: 'center' });
    }
    // legend
    const items = [['e', 'legend_e'], ['mu', 'legend_mu'], ['g', 'legend_g'], ['h', 'legend_h'], ['pu', 'legend_pu']];
    items.forEach(([k, key], i) => {
      g.fillStyle = COL[k]; g.fillRect(16, h - 18 - (items.length - i) * 18, 14, 3);
      txt(g, T(key), 36, h - 14 - (items.length - i) * 18, { color: COL.muted, size: 11 });
    });
    txt(g, `B = ${B} T · ${T('p_' + ev.proc)} · seed ${ev.seed}`, 16, 24,
      { color: COL.muted, size: 11, font: 'JetBrains Mono, monospace' });
  }

  // ------------------------------------------------------------------ Higgs
  const hg = { ch: 'gg', lumi: 10.1, hist: {} };
  function hist(ch) { if (!hg.hist[ch]) hg.hist[ch] = H.higgs.history(ch); return hg.hist[ch]; }

  function drawHiggs() {
    const c = $('#hg-canvas');
    const { g, w, h } = setup(c);
    g.fillStyle = COL.bg; g.fillRect(0, 0, w, h);
    const ch = hg.ch;
    const spec = H.HIGGS.CH[ch];
    const xs = H.higgs.centers(ch);
    const counts = H.higgs.countsAt(hist(ch), ch, hg.lumi);
    const bg = H.higgs.backgroundCurve(ch, counts, hg.lumi);
    const sig = xs.map((m) => H.higgs.expectedSig(ch, m) * hg.lumi);
    const L = 64, Rr = w - 24, Tp = 30, Bt = h - 48;
    let ymax = 1;
    xs.forEach((m, i) => { ymax = Math.max(ymax, counts[i] + Math.sqrt(counts[i]) + 1, bg[i] + sig[i]); });
    ymax *= 1.12;
    const X = (m) => L + (m - spec.lo) / (spec.hi - spec.lo) * (Rr - L);
    const Y = (v) => Bt - v / ymax * (Bt - Tp);
    g.strokeStyle = COL.line; g.lineWidth = 1;
    for (let k = 0; k <= 4; k++) {
      const v = ymax * k / 4;
      g.beginPath(); g.moveTo(L, Y(v)); g.lineTo(Rr, Y(v)); g.stroke();
      txt(g, v.toFixed(0), L - 8, Y(v) + 4, { align: 'right', color: COL.muted, size: 10, font: 'JetBrains Mono, monospace' });
    }
    const step = spec.hi - spec.lo > 100 ? 25 : 10;
    for (let m = Math.ceil(spec.lo / step) * step; m <= spec.hi; m += step) {
      txt(g, String(m), X(m), Bt + 18, { align: 'center', color: COL.muted, size: 10, font: 'JetBrains Mono, monospace' });
    }
    txt(g, `m (GeV)`, Rr, Bt + 36, { align: 'right', color: COL.muted, size: 11 });
    txt(g, `${T('events')} / ${spec.width} GeV`, L, Tp - 12, { color: COL.muted, size: 11 });
    // background and signal+background curves
    const curve = (vals, col, width, dash) => {
      g.strokeStyle = col; g.lineWidth = width; g.setLineDash(dash || []);
      g.beginPath();
      xs.forEach((m, i) => { const x = X(m), y = Y(vals[i]); i ? g.lineTo(x, y) : g.moveTo(x, y); });
      g.stroke(); g.setLineDash([]);
    };
    curve(bg, COL.cyan, 2, [6, 4]);
    curve(bg.map((b, i) => b + sig[i]), COL.pink, 2);
    // data points
    xs.forEach((m, i) => {
      const n = counts[i];
      if (n <= 0) return;
      const x = X(m), y = Y(n), e = Math.sqrt(n);
      g.strokeStyle = COL.text; g.lineWidth = 1;
      g.beginPath(); g.moveTo(x, Y(n + e)); g.lineTo(x, Y(Math.max(0, n - e))); g.stroke();
      g.fillStyle = COL.text; g.beginPath(); g.arc(x, y, 2.6, 0, 2 * Math.PI); g.fill();
    });
    const mh = H.higgs.peak(ch);
    g.strokeStyle = 'rgba(245,165,36,.5)'; g.setLineDash([3, 4]);
    g.beginPath(); g.moveTo(X(mh), Tp); g.lineTo(X(mh), Bt); g.stroke(); g.setLineDash([]);
    txt(g, `∫L dt = ${hg.lumi.toFixed(1)} fb⁻¹`, L + 12, Tp + 18, { color: COL.accent, size: 14, weight: 700, font: 'JetBrains Mono, monospace' });
    txt(g, CH_NAME[ch], L + 12, Tp + 38, { color: COL.text, size: 13, weight: 600 });
    // legend
    const lx = Rr - 150;
    [[COL.text, T('data')], [COL.cyan, T('bg')], [COL.pink, 'S + B']].forEach(([cc, s], i) => {
      g.fillStyle = cc; g.fillRect(lx, Tp + 10 + i * 18, 16, 3);
      txt(g, s, lx + 24, Tp + 15 + i * 18, { color: COL.muted, size: 11 });
    });
    // significances
    const zs = H.HIGGS.ORDER.map((k) => H.higgs.significance(k, H.higgs.countsAt(hist(k), k, hg.lumi), hg.lumi));
    const zc = H.higgs.combined(...zs);
    const z = zs[H.HIGGS.ORDER.indexOf(ch)];
    $('#hg-info').innerHTML =
      `<div class="kv"><span>${T('sig')}</span><b>${z.toFixed(1)} σ</b></div>` +
      H.HIGGS.ORDER.map((k, i) => `<div class="kv sm"><span>${CH_NAME[k]}</span><b>${zs[i].toFixed(1)} σ</b></div>`).join('') +
      `<div class="kv"><span>${T('comb')}</span><b class="acc">${zc.toFixed(1)} σ</b></div>` +
      (zc >= 5 ? `<div class="badge ok">${T('discovery')}</div>` : (zc >= 3 ? `<div class="badge">${T('evidence')}</div>` : ''));
  }

  // ------------------------------------------------------------------ CERN chain
  function fmtE(gev) {
    if (gev >= 1000) return (gev / 1000).toFixed(2) + ' TeV';
    if (gev >= 1) return gev.toFixed(1) + ' GeV';
    if (gev >= 1e-3) return (gev * 1000).toFixed(0) + ' MeV';
    return (gev * 1e6).toFixed(0) + ' keV';
  }
  function buildChain() {
    const rows = H.accel.chainTable();
    const years = { source: 2020, linac4: 2020, psb: 1972, ps: 1959, sps: 1976, lhc: 2008 };
    $('#chain').innerHTML = rows.map((r, i) => {
      const b = r.beta * 100;
      const speed = b > 99.9 ? b.toFixed(7) : b.toFixed(2);
      return `<div class="stage" style="--i:${i}">
        <div class="num">${String(i + 1).padStart(2, '0')}</div>
        <h3>${T('s_' + r.key)}</h3>
        <div class="kv"><span>${T('ek')}</span><b class="acc">${fmtE(r.ek)}</b></div>
        <div class="kv"><span>${T('speed')}</span><b>${speed} %</b></div>
        <div class="kv"><span>${T('gamma')}</span><b>${r.gamma < 100 ? r.gamma.toFixed(3) : r.gamma.toFixed(0)}</b></div>
        <div class="kv"><span>${T('behind')}</span><b>${r.deficit >= 1e4 ? (r.deficit / 1000).toFixed(0) + ' km/s' : r.deficit.toFixed(1) + ' m/s'}</b></div>
        <div class="kv"><span>${T('frev')}</span><b>${r.frev ? Math.round(r.frev).toLocaleString() + ' Hz' : '—'}</b></div>
        <div class="kv"><span>${T('field')}</span><b>${r.field ? r.field.toFixed(3) + ' T' : '—'}</b></div>
        <div class="kv sm"><span>${T('since')}</span><b>${years[r.key]}</b></div>
      </div>`;
    }).join('');
  }

  // ------------------------------------------------------------------ Standard Model
  const SM = ['u', 'c', 't', 'g', 'H', 'd', 's', 'b', 'gamma', '', 'e-', 'mu-', 'tau-', 'Z', '', 'nu_e', 'nu_mu', 'nu_tau', 'W+', ''];
  function massText(m) {
    if (m === 0) return '0';
    if (m >= 1) return m.toFixed(m >= 100 ? 1 : 2) + ' GeV';
    if (m >= 1e-3) return (m * 1000).toFixed(1) + ' MeV';
    if (m >= 1e-6) return (m * 1e6).toFixed(2) + ' keV';
    return '< 0.8 eV';
  }
  function symHtml(s) { const i = s.indexOf('_'); return i < 0 ? s : s.slice(0, i) + '<sub>' + s.slice(i + 1) + '</sub>'; }
  function q3(q) { return q === 0 ? '0' : (q % 3 === 0 ? (q > 0 ? '+' : '−') + Math.abs(q / 3) : (q > 0 ? '+' : '−') + Math.abs(q) + '/3'); }
  function buildSM() {
    $('#sm').innerHTML = SM.map((k) => {
      if (!k) return '<div class="cell empty"></div>';
      const p = H.particle(k);
      return `<button class="cell k-${p.kind}" data-k="${k}"><span class="m">${massText(p.mass)}</span>
        <span class="sym">${symHtml(p.sym)}</span><span class="nm">${p.name[lang] || p.name.en}</span></button>`;
    }).join('');
    $$('#sm .cell[data-k]').forEach((b) => b.addEventListener('click', () => showParticle(b.dataset.k)));
  }
  function showParticle(k) {
    const p = H.particle(k);
    const d = p.disc ? `${p.disc.year} · ${p.disc.where}` : '—';
    $('#sm-info').innerHTML = `<div class="big">${symHtml(p.sym)}</div><h3>${p.name[lang] || p.name.en}</h3>
      <div class="kv"><span>${T('pmass')}</span><b>${massText(p.mass)}</b></div>
      <div class="kv"><span>${T('charge')}</span><b>${q3(p.q3)}</b></div>
      <div class="kv"><span>${T('spin')}</span><b>${p.spin}</b></div>
      ${p.gen ? `<div class="kv"><span>${T('gen')}</span><b>${p.gen}</b></div>` : ''}
      <div class="kv"><span>${T('disc')}</span><b>${d}</b></div>`;
  }

  // ------------------------------------------------------------------ shell
  function translate() {
    document.documentElement.lang = lang;
    $$('[data-t]').forEach((el) => { el.textContent = T(el.dataset.t); });
    const sel = $('#ev-proc');
    sel.innerHTML = H.PROCESSES.map((k) => `<option value="${k}">${T('p_' + k)}</option>`).join('');
    sel.value = ev.proc;
    const ch = $('#hg-ch');
    ch.innerHTML = H.HIGGS.ORDER.map((k) => `<option value="${k}">${CH_NAME[k]}</option>`).join('');
    ch.value = hg.ch;
    $('#lang').textContent = lang === 'tr' ? 'EN' : 'TR';
    buildChain(); buildSM(); eventInfo();
    $('#sm-info').innerHTML = `<p class="muted">${T('clickp')}</p>`;
    drawAll();
  }
  let view = 'event';
  function show(v) {
    view = v;
    $$('.tab').forEach((b) => b.classList.toggle('on', b.dataset.v === v));
    $$('.view').forEach((s) => s.classList.toggle('on', s.id === 'v-' + v));
    drawAll();
  }
  function drawAll() { if (view === 'event') drawEvent(); if (view === 'higgs') drawHiggs(); }

  function init() {
    $('#ver').textContent = 'v' + H.VERSION;
    $$('.tab').forEach((b) => b.addEventListener('click', () => show(b.dataset.v)));
    $('#lang').addEventListener('click', () => {
      lang = lang === 'tr' ? 'en' : 'tr';
      try { localStorage.setItem('hadronz.lang', lang); } catch (e) { /* ignore */ }
      translate();
    });
    $('#ev-proc').addEventListener('change', (e) => { ev.proc = e.target.value; newEvent(ev.seed); });
    $('#ev-seed').addEventListener('change', (e) => newEvent(parseInt(e.target.value, 10) || 1));
    $('#ev-pu').addEventListener('input', (e) => { ev.pu = parseInt(e.target.value, 10); $('#ev-pu-v').textContent = ev.pu; newEvent(ev.seed); });
    $('#ev-new').addEventListener('click', () => newEvent());
    $('#hg-ch').addEventListener('change', (e) => { hg.ch = e.target.value; drawHiggs(); });
    $('#hg-lumi').addEventListener('input', (e) => { hg.lumi = parseFloat(e.target.value); $('#hg-lumi-v').textContent = hg.lumi.toFixed(1) + ' fb⁻¹'; drawHiggs(); });
    window.addEventListener('resize', drawAll);
    document.addEventListener('keydown', (e) => { if (e.key === 'n' && view === 'event') newEvent(); });
    newEvent(1);
    translate();
    let last = performance.now();
    const loop = (now) => {
      const dt = (now - last) / 1000; last = now;
      if (view === 'event' && ev.t < 1.7) { ev.t += dt; drawEvent(); }
      requestAnimationFrame(loop);
    };
    requestAnimationFrame(loop);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
}());
