/* Mapa de trayectoria: países y lugares resaltados.
   Los datos están en <script id="tm-data" type="application/json"> dentro de trayectoria.html.
   Para agregar un lugar, edita .tm-data en la página (o vuelve a generarla) con su posición x, y. */
(function () {
  const root = document.getElementById('mapa');
  const dataEl = document.getElementById('tm-data');
  if (!root || !dataEl) return;
  const D = JSON.parse(dataEl.textContent);
  const svg = root.querySelector('.tm-svg');
  const gCountries = svg.querySelector('.tm-countries');
  const gMarkers = svg.querySelector('.tm-markers');
  const tip = root.querySelector('.tm-tip');
  const panel = root.querySelector('.tm-panel');
  const NS = 'http://www.w3.org/2000/svg';
  const cat = Object.fromEntries(D.cats.map(c => [c.id, c]));
  const active = new Set(D.cats.map(c => c.id));
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let vb = D.views.mundo.slice();
  let selected = null;

  // Países: el contorno se carga desde assets/mapa-mundo.svg (Natural Earth, dominio público)
  fetch(svg.dataset.src).then(r => r.ok ? r.text() : Promise.reject()).then(txt => {
    const doc = new DOMParser().parseFromString(txt, 'image/svg+xml');
    const visited = new Set(D.places.map(p => p.map));
    doc.querySelectorAll('path').forEach(p => {
      const el = document.createElementNS(NS, 'path');
      el.setAttribute('d', p.getAttribute('d'));
      const name = p.getAttribute('data-name');
      if (visited.has(name)) {
        el.setAttribute('class', 'tm-visited');
        el.dataset.country = name;
        el.addEventListener('click', () => showCountry(name));
      }
      gCountries.appendChild(el);
    });
    root.classList.add('tm-ready');
  }).catch(() => root.classList.add('tm-nomap'));

  // Marcadores
  const markers = D.places.map(p => {
    const g = document.createElementNS(NS, 'g');
    g.setAttribute('class', 'tm-marker');
    g.setAttribute('tabindex', '0');
    g.setAttribute('role', 'button');
    g.setAttribute('aria-label', `${p.name}, ${p.country}`);
    const cats = [...new Set(p.items.map(i => i.cat))];
    const halo = document.createElementNS(NS, 'circle'); halo.setAttribute('class', 'tm-halo');
    const dot = document.createElementNS(NS, 'circle'); dot.setAttribute('class', 'tm-dot');
    dot.setAttribute('fill', cat[cats[0]].color);
    g.append(halo, dot);
    if (cats.length > 1) {          // segundo color como anillo
      const ring = document.createElementNS(NS, 'circle'); ring.setAttribute('class', 'tm-ring');
      ring.setAttribute('stroke', cat[cats[1]].color); g.appendChild(ring);
    }
    gMarkers.appendChild(g);
    g.addEventListener('mouseenter', () => showTip(p));
    g.addEventListener('mouseleave', hideTip);
    g.addEventListener('focus', () => { if (g.matches(':focus-visible')) showTip(p); });
    g.addEventListener('blur', hideTip);
    g.addEventListener('click', e => { e.stopPropagation(); select(p); });
    g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); select(p); } });
    return { p, g, cats };
  });
  svg.addEventListener('click', () => { selected = null; hideTip(); mark(); showDetail(null); });

  function layout() {
    const s = vb[2] / 1000;                                         // grosor de líneas del mapa
    const u = vb[2] / Math.max(240, svg.clientWidth || 800);        // 1 px de pantalla en unidades del mapa
    markers.forEach(({ p, g }) => {
      g.setAttribute('transform', `translate(${p.x} ${p.y})`);
      g.querySelector('.tm-dot').setAttribute('r', 4.6 * u);
      g.querySelector('.tm-dot').setAttribute('stroke-width', 1.5 * u);
      g.querySelector('.tm-halo').setAttribute('r', 11 * u);
      const ring = g.querySelector('.tm-ring');
      if (ring) { ring.setAttribute('r', 7 * u); ring.setAttribute('stroke-width', 2 * u); }
    });
    svg.style.setProperty('--tm-s', s);
    svg.setAttribute('viewBox', vb.map(v => v.toFixed(2)).join(' '));
  }
  window.addEventListener('resize', layout);

  function zoomTo(name) {
    const target = D.views[name];
    root.querySelectorAll('[data-view]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.view === name)));
    if (reduce) { vb = target.slice(); layout(); return; }
    const from = vb.slice(), t0 = performance.now(), dur = 650;
    const step = now => {
      const k = Math.min(1, (now - t0) / dur), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      vb = from.map((v, i) => v + (target[i] - v) * e); layout();
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }

  function itemsHTML(p) {
    return p.items.filter(i => active.has(i.cat)).map(i =>
      `<li><span class="tm-cat" style="--c:${cat[i.cat].color}">${cat[i.cat].label}${i.year ? ' · ' + i.year : ''}</span>` +
      `<strong>${i.title}</strong><span>${i.text}</span></li>`).join('');
  }
  function placeTip(p) {
    const r = svg.getBoundingClientRect(), box = root.querySelector('.tm-map').getBoundingClientRect();
    const x = r.left - box.left + (p.x - vb[0]) / vb[2] * r.width;
    const y = r.top - box.top + (p.y - vb[1]) / vb[3] * r.height;
    tip.style.left = Math.max(8, Math.min(box.width - tip.offsetWidth - 8, x - tip.offsetWidth / 2)) + 'px';
    const above = y - tip.offsetHeight - 16;
    tip.style.top = (above > 4 ? above : y + 16) + 'px';
  }
  function showTip(p) {
    const its = p.items.filter(i => active.has(i.cat)), MAX = 5;
    const rows = its.slice(0, MAX).map(i =>
      `<li><i style="--c:${cat[i.cat].color}"></i><span>${i.year ? `<b>${i.year}</b> · ` : ''}${i.title}</span></li>`).join('');
    const more = its.length > MAX ? `<p class="tm-more">y ${its.length - MAX} más · toca el punto para ver todo</p>` : '';
    tip.innerHTML = `<p class="tm-place">${p.name}</p><p class="tm-country">${p.country}</p><ul class="tm-brief">${rows}</ul>${more}`;
    tip.hidden = false; placeTip(p);
  }
  function showDetail(p) {
    const box = panel.querySelector('.tm-detail');
    if (!p) { box.hidden = true; box.innerHTML = ''; return; }
    box.innerHTML = `<button type="button" class="tm-close" aria-label="Cerrar detalle">×</button>` +
      `<p class="tm-place">${p.name}</p><p class="tm-country">${p.country}</p><ul>${itemsHTML(p)}</ul>`;
    box.hidden = false;
    box.querySelector('.tm-close').addEventListener('click', () => { selected = null; hideTip(); mark(); showDetail(null); });
    const list = panel.querySelector('.tm-list'), row = panel.querySelector(`[data-place="${p.id}"]`);
    if (row) list.scrollTop += row.getBoundingClientRect().top - list.getBoundingClientRect().top - 8;
  }
  function hideTip() { tip.hidden = true; }
  function mark() {
    markers.forEach(({ p, g }) => g.classList.toggle('tm-selected', p === selected));
    root.querySelectorAll('.tm-list [data-place]').forEach(b => b.classList.toggle('tm-on', selected && b.dataset.place === selected.id));
  }
  function select(p, fromList) {
    selected = p; mark(); showDetail(p);
    const needed = D.views[p.view];
    const inside = p.x > vb[0] && p.x < vb[0] + vb[2] && p.y > vb[1] && p.y < vb[1] + vb[3];
    hideTip();                                   // el detalle completo se muestra en el panel
    if (fromList && (!inside || vb[2] > needed[2] * 1.05)) zoomTo(p.view);
  }
  function showCountry(name) {
    const grp = panel.querySelector(`[data-country="${name}"]`);
    if (!grp) return;
    panel.querySelectorAll('.tm-group').forEach(g => g.classList.toggle('tm-flash', g === grp));
    grp.scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' });
  }

  // Filtros por categoría
  root.querySelectorAll('[data-cat]').forEach(btn => btn.addEventListener('click', () => {
    const c = btn.dataset.cat;
    if (active.has(c) && active.size === 1) return;          // siempre queda al menos una
    active.has(c) ? active.delete(c) : active.add(c);
    btn.setAttribute('aria-pressed', String(active.has(c)));
    markers.forEach(({ g, cats }) => {
      const on = cats.filter(k => active.has(k));
      g.classList.toggle('tm-off', !on.length);
      if (!on.length) return;
      g.querySelector('.tm-dot').setAttribute('fill', cat[on[0]].color);
      let ring = g.querySelector('.tm-ring');
      if (on.length > 1) {
        if (!ring) { ring = document.createElementNS(NS, 'circle'); ring.setAttribute('class', 'tm-ring'); g.appendChild(ring); }
        ring.setAttribute('stroke', cat[on[1]].color);
      } else if (ring) ring.remove();
    });
    layout();
    panel.querySelectorAll('[data-place]').forEach(b => {
      const p = D.places.find(q => q.id === b.dataset.place);
      b.closest('li').hidden = !p.items.some(i => active.has(i.cat));
    });
    panel.querySelectorAll('.tm-group').forEach(g => { g.hidden = !g.querySelector('li:not([hidden])'); });
    hideTip(); selected = null; mark(); showDetail(null);
  }));
  root.querySelectorAll('[data-view]').forEach(b => b.addEventListener('click', () => { hideTip(); selected = null; mark(); showDetail(null); zoomTo(b.dataset.view); }));
  panel.querySelectorAll('[data-place]').forEach(b => b.addEventListener('click', () => {
    select(D.places.find(q => q.id === b.dataset.place), true);
    if (window.innerWidth < 1000) root.querySelector('.tm-map').scrollIntoView({ block: 'start', behavior: reduce ? 'auto' : 'smooth' });
  }));
  layout();
})();
