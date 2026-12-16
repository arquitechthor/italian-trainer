/**
 * Mapa de Italia (window.CursoMapa) para la portada: el viaje por Italia. Cada lección es una ciudad
 * ("lat"/"lon" en data/lecciones.json) y cada requisito una ruta entre dos ciudades. Si dos lecciones
 * desbloquean una, a esa ciudad llegan dos rutas.
 *
 * La costa es un trazado simplificado hecho a mano con coordenadas reales de puntos de la costa y de la
 * frontera (no es un mapa preciso, es una ilustración). Proyección equirectangular corregida con el
 * coseno de la latitud media (42°), suficiente a esta escala. Estilo de mapa antiguo con los colores
 * del travertino y el ladrillo del Coliseo (variables --mapa-* en styles.css).
 */
(function () {
  const K = window.Curso;
  const { esc } = K;

  // Península y frontera norte, en el sentido de las agujas del reloj desde Ventimiglia.
  const PENINSULA = [
    [43.79, 7.53], [43.82, 7.78], [43.88, 8.03], [44.05, 8.22], [44.31, 8.48], [44.41, 8.93], [44.33, 9.21],
    [44.10, 9.82], [43.87, 10.25], [43.55, 10.31], [43.25, 10.53], [42.93, 10.50], [42.76, 10.88], [42.40, 11.15],
    [42.09, 11.79], [41.77, 12.22], [41.45, 12.62], [41.23, 13.05], [41.21, 13.57], [41.00, 13.95], [40.84, 14.25],
    [40.62, 14.37], [40.68, 14.77], [40.40, 14.98], [40.25, 14.90], [40.07, 15.63], [39.81, 15.79], [39.36, 16.04],
    [38.95, 16.20], [38.62, 15.83], [38.25, 15.63], [38.11, 15.65], [37.92, 16.06], [38.30, 16.45], [38.69, 16.55],
    [38.90, 16.85], [39.08, 17.13], [39.40, 17.05], [39.75, 16.50], [40.10, 16.70], [40.47, 17.24], [40.30, 17.70],
    [40.06, 17.98], [39.80, 18.36], [40.15, 18.49], [40.64, 17.95], [40.95, 17.30], [41.12, 16.87], [41.32, 16.28],
    [41.63, 15.92], [41.70, 16.10], [41.88, 16.18], [41.93, 15.88], [42.00, 14.99], [42.11, 14.71], [42.46, 14.21],
    [42.95, 13.88], [43.30, 13.70], [43.62, 13.52], [43.91, 12.91], [44.06, 12.57], [44.42, 12.28], [44.95, 12.53],
    [45.22, 12.28], [45.44, 12.40], [45.60, 12.88], [45.68, 13.39], [45.65, 13.78], [45.60, 13.87],
    // frontera: Eslovenia, Austria, Suiza y Francia
    [45.94, 13.62], [46.22, 13.45], [46.50, 13.58], [46.65, 12.90], [46.70, 12.30], [46.97, 12.20], [47.00, 11.50],
    [46.84, 10.50], [46.53, 10.45], [46.60, 10.10], [46.40, 9.40], [46.50, 9.33], [46.40, 9.00], [45.82, 9.00],
    [46.10, 8.45], [46.25, 8.03], [45.94, 7.87], [45.98, 7.66], [45.87, 7.17], [45.83, 6.86], [45.68, 6.88],
    [45.25, 6.93], [44.93, 6.73], [44.42, 6.88], [44.15, 7.56], [43.79, 7.53],
  ];
  const SICILIA = [
    [38.27, 15.65], [38.22, 15.24], [38.04, 14.02], [38.12, 13.36], [38.18, 12.73], [38.02, 12.50], [37.80, 12.43],
    [37.65, 12.59], [37.51, 13.08], [37.26, 13.58], [37.10, 13.94], [37.06, 14.25], [36.72, 14.85], [36.69, 15.14],
    [37.07, 15.29], [37.23, 15.22], [37.50, 15.09], [37.85, 15.29], [38.19, 15.56],
  ];
  const CERDENA = [
    [41.24, 9.19], [40.92, 9.50], [40.53, 9.83], [40.38, 9.70], [39.94, 9.70], [39.10, 9.52], [39.21, 9.11],
    [38.99, 8.98], [38.87, 8.64], [39.05, 8.40], [39.40, 8.40], [39.90, 8.52], [40.30, 8.47], [40.56, 8.16],
    [40.94, 8.22], [40.84, 8.40], [40.91, 8.71],
  ];
  // Montañas dibujadas como en los mapas antiguos: los Alpes y la espina de los Apeninos.
  const ALPES = [[45.30, 7.05], [45.75, 7.35], [45.95, 7.95], [46.20, 8.70], [46.30, 9.40], [46.35, 10.10], [46.45, 10.80],
    [46.55, 11.50], [46.55, 12.20], [46.40, 12.90], [46.25, 13.35], [44.55, 7.20], [44.90, 7.05]];
  const APENINOS = [[44.45, 8.70], [44.40, 9.60], [44.20, 10.40], [44.05, 11.10], [43.75, 11.90], [43.30, 12.70], [42.85, 13.15],
    [42.45, 13.55], [41.95, 13.95], [41.55, 14.40], [41.10, 15.00], [40.60, 15.60], [40.15, 15.95], [39.60, 16.15], [39.10, 16.40],
    [38.55, 16.20], [37.95, 14.70], [37.80, 14.20], [40.20, 9.30], [39.90, 9.20]];

  const LAT0 = 47.4;
  const LON0 = 6.2;
  const K_ESC = 72;
  const COS = Math.cos((42 * Math.PI) / 180);
  const ANCHO = Math.round((18.9 - LON0) * COS * K_ESC);
  const ALTO = Math.round((LAT0 - 36.3) * K_ESC);
  const xy = ([lat, lon]) => [(lon - LON0) * COS * K_ESC, (LAT0 - lat) * K_ESC];
  const camino = (pts) => `M${pts.map((p) => xy(p).map((v) => v.toFixed(1)).join(' ')).join('L')}Z`;

  function el(nombre, attrs = {}, hijos = '') {
    return `<${nombre} ${Object.entries(attrs).map(([k, v]) => `${k}="${esc(v)}"`).join(' ')}>${hijos}</${nombre}>`;
  }

  function montana([lat, lon]) {
    const [x, y] = xy([lat, lon]);
    return `<path class="montana" d="M${(x - 7).toFixed(1)} ${(y + 4).toFixed(1)}l7 -10l7 10M${(x - 1).toFixed(1)} ${(y - 3).toFixed(1)}l2 3"/>`;
  }

  function rosa(cx, cy, r) {
    const puntas = [0, 90, 180, 270].map((a) => {
      const t = (a * Math.PI) / 180;
      const p = (d, ang) => [cx + Math.sin(ang) * d, cy - Math.cos(ang) * d];
      const [x1, y1] = p(r, t);
      const [x2, y2] = p(r * 0.22, t + Math.PI / 4);
      const [x3, y3] = p(r * 0.22, t - Math.PI / 4);
      return `<path class="rosa-punta${a === 0 ? ' rosa-norte' : ''}" d="M${cx} ${cy}L${x2.toFixed(1)} ${y2.toFixed(1)}L${x1.toFixed(1)} ${y1.toFixed(1)}L${x3.toFixed(1)} ${y3.toFixed(1)}Z"/>`;
    }).join('');
    return `<g class="rosa" aria-hidden="true"><circle cx="${cx}" cy="${cy}" r="${r * 0.62}"/><circle cx="${cx}" cy="${cy}" r="${r * 0.7}"/>${puntas}
      <text x="${cx}" y="${cy - r - 6}" text-anchor="middle">N</text></g>`;
  }

  const DESPL = { n: [0, -16, 'middle'], s: [0, 26, 'middle'], e: [14, 5, 'start'], o: [-14, 5, 'end'], ne: [10, -12, 'start'], no: [-10, -12, 'end'], se: [10, 22, 'start'], so: [-10, 22, 'end'] };

  function dibujar(cont, datos, prog) {
    const est = new Map(datos.lecciones.map((l) => [l.id, K.estado(l, prog)]));
    const pos = new Map(datos.lecciones.map((l) => [l.id, xy([l.lat, l.lon])]));
    const rutas = datos.lecciones.flatMap((l) => (l.requiere || []).map((r) => {
      const [x1, y1] = pos.get(r);
      const [x2, y2] = pos.get(l.id);
      // Curva suave: el punto de control se separa de la recta hacia un lado.
      const mx = (x1 + x2) / 2;
      const my = (y1 + y2) / 2;
      const dx = x2 - x1;
      const dy = y2 - y1;
      const largo = Math.hypot(dx, dy) || 1;
      const cx = mx - (dy / largo) * largo * 0.18;
      const cy = my + (dx / largo) * largo * 0.18;
      const hecha = est.get(r) === 'superada';
      return `<path class="ruta${hecha ? ' ruta-hecha' : ''}" d="M${x1.toFixed(1)} ${y1.toFixed(1)}Q${cx.toFixed(1)} ${cy.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)}"/>`;
    })).join('');
    const ciudades = datos.lecciones.map((l, i) => {
      const [x, y] = pos.get(l.id);
      const e = est.get(l.id);
      const [ox, oy, ancla] = DESPL[l.etiqueta || 's'];
      const marca = { superada: '✓', disponible: String(i + 1), bloqueada: '🔒' }[e];
      const titulo = `${l.lugar}: ${l.titulo} (${{ superada: 'superada', disponible: 'disponible', bloqueada: 'bloqueada' }[e]})`;
      return `<a class="ciudad ciudad-${e}" href="${esc(K.urlLeccion(l.id))}" aria-label="${esc(titulo)}">
          <title>${esc(titulo)}</title>
          ${e === 'disponible' ? `<circle class="ciudad-halo" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="15"/>` : ''}
          <circle class="ciudad-punto" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="11"/>
          <text class="ciudad-marca" x="${x.toFixed(1)}" y="${(y + 4).toFixed(1)}" text-anchor="middle">${esc(marca)}</text>
          <text class="ciudad-nombre" x="${(x + ox).toFixed(1)}" y="${(y + oy).toFixed(1)}" text-anchor="${ancla}">${esc(l.lugar)}</text>
        </a>`;
    }).join('');

    const [mx, my] = xy([37.15, 7.0]);
    cont.innerHTML = `<svg class="mapa-italia" viewBox="0 0 ${ANCHO} ${ALTO}" role="group" aria-labelledby="mapa-titulo">
      <title id="mapa-titulo">Mapa del viaje por Italia: cada ciudad es una lección</title>
      <defs>
        <pattern id="olas" width="28" height="14" patternUnits="userSpaceOnUse">
          <path d="M0 9 q7 -6 14 0 t14 0" fill="none" class="ola"/>
        </pattern>
        <filter id="papel" x="0" y="0" width="100%" height="100%">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" result="ruido"/>
          <feColorMatrix type="saturate" values="0"/>
          <feComponentTransfer><feFuncA type="table" tableValues="0 0.08"/></feComponentTransfer>
          <feBlend in="SourceGraphic" mode="multiply"/>
        </filter>
      </defs>
      <rect class="mar" width="${ANCHO}" height="${ALTO}"/>
      <rect width="${ANCHO}" height="${ALTO}" fill="url(#olas)"/>
      <g class="costa-sombra" aria-hidden="true">
        <path d="${camino(PENINSULA)}"/><path d="${camino(SICILIA)}"/><path d="${camino(CERDENA)}"/>
      </g>
      <g class="tierra" filter="url(#papel)" aria-hidden="true">
        <path d="${camino(PENINSULA)}"/><path d="${camino(SICILIA)}"/><path d="${camino(CERDENA)}"/>
      </g>
      <g aria-hidden="true">${ALPES.map(montana).join('')}${APENINOS.map(montana).join('')}</g>
      <g class="mares" aria-hidden="true">
        ${el('text', { x: xy([40.0, 11.4])[0], y: xy([40.0, 11.4])[1], 'text-anchor': 'middle' }, 'Mar Tirreno')}
        ${el('text', { x: xy([42.75, 16.6])[0], y: xy([42.75, 16.6])[1], 'text-anchor': 'middle', transform: `rotate(-38 ${xy([42.75, 16.6]).join(' ')})` }, 'Mare Adriatico')}
        ${el('text', { x: xy([37.6, 17.6])[0], y: xy([37.6, 17.6])[1], 'text-anchor': 'middle' }, 'Mar Ionio')}
        ${el('text', { x: xy([43.65, 8.9])[0], y: xy([43.65, 8.9])[1], 'text-anchor': 'middle' }, 'Mar Ligure')}
      </g>
      <g class="rutas" aria-hidden="true">${rutas}</g>
      <g class="ciudades">${ciudades}</g>
      ${rosa(xy([45.9, 17.2])[0], xy([45.9, 17.2])[1], 34)}
      <g class="cartela" aria-hidden="true" transform="translate(${mx.toFixed(1)} ${my.toFixed(1)})">
        <rect x="-8" y="-34" width="236" height="62" rx="4"/>
        <rect x="-3" y="-29" width="226" height="52" rx="2" class="cartela-dentro"/>
        <text x="110" y="-6" text-anchor="middle" class="cartela-titulo">Viaggio in Italia</text>
        <text x="110" y="14" text-anchor="middle" class="cartela-sub">un viaje de lección en lección</text>
      </g>
      <rect class="marco" x="4" y="4" width="${ANCHO - 8}" height="${ALTO - 8}"/>
    </svg>`;
  }

  window.CursoMapa = { dibujar };
})();
