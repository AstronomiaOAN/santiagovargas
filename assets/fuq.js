/* Observatorio Geomagnético de Fúquene (FUQ): magnetograma e índices de actividad.
   Los datos vienen de la API pública del IGAC (monitor-fuq.igac.gov.co), copiados cada 15 min
   a la rama datos-fuq por .github/workflows/datos-fuq.yml. Todas las horas se muestran en hora de Colombia. */
(function () {
  const root = document.getElementById('fuq');
  if (!root) return;
  const NS = 'http://www.w3.org/2000/svg';
  const COT = -5 * 3600;
  const DIAS = ['dom', 'lun', 'mar', 'mié', 'jue', 'vie', 'sáb'];
  const MESES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'];
  const C = { H: '#a8441c', E: '#2f7d6d', Z: '#4f64a8', F: '#14202c', ink: '#14202c', muted: '#536271', grid: '#e4e9ec' };
  const nf = (v, d = 1) => v == null ? '—' : v.toLocaleString('es-CO', { minimumFractionDigits: d, maximumFractionDigits: d });
  const local = t => new Date((t + COT) * 1000);
  const hora = t => local(t).toISOString().slice(11, 16);
  const dia = t => { const d = local(t); return `${DIAS[d.getUTCDay()]} ${d.getUTCDate()}`; };
  const fecha = t => { const d = local(t); return `${d.getUTCDate()} ${MESES[d.getUTCMonth()]}`; };
  const kNivel = k => k >= 5 ? ['Tormenta geomagnética', '#b3261e'] : k === 4 ? ['Activo', '#c08a14'] : k >= 2 ? ['Tranquilo', '#2f7d6d'] : ['Muy tranquilo', '#2f7d6d'];
  let D = null;

  function el(tag, attrs, parent) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function svgFor(box, h) {
    box.querySelector('svg')?.remove();
    const w = Math.max(280, box.clientWidth);
    const svg = el('svg', { width: w, height: h, viewBox: `0 0 ${w} ${h}`, class: 'fuq-svg' });
    box.prepend(svg);
    return [svg, w];
  }
  function niceTicks(min, max, n) {
    const span = max - min || 1, step0 = span / n, p = Math.pow(10, Math.floor(Math.log10(step0)));
    const step = [1, 2, 2.5, 5, 10].map(m => m * p).find(s => s >= step0);
    const out = []; for (let v = Math.ceil(min / step) * step; v <= max + 1e-9; v += step) out.push(+v.toFixed(6));
    return out;
  }
  function hover(box, svg, left, right, top, bottom, xs, sx, label) {
    const tip = box.querySelector('.fuq-tip');
    const line = el('line', { y1: top, y2: bottom, class: 'fuq-cross' }, svg); line.style.display = 'none';
    const area = el('rect', { x: left, y: top, width: right - left, height: bottom - top, fill: 'transparent' }, svg);
    const move = e => {
      const r = svg.getBoundingClientRect(), x = e.clientX - r.left;
      let lo = 0, hi = xs.length - 1, t = sx.inv(x);
      while (hi - lo > 1) { const m = (lo + hi) >> 1; (xs[m] < t ? lo = m : hi = m); }
      const i = Math.abs(xs[lo] - t) < Math.abs(xs[hi] - t) ? lo : hi, px = sx(xs[i]);
      line.setAttribute('x1', px); line.setAttribute('x2', px); line.style.display = '';
      tip.innerHTML = label(i); tip.hidden = false;
      const bw = box.clientWidth, tw = tip.offsetWidth;
      tip.style.left = Math.max(0, Math.min(bw - tw, px - tw / 2)) + 'px';
    };
    area.addEventListener('pointermove', move);
    area.addEventListener('pointerdown', move);
    area.addEventListener('pointerleave', () => { line.style.display = 'none'; tip.hidden = true; });
  }
  function scale(d0, d1, r0, r1) {
    const f = v => r0 + (v - d0) / (d1 - d0 || 1) * (r1 - r0);
    f.inv = p => d0 + (p - r0) / (r1 - r0) * (d1 - d0);
    return f;
  }
  function timeAxis(svg, sx, t0, t1, y, mode) {
    const ticks = [];
    const narrow = sx(t1) - sx(t0) < 500;
    if (mode === 'h') { const step = (narrow ? 6 : 3) * 3600; for (let t = Math.ceil((t0 + COT) / step) * step - COT; t <= t1; t += step) ticks.push([t, hora(t)]); }
    else if (mode === 'd') { for (let t = Math.ceil((t0 + COT) / 86400) * 86400 - COT, i = 0; t <= t1; t += 86400, i++) if (!narrow || i % 2 === 0) ticks.push([t, dia(t)]); }
    else { for (let t = Math.ceil((t0 + COT) / 86400) * 86400 - COT, i = 0; t <= t1; t += 86400, i++) if (i % (narrow ? 7 : 5) === 0) ticks.push([t, fecha(t)]); }
    ticks.forEach(([t, s]) => {
      el('line', { x1: sx(t), x2: sx(t), y1: 0, y2: y, class: 'fuq-grid' }, svg);
      const tx = el('text', { x: sx(t), y: y + 15, 'text-anchor': 'middle', class: 'fuq-axis' }, svg); tx.textContent = s;
    });
  }

  // ---- Magnetograma de 24 h ----
  function drawMag() {
    const box = root.querySelector('[data-chart="mag"]');
    const m = D.mag, t0 = m.t0, rows = m.hez, f = m.f;
    const comps = [
      ['H', 'Norte magnético', rows.map(r => [t0 + r[0] * 60, r[1]])],
      ['E', 'Este magnético', rows.map(r => [t0 + r[0] * 60, r[2]])],
      ['Z', 'Vertical', rows.map(r => [t0 + r[0] * 60, r[3]])],
      ['F', 'Campo total', f.map(r => [t0 + r[0] * 60, r[1]])],
    ];
    const narrow = box.clientWidth < 560, ph = narrow ? 72 : 92, gap = 10, L = narrow ? 52 : 66, R = 10;
    const H = comps.length * (ph + gap) + 22;
    const [svg, w] = svgFor(box, H);
    const ta = Math.min(...comps.map(c => c[2][0]?.[0] ?? Infinity)), tb = Math.max(...comps.map(c => c[2].at(-1)?.[0] ?? 0));
    const sx = scale(ta, tb, L, w - R);
    timeAxis(svg, sx, ta, tb, comps.length * (ph + gap) - gap, 'h');
    comps.forEach(([k, name, pts], i) => {
      const y0 = i * (ph + gap), vals = pts.map(p => p[1]);
      let lo = Math.min(...vals), hi = Math.max(...vals); const pad = Math.max(1, (hi - lo) * .12); lo -= pad; hi += pad;
      const sy = scale(lo, hi, y0 + ph, y0);
      el('rect', { x: L, y: y0, width: w - L - R, height: ph, class: 'fuq-frame' }, svg);
      niceTicks(lo, hi, 2).forEach(v => {
        el('line', { x1: L, x2: w - R, y1: sy(v), y2: sy(v), class: 'fuq-grid' }, svg);
        const tx = el('text', { x: L - 6, y: sy(v) + 4, 'text-anchor': 'end', class: 'fuq-axis' }, svg);
        tx.textContent = Math.abs(hi - lo) > 2000 ? nf(v, 0) : nf(v, Math.abs(hi - lo) < 10 ? 1 : 0);
      });
      let d = '', prev = null;
      pts.forEach(([t, v]) => { d += (prev !== null && t - prev <= 300 ? 'L' : 'M') + sx(t).toFixed(1) + ' ' + sy(v).toFixed(1); prev = t; });
      el('path', { d, class: 'fuq-line', stroke: C[k] }, svg);
      const lab = el('text', { x: L + 8, y: y0 + 16, class: 'fuq-comp', fill: C[k] }, svg);
      lab.textContent = narrow ? k : `${k} · ${name}`;
    });
    const t = rows.map(r => t0 + r[0] * 60), fmap = new Map(f.map(r => [r[0], r[1]]));
    hover(box, svg, L, w - R, 0, comps.length * (ph + gap) - gap, t, sx, i => {
      const r = rows[i];
      return `<b>${hora(t[i])}</b> · ${fecha(t[i])}<br><span style="color:${C.H}">H ${nf(r[1], 2)}</span> · <span style="color:${C.E}">E ${nf(r[2], 2)}</span> · <span style="color:${C.Z}">Z ${nf(r[3], 2)}</span>` +
        (fmap.has(r[0]) ? `<br>F ${nf(fmap.get(r[0]), 2)} nT` : ' nT');
    });
  }

  // ---- Barras genéricas (K, Ak, dH/dt) ----
  function bars(name, data, opt) {
    const box = root.querySelector(`[data-chart="${name}"]`);
    const H = 190, L = 34, R = 8, T = 10, B = 24;
    const [svg, w] = svgFor(box, H);
    const t0 = data[0][0], t1 = data.at(-1)[0] + opt.width;
    const sx = scale(t0, t1, L, w - R), max = opt.max ?? Math.max(...data.map(d => d[1])) * 1.15;
    const sy = scale(0, max, H - B, T);
    niceTicks(0, max, 3).forEach(v => {
      el('line', { x1: L, x2: w - R, y1: sy(v), y2: sy(v), class: 'fuq-grid' }, svg);
      const tx = el('text', { x: L - 6, y: sy(v) + 4, 'text-anchor': 'end', class: 'fuq-axis' }, svg); tx.textContent = nf(v, v % 1 ? 1 : 0);
    });
    timeAxis(svg, sx, t0, t1, H - B, opt.axis);
    if (opt.ref) {
      el('line', { x1: L, x2: w - R, y1: sy(opt.ref[0]), y2: sy(opt.ref[0]), class: 'fuq-ref' }, svg);
      const tx = el('text', { x: w - R - 4, y: sy(opt.ref[0]) - 5, 'text-anchor': 'end', class: 'fuq-axis fuq-refl' }, svg); tx.textContent = opt.ref[1];
    }
    const bw = Math.max(1, sx(t0 + opt.width) - sx(t0) - (opt.width >= 86400 ? 3 : 1.2));
    data.forEach(d => el('rect', { x: sx(d[0]) + .6, y: sy(d[1]), width: bw, height: Math.max(0, sy(0) - sy(d[1])),
      fill: opt.color(d), 'fill-opacity': d[2] ? .55 : 1, class: 'fuq-bar' }, svg));
    hover(box, svg, L, w - R, T, H - B, data.map(d => d[0] + opt.width / 2), sx, i => opt.label(data[i]));
  }

  // ---- ΔH de tormenta (línea) ----
  function drawDH() {
    const box = root.querySelector('[data-chart="dh"]'), data = D.dh;
    const H = 190, L = 34, R = 8, T = 10, B = 24;
    const [svg, w] = svgFor(box, H);
    const t0 = data[0][0], t1 = data.at(-1)[0];
    let lo = Math.min(-20, ...data.map(d => d[2] ?? d[1])), hi = Math.max(20, ...data.map(d => d[1]));
    lo *= 1.1; hi *= 1.1;
    const sx = scale(t0, t1, L, w - R), sy = scale(lo, hi, H - B, T);
    niceTicks(lo, hi, 3).forEach(v => {
      el('line', { x1: L, x2: w - R, y1: sy(v), y2: sy(v), class: v === 0 ? 'fuq-zero' : 'fuq-grid' }, svg);
      const tx = el('text', { x: L - 6, y: sy(v) + 4, 'text-anchor': 'end', class: 'fuq-axis' }, svg); tx.textContent = nf(v, 0);
    });
    timeAxis(svg, sx, t0, t1, H - B, 'd');
    let d = '', prev = null;
    data.forEach(p => { d += (prev !== null && p[0] - prev <= 1800 ? 'L' : 'M') + sx(p[0]).toFixed(1) + ' ' + sy(p[1]).toFixed(1); prev = p[0]; });
    el('path', { d, class: 'fuq-line', stroke: C.Z }, svg);
    hover(box, svg, L, w - R, T, H - B, data.map(p => p[0]), sx, i => `<b>${dia(data[i][0])} ${hora(data[i][0])}</b><br>ΔH ${nf(data[i][1])} nT`);
  }

  function status() {
    const k = D.k.at(-1), r = D.mag.hez.at(-1), f = D.mag.f.at(-1), dh = D.dh.at(-1);
    const last = D.mag.t0 + r[0] * 60, [kl, kc] = kNivel(k[1]);
    const set = (s, v) => { const e = root.querySelector(`[data-v="${s}"]`); if (e) e.innerHTML = v; };
    set('k', `<span class="fuq-dot" style="background:${kc}"></span>K ${k[1]} · ${kl}`);
    set('kt', `${hora(k[0])}–${hora(k[0] + 10800)} · ${fecha(k[0])}${k[2] ? ' · preliminar' : ''}`);
    set('dh', `${nf(dh[1])} nT`);
    set('f', f ? `${nf(f[1], 1)} nT` : '—');
    set('ult', `${hora(last)} · ${fecha(last)}`);
    const age = (Date.now() / 1000 - Date.parse(D.actualizado) / 1000) / 60;
    const note = root.querySelector('.fuq-stale');
    note.hidden = age < 90;
    if (age >= 90) note.textContent = `Los datos tienen ${age < 1440 ? Math.round(age / 60) + ' h' : Math.round(age / 1440) + ' días'} de retraso. Para ver el registro en vivo, abre el monitor del IGAC.`;
    set('act', `Copia de los datos: ${hora(Date.parse(D.actualizado) / 1000)} hora de Colombia`);
  }

  function render() {
    if (!D) return;
    status();
    drawMag();
    bars('k', D.k, { width: 10800, max: 9, axis: 'd', ref: [5, 'Tormenta (K ≥ 5)'],
      color: d => kNivel(d[1])[1], label: d => `<b>${dia(d[0])} ${hora(d[0])}–${hora(d[0] + 10800)}</b><br>K ${d[1]} · ${kNivel(d[1])[0]}${d[2] ? ' · preliminar' : ''}` });
    drawDH();
    bars('ak', D.ak, { width: 86400, axis: 'm', color: () => '#4f64a8', label: d => `<b>${fecha(d[0])}</b><br>Ak ${nf(d[1])}${d[2] ? ' · preliminar' : ''}` });
    bars('dhdt', D.dhdt, { width: 3600, axis: 'd', color: () => '#a8441c', label: d => `<b>${dia(d[0])} ${hora(d[0])}</b><br>${nf(d[1], 2)} nT/min` });
    root.classList.add('fuq-ok');
  }

  // Fuente 1: la API pública del IGAC (requiere que el IGAC autorice este sitio con Access-Control-Allow-Origin).
  // Fuente 2: la copia en la rama datos-fuq (workflow datos-fuq.yml).
  const API = 'https://monitor-fuq.igac.gov.co/api/v1/data/latest?';
  async function fromIGAC() {
    const get = async q => {
      const r = await fetch(API + q, { cache: 'no-store' });
      if (!r.ok) throw new Error(r.status);
      const b = await r.json(); if (b.status !== 'success') throw new Error('estado');
      return b.data.slice().sort((a, b) => a.timestamp < b.timestamp ? -1 : 1);
    };
    const [lemi, gsm, k, dh, ak, dhdt] = await Promise.all([
      get('limit=1442&step=1&sensor_id=LEMI025_97_0001&agregado=minuto'), get('limit=1442&step=1&sensor_id=GSM19_3079549_0001&agregado=minuto'),
      get('indice=k&limit=56'), get('indice=dh&limit=1008&step=10'), get('indice=ak&limit=30'), get('indice=dhdt&limit=168')]);
    const ts = s => Math.round(Date.parse(s + 'Z') / 1000), t0 = ts(lemi[0].timestamp), off = s => (ts(s) - t0) / 60;
    return {
      actualizado: new Date().toISOString(), directo: true,
      mag: { t0, paso: 60, hez: lemi.filter(d => d.x != null).map(d => [off(d.timestamp), d.x, d.y, d.z]),
             f: gsm.filter(d => d.f != null).map(d => [off(d.timestamp), d.f]) },
      k: k.filter(d => d.k != null).map(d => [ts(d.timestamp), d.k, d.preliminar ? 1 : 0]),
      dh: dh.filter(d => d.dh != null).map(d => [ts(d.timestamp), d.dh, d.dh_min]),
      ak: ak.filter(d => d.ak != null).map(d => [ts(d.timestamp), d.ak, d.preliminar ? 1 : 0]),
      dhdt: dhdt.filter(d => d.dhdt != null).map(d => [ts(d.timestamp), d.dhdt]),
    };
  }
  async function fromCopy() {
    const r = await fetch(root.dataset.src + '?v=' + Math.floor(Date.now() / 300000), { cache: 'no-store' });
    if (!r.ok) throw new Error(r.status);
    return r.json();
  }
  let direct = true;
  async function load() {
    for (const src of direct ? [fromIGAC, fromCopy] : [fromCopy]) {
      try { D = await src(); root.classList.remove('fuq-wait'); render(); return; }
      catch (e) { console.warn('FUQ', src.name, e); if (src === fromIGAC) direct = false; }
    }
    if (!D) { root.classList.remove('fuq-ok'); root.classList.add('fuq-wait'); }
  }
  let rt; window.addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(render, 150); });
  const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); load(); setInterval(load, 10 * 60 * 1000); } }, { rootMargin: '300px' });
  io.observe(root);
})();
