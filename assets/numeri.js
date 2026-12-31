/**
 * Números en italiano (window.Numeri) y las tres piezas interactivas de la lección «numeri» (Bari). Solo de
 * Italian Trainer: son elementos propios que se escriben en el HTML de "explicacion" (scripts/lecciones_it.py), así
 * que el motor común (leccion.js) no cambia.
 *   <numeri-tabla>     tabla del 0 al 99 coloreada por patrón; al tocar un número se ve cómo se forma y suena.
 *   <numeri-maquina>   escribe cualquier número (0–999.999.999) o precio (12,50) y lo descompone en piezas.
 *   <numeri-practica>  práctica sin fin (cifra ↔ letras y de oído). Pide la cuenta Kopi, como todo lo que
 *                      evalúa, pero no guarda nada.
 *
 * Formas elegidas donde el uso duda: centouno, centootto (se acepta centotto), centottanta (se acepta centoottanta).
 */
(function () {
  const BASE = ['zero', 'uno', 'due', 'tre', 'quattro', 'cinque', 'sei', 'sette', 'otto', 'nove', 'dieci', 'undici', 'dodici',
    'tredici', 'quattordici', 'quindici', 'sedici', 'diciassette', 'diciotto', 'diciannove'];
  const DECENAS = ['', '', 'venti', 'trenta', 'quaranta', 'cinquanta', 'sessanta', 'settanta', 'ottanta', 'novanta'];
  const MAXIMO = 999999999;

  /** Piezas de 1–999. Pieza: { v: valor, t: texto en la palabra, de: forma suelta, c: clase }. */
  function grupo(n) {
    const p = [];
    const c = Math.floor(n / 100);
    const r = n % 100;
    if (c > 1) p.push({ v: c, t: BASE[c], de: BASE[c], c: 'unidad' });
    if (c) p.push({ v: 100, t: r >= 80 && r < 90 ? 'cent' : 'cento', de: 'cento', c: 'cien' });
    if (r && r < 20) p.push({ v: r, t: BASE[r], de: BASE[r], c: r > 10 ? 'dici' : 'unidad' });
    if (r >= 20) {
      const d = DECENAS[Math.floor(r / 10)];
      const u = r % 10;
      p.push({ v: r - u, t: u === 1 || u === 8 ? d.slice(0, -1) : d, de: d, c: 'decena' });
      if (u) p.push({ v: u, t: BASE[u], de: BASE[u], c: 'unidad' });
    }
    return p;
  }

  /** «tre» al final de una palabra compuesta lleva tilde. */
  function acentuar(palabra) {
    const u = palabra[palabra.length - 1];
    if (palabra.length > 1 && u.t === 'tre') u.t = 'tré';
    return palabra;
  }

  /** Palabras del número; cada palabra es una lista de piezas. */
  function palabras(n) {
    if (n === 0) return [[{ v: 0, t: 'zero', de: 'zero', c: 'unidad' }]];
    const out = [];
    const mill = Math.floor(n / 1e6);
    const mil = Math.floor(n / 1000) % 1000;
    const resto = n % 1000;
    if (mill) {
      out.push(mill === 1 ? [{ v: 1, t: 'un', de: 'uno', c: 'unidad' }] : acentuar(grupo(mill)));
      const m = mill === 1 ? 'milione' : 'milioni';
      out.push([{ v: 1e6, t: m, de: 'milione', c: 'millon' }]);
    }
    const w = [];
    if (mil === 1) w.push({ v: 1000, t: 'mille', de: 'mille', c: 'mil' });
    else if (mil) w.push(...grupo(mil), { v: 1000, t: 'mila', de: 'mille', c: 'mil' });
    if (resto) w.push(...grupo(resto));
    if (w.length) out.push(acentuar(w));
    return out;
  }

  const letras = (n) => palabras(n).map((w) => w.map((p) => p.t).join('')).join(' ');

  /** Todas las grafías que se dan por buenas (la primera es la que se enseña). */
  function variantes(n) {
    const a = letras(n);
    return [...new Set([a, a.replace(/centootto/g, 'centotto'), a.replace(/centottant/g, 'centoottant'), a.replace(/centouno/g, 'centuno')])];
  }

  /** Precio en euros y céntimos, como se dice en una tienda. */
  function precio(euros, cent) {
    const cts = cent === 1 ? 'un centesimo' : `${letras(cent)} centesimi`;
    if (!euros && cent) return cts;
    const e = euros === 1 ? 'un euro' : `${letras(euros)}${euros && euros % 1e6 === 0 ? ' di' : ''} euro`;
    if (!cent) return e;
    return `${e} e ${cent < 10 ? cts : letras(cent)}`;
  }

  /** Reglas que se han aplicado en un número, en español. */
  function reglas(n) {
    const ps = palabras(n);
    const r = [];
    ps.flat().forEach((p, i, todas) => {
      const sig = todas[i + 1];
      if (p.c === 'decena' && p.t !== p.de) r.push(`${p.de} + ${sig.de} → ${p.t}${sig.t}: la decena pierde su vocal delante de ${sig.de}.`);
      if (p.c === 'cien' && p.t !== p.de) r.push('cento + ottanta → centottanta: aquí cento también pierde la o.');
      if (p.t === 'tré') r.push('«tre» al final de un número compuesto lleva tilde: -tré.');
      if (p.t === 'mila') r.push('A partir de 2000, mille pasa a ser -mila.');
      if (p.c === 'dici') r.push(p.v < 17 ? 'Del 11 al 16, -dici va detrás.' : 'Del 17 al 19, dici- va delante.');
      if (p.c === 'cien' && sig && sig.v === 8) r.push('Con cento no se pierde nada: centootto. También verás «centotto».');
      if (p.t === 'milioni') r.push('Millones: milione es un sustantivo, va separado y tiene plural (milioni).');
      if (p.t === 'milione') r.push('Un millón: un milione, separado.');
    });
    if (!r.length) r.push(ps.flat().length > 1 ? 'Solo hay que pegar las piezas, de mayor a menor y sin «y».' : 'Es una pieza suelta: se aprende tal cual.');
    return [...new Set(r)];
  }

  /** Lee lo que escribe el usuario: { n } o { euros, cent }, o null si no se entiende o se pasa. */
  function interpretar(texto) {
    const t = String(texto).replace(/[\s€]/g, '');
    const dec = t.match(/^(\d{1,3}(?:\.\d{3})+|\d+),(\d{1,2})$/) || t.match(/^(\d+)\.(\d{1,2})$/);
    const entero = (x) => Number(x.replace(/\./g, ''));
    if (dec) {
      const euros = entero(dec[1]);
      return euros > MAXIMO ? null : { euros, cent: Number(dec[2].padEnd(2, '0')) };
    }
    if (!/^(\d{1,3}(\.\d{3})+|\d+)$/.test(t)) return null;
    const n = entero(t);
    return n > MAXIMO ? null : { n };
  }

  const cifra = (n) => String(n).replace(/\B(?=(\d{3})+$)/g, '.');

  window.Numeri = { letras, variantes, precio, palabras, reglas, interpretar, cifra, MAXIMO };
  if (!window.customElements || !window.Curso) return;

  // ── Piezas interactivas ──────────────────────────────────────────────────────────────
  const { esc } = window.Curso;
  const V = window.CursoVoz;
  const it = (t) => `<span lang="it">${esc(t)}</span>`;

  const coloreada = (n) => palabras(n).map((w) => w.map((p) => `<span class="np np-${p.c}">${esc(p.t)}</span>`).join('')).join(' ');

  const voces = (texto) => (V.hayVoz()
    ? `<button class="btn btn-secundario btn-sm" type="button" data-num-decir="${esc(texto)}">🔊 Escuchar</button>
       <button class="btn btn-secundario btn-sm" type="button" data-num-decir="${esc(texto)}" data-lento>🐢 Más despacio</button>` : '');

  function escucharVoces(el) {
    el.addEventListener('click', (ev) => {
      const b = ev.target.closest('[data-num-decir]');
      if (b) V.decir(b.dataset.numDecir, { lento: b.hasAttribute('data-lento') });
    });
  }

  function visor(n) {
    const suma = palabras(n).flat();
    return `<p class="num-cifra">${cifra(n)}</p>
      <p class="num-palabra" lang="it">${coloreada(n)}</p>
      ${suma.length > 1 ? `<p class="num-suma">${suma.map((p) => it(p.de)).join(' + ')}</p>` : ''}
      <ul class="num-reglas">${reglas(n).map((r) => `<li>${esc(r)}</li>`).join('')}</ul>
      <p class="num-voces">${voces(letras(n))}</p>`;
  }

  const PATRONES = [
    ['base', '0–10: de memoria', (n) => n <= 10],
    ['dici', '11–16: …dici', (n) => n > 10 && n < 17],
    ['dicia', '17–19: dici…', (n) => n > 16 && n < 20],
    ['decena', 'Decenas', (n) => n >= 20 && n % 10 === 0],
    ['pierde', 'Con 1 y 8: cae la vocal', (n) => n > 20 && (n % 10 === 1 || n % 10 === 8)],
    ['tre', 'Con 3: -tré', (n) => n > 20 && n % 10 === 3],
    ['suma', 'El resto: solo pegar', () => true],
  ];
  const patron = (n) => PATRONES.find((p) => p[2](n))[0];

  customElements.define('numeri-tabla', class extends HTMLElement {
    connectedCallback() {
      if (this.dataset.lista) return;
      this.dataset.lista = '1';
      const celdas = Array.from({ length: 100 }, (_, n) =>
        `<button type="button" class="num-celda num-${patron(n)}" data-n="${n}" aria-label="${n}: ${letras(n)}" aria-pressed="false">${n}</button>`).join('');
      this.innerHTML = `<div class="num-visor" aria-live="polite"></div>
        <div class="num-filtros" role="group" aria-label="Resaltar un patrón">${PATRONES.map(([id, nombre]) =>
          `<button type="button" class="num-filtro num-${id}" data-patron="${id}" aria-pressed="false">${esc(nombre)}</button>`).join('')}</div>
        <div class="num-rejilla">${celdas}</div>`;
      const elegir = (n) => {
        this.querySelector('.num-visor').innerHTML = visor(n);
        this.querySelectorAll('.num-celda').forEach((c) => c.setAttribute('aria-pressed', String(Number(c.dataset.n) === n)));
      };
      this.addEventListener('click', (ev) => {
        const c = ev.target.closest('.num-celda');
        if (c) { elegir(Number(c.dataset.n)); V.decir(letras(Number(c.dataset.n))); return; }
        const f = ev.target.closest('.num-filtro');
        if (!f) return;
        const activo = f.getAttribute('aria-pressed') !== 'true';
        this.querySelectorAll('.num-filtro').forEach((x) => x.setAttribute('aria-pressed', String(activo && x === f)));
        this.querySelectorAll('.num-celda').forEach((x) => x.classList.toggle('num-apagada', activo && !x.classList.contains(`num-${f.dataset.patron}`)));
      });
      escucharVoces(this);
      elegir(28);
      V.preparar().then(() => elegir(Number(this.querySelector('.num-celda[aria-pressed="true"]').dataset.n)));
    }
  });

  customElements.define('numeri-maquina', class extends HTMLElement {
    connectedCallback() {
      if (this.dataset.lista) return;
      this.dataset.lista = '1';
      const ejemplos = ['16', '17', '81', '103', '188', '1998', '2027', '45.300', '1.250.000', '12,50'];
      this.innerHTML = `<label class="num-etiqueta">Escribe un número o un precio
          <input class="input num-entrada" type="text" inputmode="decimal" autocomplete="off" maxlength="16" value="1998"></label>
        <div class="num-acciones"><button class="btn btn-secundario btn-sm" type="button" data-paso="-1" aria-label="Uno menos">−1</button>
          <button class="btn btn-secundario btn-sm" type="button" data-paso="1" aria-label="Uno más">+1</button>
          <button class="btn btn-primario btn-sm" type="button" data-azar>🎲 Al azar</button></div>
        <div class="num-ejemplos" role="group" aria-label="Ejemplos">${ejemplos.map((x) => `<button type="button" class="ficha" data-ej="${x}">${x}</button>`).join('')}</div>
        <div class="num-visor" aria-live="polite"></div>`;
      const entrada = this.querySelector('.num-entrada');
      const pintar = () => {
        const r = interpretar(entrada.value);
        const v = this.querySelector('.num-visor');
        if (!r) { v.innerHTML = `<p>Escribe un número entre 0 y ${cifra(MAXIMO)}, o un precio como 12,50.</p>`; return; }
        if ('n' in r) { v.innerHTML = visor(r.n); return; }
        const p = precio(r.euros, r.cent);
        v.innerHTML = `<p class="num-cifra">${cifra(r.euros)},${String(r.cent).padStart(2, '0')} €</p>
          <p class="num-palabra" lang="it">${esc(p)}</p>
          <ul class="num-reglas"><li>Primero los euros (euro no cambia en plural), luego «e» y los céntimos.</li></ul>
          <p class="num-voces">${voces(p)}</p>`;
      };
      entrada.addEventListener('input', pintar);
      this.addEventListener('click', (ev) => {
        const b = ev.target.closest('button');
        if (!b) return;
        if (b.dataset.ej) entrada.value = b.dataset.ej;
        else if (b.hasAttribute('data-azar')) entrada.value = cifra(Math.floor(Math.random() * 10 ** (2 + Math.floor(Math.random() * 6))));
        else if (b.dataset.paso) {
          const r = interpretar(entrada.value) || { n: 0 };
          entrada.value = cifra(Math.min(MAXIMO, Math.max(0, ('n' in r ? r.n : r.euros) + Number(b.dataset.paso))));
        } else return;
        pintar();
      });
      escucharVoces(this);
      pintar();
      V.preparar().then(pintar);
    }
  });

  customElements.define('numeri-practica', class extends HTMLElement {
    connectedCallback() {
      if (this.dataset.lista) return;
      this.dataset.lista = '1';
      const pintar = () => {
        if (!window.Curso.puede()) { this.innerHTML = window.Curso.avisoCuenta('practicar los números'); return; }
        if (!this.querySelector('.num-pregunta')) this.montar();
      };
      this.addEventListener('click', (ev) => this.pulsar && this.pulsar(ev));
      this.addEventListener('keydown', (ev) => {
        if (ev.key === 'Enter' && ev.target.matches('.num-respuesta')) { ev.preventDefault(); this.querySelector('[data-mirar]').click(); }
      });
      if (window.KopiCuenta) window.KopiCuenta.alCambiar(pintar);
      V.preparar().then(pintar);
    }

    montar() {
      this.innerHTML = `<div class="num-opciones">
          <label>Ejercicio <select class="input" data-modo><option value="escribir">Veo la cifra, la escribo en letras</option>
            <option value="leer">Leo el número, escribo la cifra</option>${V.hayVoz() ? '<option value="oir">Lo oigo, escribo la cifra</option>' : ''}</select></label>
          <label>Hasta <select class="input" data-hasta><option value="20">20</option><option value="100" selected>100</option>
            <option value="1000">1.000</option><option value="10000">10.000</option><option value="1000000">1.000.000</option></select></label></div>
        <div class="num-pregunta"></div>
        <label class="num-etiqueta">Tu respuesta <input class="input num-respuesta" type="text" autocomplete="off" autocapitalize="off" spellcheck="false"></label>
        <div class="num-acciones"><button class="btn btn-primario btn-sm" type="button" data-mirar>Comprobar</button>
          <button class="btn btn-secundario btn-sm" type="button" data-otra>Otro número</button><span class="num-racha"></span></div>
        <div class="num-correccion" aria-live="polite"></div>`;
      const $ = (s) => this.querySelector(s);
      let n = 0; let resuelta = false; let bien = 0; let total = 0; let racha = 0;
      const nueva = (foco) => {
        const hasta = Number($('[data-hasta]').value);
        const antes = n;
        // Escalas repartidas: con rangos grandes también salen números de pocas cifras.
        do {
          const tope = hasta <= 100 ? hasta : Math.min(hasta, 10 ** (2 + Math.floor(Math.random() * (Math.log10(hasta) - 1))));
          n = Math.floor(Math.random() * (tope + 1));
        } while (n === antes);
        resuelta = false;
        const modo = $('[data-modo]').value;
        const r = $('.num-respuesta');
        r.value = '';
        r.inputMode = modo === 'escribir' ? 'text' : 'numeric';
        r.lang = modo === 'escribir' ? 'it' : 'es';
        $('.num-correccion').innerHTML = '';
        $('[data-mirar]').textContent = 'Comprobar';
        $('.num-pregunta').innerHTML = modo === 'escribir' ? `<p class="num-cifra">${cifra(n)}</p>`
          : modo === 'leer' ? `<p class="num-palabra" lang="it">${esc(letras(n))}</p>` : `<p class="num-voces">${voces(letras(n))}</p>`;
        if (modo === 'oir' && foco) V.decir(letras(n));
        if (foco) r.focus({ preventScroll: true });
      };
      this.pulsar = (ev) => {
        const decir = ev.target.closest('[data-num-decir]');
        if (decir) { V.decir(decir.dataset.numDecir, { lento: decir.hasAttribute('data-lento') }); return; }
        if (ev.target.closest('[data-otra]')) { nueva(true); return; }
        if (!ev.target.closest('[data-mirar]')) return;
        if (resuelta) { nueva(true); return; }
        const texto = $('.num-respuesta').value.trim();
        if (!texto) { $('.num-correccion').textContent = 'Responde antes de comprobar.'; return; }
        let ok; let aviso = '';
        if ($('[data-modo]').value === 'escribir') {
          const N = window.Curso.normalizar;
          const v = variantes(n);
          ok = v.some((x) => N(x) === N(texto));
          if (ok && !v.some((x) => N(x, { tildes: true }) === N(texto, { tildes: true }))) aviso = ' Ojo con la tilde.';
        } else {
          const r = interpretar(texto);
          ok = Boolean(r) && r.n === n;
        }
        resuelta = true;
        total += 1; if (ok) { bien += 1; racha += 1; } else racha = 0;
        $('.num-racha').textContent = `${bien} de ${total}${racha > 2 ? ` · racha de ${racha}` : ''}`;
        $('[data-mirar]').textContent = 'Siguiente';
        $('.num-correccion').innerHTML = `<p class="${ok ? 'num-bien' : 'num-mal'}">${ok ? `✓ Correcto.${aviso}` : '✗ No es correcto.'}</p><div class="num-visor">${visor(n)}</div>`;
      };
      this.querySelectorAll('select').forEach((s) => s.addEventListener('change', () => nueva(false)));
      nueva(false);
    }
  });
})();
