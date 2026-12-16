/**
 * Página de una lección (leccion.html?id=<id>), pintada desde data/lecciones.json:
 * cabecera (lugar en el mapa, estado, requisitos), objetivos, vocabulario con 🔊, explicaciones,
 * frases útiles, nota cultural y ejercicios. Común a Italian Trainer y English Trainer.
 *
 * Ejercicios ("ejercicios" de la lección), cuatro tipos:
 *   elige    { pregunta, opciones, correcta, explicacion }   una opción correcta (índice)
 *   escribe  { pregunta, respuestas, explicacion }           se acepta cualquiera de "respuestas"; no
 *                                                            cuentan mayúsculas, signos ni tildes (si
 *                                                            falta una tilde se avisa, pero vale)
 *   ordena   { pregunta, palabras, explicacion }             "palabras" en el orden correcto; se
 *                                                            muestran desordenadas para tocarlas
 *   escucha  { texto, opciones, correcta, explicacion }      suena "texto" y se elige qué significa;
 *                                                            sin voz en el navegador, se lee el texto
 * Cuenta el PRIMER intento de cada ejercicio. Con todos respondidos se guarda el resultado y, con un
 * 80 % o más, la lección queda superada y desbloquea las siguientes.
 */
(async function () {
  const K = window.Curso;
  const V = window.CursoVoz;
  const C = K.C;
  const { esc } = K;
  const main = document.getElementById('leccion');
  const id = new URLSearchParams(location.search).get('id');

  let datos;
  try {
    datos = await K.cargar();
  } catch (e) {
    console.error(e);
    main.innerHTML = '<p class="callout">No se ha podido cargar la lección. Prueba a recargar la página.</p>';
    return;
  }
  const l = datos.porId.get(id);
  if (!l) {
    main.innerHTML = `<h1>Lección no encontrada</h1><p><a href="${esc(K.url('index.html#mapa'))}">Volver al ${esc(C.nombreMapa)}</a>.</p>`;
    return;
  }
  document.title = `${l.titulo} — ${C.nombre}`;
  const num = datos.lecciones.indexOf(l) + 1;
  const enlace = (x) => `<a href="${esc(K.urlLeccion(x.id))}">${esc(x.titulo)}</a>`;

  function cabecera() {
    const prog = K.progreso();
    const est = K.estado(l, prog);
    const req = (l.requiere || []).map((r) => datos.porId.get(r));
    const p = prog[l.id] || {};
    let aviso = '';
    if (est === 'bloqueada') {
      aviso = `<div class="callout callout-bloqueada"><strong>${esc(C.textoBloqueada)}</strong> Para desbloquearla, supera antes
        ${req.map((x) => `${enlace(x)}${K.estado(x, prog) === 'superada' ? ' ✓' : ''}`).join(' y ')}. Puedes leerla ya; los ejercicios
        se abren cuando esté desbloqueada.</div>`;
    } else if (est === 'superada') {
      aviso = `<div class="callout callout-superada">✓ Superada el ${esc(K.formatoFecha(p.superada))}${p.mejor ? ` (mejor resultado: ${p.mejor} %)` : ''}.</div>`;
    }
    const lugar = l.lugar ? `<span class="leccion-lugar">${esc(C.iconoLugar)} ${esc(l.lugar)}</span>` : '';
    return `<nav class="migas" aria-label="Ruta"><ol><li><a href="${esc(K.url('index.html#mapa'))}">${esc(C.nombreMapa)}</a></li><li>${C.palabraLeccion} ${num}</li></ol></nav>
      <p class="leccion-eyebrow">${lugar}${l.linea ? ` <span class="leccion-linea" style="--c:${esc((datos.lineas || {})[l.linea]?.color || 'var(--acento)')}">${esc((datos.lineas || {})[l.linea]?.nombre || '')}</span>` : ''}</p>
      <h1>${esc(l.titulo)}</h1>
      ${l.resumen ? `<p class="leccion-resumen">${esc(l.resumen)}</p>` : ''}
      ${aviso}`;
  }

  const vocab = (l.vocabulario || []).map((v) => `<tr>
      <td class="voc-t"><span lang="${esc(C.lang)}">${esc(v.t)}</span> ${V.boton(v.t)}</td>
      <td>${esc(v.es)}${v.nota ? `<span class="voc-nota">${esc(v.nota)}</span>` : ''}</td></tr>`).join('');
  const frases = (l.frases || []).map((f) => `<li><span class="frase-t" lang="${esc(C.lang)}">${esc(f.t)}</span> ${V.boton(f.t)}
      <span class="frase-es">${esc(f.es)}</span></li>`).join('');
  const explicaciones = (l.explicacion || []).map((x) => `<section class="explicacion"><h3>${esc(x.titulo)}</h3>${x.html}</section>`).join('');
  const objetivos = (l.objetivos || []).map((o) => `<li>${esc(o)}</li>`).join('');

  main.innerHTML = `
    <header class="leccion-cab" id="leccion-cab">${cabecera()}</header>
    <div class="leccion-cuerpo">
      ${objetivos ? `<section class="bloque"><h2>Qué vas a aprender</h2><ul class="objetivos">${objetivos}</ul></section>` : ''}
      ${vocab ? `<section class="bloque"><h2>Vocabulario</h2><p class="text-faint aviso-voz" hidden>Tu navegador no tiene voz en ${esc(C.nombreIdioma)}: verás el texto, pero no podrás escucharlo.</p>
        <div class="tabla-scroll"><table class="vocabulario"><thead><tr><th>${esc(C.nombreIdiomaMayus)}</th><th>Español</th></tr></thead><tbody>${vocab}</tbody></table></div></section>` : ''}
      ${explicaciones ? `<section class="bloque"><h2>Cómo funciona</h2>${explicaciones}</section>` : ''}
      ${frases ? `<section class="bloque"><h2>Frases útiles</h2><ul class="frases">${frases}</ul></section>` : ''}
      ${l.cultura ? `<aside class="bloque cultura"><h2>${esc(l.cultura.titulo)}</h2>${l.cultura.html}</aside>` : ''}
      <section class="bloque" id="ejercicios"><h2>Ejercicios</h2><div id="ejercicios-cuerpo"></div></section>
      <nav class="leccion-siguientes" id="siguientes" aria-label="Siguientes lecciones"></nav>
    </div>`;
  const hayVoz = await V.activar(main);
  if (!hayVoz) main.querySelectorAll('.aviso-voz').forEach((x) => { x.hidden = false; });

  // ── Ejercicios ───────────────────────────────────────────────────────────────────────
  const cuerpo = document.getElementById('ejercicios-cuerpo');
  let primeros = new Map(); // índice → acierto en el primer intento

  function mezclar(a) {
    const b = [...a];
    for (let i = b.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [b[i], b[j]] = [b[j], b[i]];
    }
    return b;
  }

  function opciones(e, i) {
    // Las opciones se barajan una vez por ronda; data-o guarda el índice original.
    return `<div class="opciones" role="radiogroup">${mezclar(e.opciones.map((o, k) => ({ o, k }))).map(({ o, k }) =>
      `<label class="opcion"><input type="radio" name="e${i}" value="${k}"><span>${esc(o)}</span></label>`).join('')}</div>`;
  }

  function ejercicio(e, i) {
    let cuerpoE = '';
    let enunciado = esc(e.pregunta || '');
    if (e.tipo === 'elige') cuerpoE = opciones(e, i);
    else if (e.tipo === 'escribe') {
      cuerpoE = `<input class="input escribe" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" lang="${esc(C.lang)}" aria-label="Tu respuesta">`;
    } else if (e.tipo === 'ordena') {
      cuerpoE = `<div class="ordena-respuesta" aria-label="Tu frase" aria-live="polite"></div>
        <div class="ordena-fichas">${mezclar(e.palabras.map((p, k) => ({ p, k }))).map(({ p, k }) =>
          `<button type="button" class="ficha" data-k="${k}">${esc(p)}</button>`).join('')}</div>`;
    } else if (e.tipo === 'escucha') {
      enunciado = esc(e.pregunta || '¿Qué has oído? Elige su significado.');
      cuerpoE = `<div class="escucha">
          <button class="btn btn-secundario btn-sm" type="button" data-decir="${esc(e.texto)}">🔊 Escuchar</button>
          <button class="btn btn-secundario btn-sm" type="button" data-decir="${esc(e.texto)}" data-lento>🐢 Más despacio</button>
          <button class="btn-texto" type="button" data-ver-texto>Ver el texto</button>
          <span class="escucha-texto" lang="${esc(C.lang)}" hidden>${esc(e.texto)}</span>
        </div>${opciones(e, i)}`;
    }
    return `<fieldset class="ejercicio" data-i="${i}">
        <legend><span class="ej-num">${i + 1}</span> ${enunciado}</legend>
        ${cuerpoE}
        <div class="ej-pie"><button class="btn btn-primario btn-sm" type="button" data-comprobar>Comprobar</button>
        <span class="ej-resultado" aria-live="polite"></span></div>
        <div class="ej-explicacion" hidden></div>
      </fieldset>`;
  }

  function leer(e, fs) {
    if (e.tipo === 'elige' || e.tipo === 'escucha') {
      const r = fs.querySelector('input[type=radio]:checked');
      return r ? Number(r.value) : null;
    }
    if (e.tipo === 'escribe') {
      const v = fs.querySelector('input.escribe').value.trim();
      return v || null;
    }
    const fichas = [...fs.querySelectorAll('.ordena-respuesta .ficha')];
    return fichas.length ? fichas.map((f) => Number(f.dataset.k)) : null;
  }

  /** { ok, aviso } */
  function evaluar(e, r) {
    if (e.tipo === 'elige' || e.tipo === 'escucha') return { ok: r === e.correcta };
    if (e.tipo === 'escribe') {
      const conT = K.normalizar(r, { tildes: true });
      const sinT = K.normalizar(r);
      if (e.respuestas.some((x) => K.normalizar(x, { tildes: true }) === conT)) return { ok: true };
      if (e.respuestas.some((x) => K.normalizar(x) === sinT)) return { ok: true, aviso: 'Ojo con las tildes y los acentos.' };
      return { ok: false };
    }
    // ordena: vale cualquier orden que dé el mismo texto (palabras repetidas)
    const frase = r.map((k) => e.palabras[k]).join(' ');
    return { ok: r.length === e.palabras.length && K.normalizar(frase, { tildes: true }) === K.normalizar(e.palabras.join(' '), { tildes: true }) };
  }

  function solucion(e) {
    if (e.tipo === 'elige' || e.tipo === 'escucha') return e.opciones[e.correcta];
    if (e.tipo === 'escribe') return e.respuestas[0];
    return e.palabras.join(' ');
  }

  function rondaNueva() {
    const est = K.estado(l);
    primeros = new Map();
    if (!K.puede()) {
      cuerpo.innerHTML = K.avisoCuenta('hacer los ejercicios y guardar tu progreso');
      return;
    }
    if (est === 'bloqueada') {
      cuerpo.innerHTML = `<p class="text-faint">Los ejercicios se abren cuando superes ${(l.requiere || []).map((r) => enlace(datos.porId.get(r))).join(' y ')}.</p>`;
      return;
    }
    const lista = l.ejercicios || [];
    cuerpo.innerHTML = `<p class="text-faint">Acierta al menos el ${K.APROBADO} % a la primera para superar la lección. Cuenta el primer intento de cada ejercicio.</p>
      ${lista.map(ejercicio).join('')}
      <div class="ronda-resultado" id="ronda-resultado" aria-live="polite"></div>`;
    V.activar(cuerpo).then((v) => {
      if (!v) cuerpo.querySelectorAll('.escucha-texto').forEach((x) => { x.hidden = false; });
    });
  }

  function terminar() {
    const lista = l.ejercicios || [];
    const bien = [...primeros.values()].filter(Boolean).length;
    const pct = Math.round((bien / lista.length) * 100);
    const nuevas = K.registrar(datos, l.id, pct);
    const ok = pct >= K.APROBADO;
    const res = document.getElementById('ronda-resultado');
    res.innerHTML = `<div class="callout ${ok ? 'callout-superada' : 'callout-bloqueada'}">
        <p><strong>${bien} de ${lista.length}</strong> a la primera (${pct} %). ${ok ? esc(C.textoSuperada) : `Necesitas un ${K.APROBADO} %: repasa y vuelve a intentarlo.`}</p>
        ${nuevas.length ? `<p>${esc(C.textoDesbloquea)} ${nuevas.map(enlace).join(' y ')}.</p>` : ''}
        <p><button class="btn btn-secundario btn-sm" type="button" data-repetir>Repetir los ejercicios</button>
        <a class="btn btn-primario btn-sm" href="${esc(K.url('index.html#mapa'))}">Volver al ${esc(C.nombreMapa)}</a></p>
      </div>`;
    document.getElementById('leccion-cab').innerHTML = cabecera();
    pintarSiguientes();
  }

  cuerpo.addEventListener('click', (ev) => {
    if (ev.target.closest('[data-repetir]')) { rondaNueva(); cuerpo.scrollIntoView({ block: 'start' }); return; }
    const fs = ev.target.closest('.ejercicio');
    if (!fs) return;
    const i = Number(fs.dataset.i);
    const e = l.ejercicios[i];
    if (ev.target.closest('[data-ver-texto]')) { fs.querySelector('.escucha-texto').hidden = false; return; }
    const ficha = ev.target.closest('.ficha');
    if (ficha && !fs.classList.contains('resuelto')) {
      const destino = ficha.parentElement.classList.contains('ordena-fichas') ? fs.querySelector('.ordena-respuesta') : fs.querySelector('.ordena-fichas');
      destino.appendChild(ficha);
      return;
    }
    if (!ev.target.closest('[data-comprobar]')) return;
    const r = leer(e, fs);
    const salida = fs.querySelector('.ej-resultado');
    if (r === null) { salida.textContent = 'Responde antes de comprobar.'; return; }
    const { ok, aviso } = evaluar(e, r);
    if (!primeros.has(i)) primeros.set(i, ok);
    fs.classList.toggle('correcto', ok);
    fs.classList.toggle('incorrecto', !ok);
    salida.textContent = ok ? `✓ Correcto.${aviso ? ` ${aviso}` : ''}` : '✗ No es correcto.';
    const exp = fs.querySelector('.ej-explicacion');
    exp.hidden = false;
    exp.innerHTML = `${ok ? '' : `<p>Respuesta correcta: <strong lang="${esc(C.lang)}">${esc(solucion(e))}</strong></p>`}${e.explicacion ? `<p>${esc(e.explicacion)}</p>` : ''}`;
    if (ok) {
      fs.classList.add('resuelto');
      fs.querySelectorAll('input').forEach((x) => { x.disabled = true; });
      fs.querySelector('[data-comprobar]').disabled = true;
    }
    if (primeros.size === l.ejercicios.length && !document.querySelector('#ronda-resultado .callout')) terminar();
  });
  cuerpo.addEventListener('keydown', (ev) => {
    if (ev.key === 'Enter' && ev.target.matches('input.escribe')) {
      ev.preventDefault();
      ev.target.closest('.ejercicio').querySelector('[data-comprobar]').click();
    }
  });

  function pintarSiguientes() {
    const prog = K.progreso();
    const sig = (datos.desbloquea.get(l.id) || []).map((x) => datos.porId.get(x));
    const req = (l.requiere || []).map((x) => datos.porId.get(x));
    const item = (x) => `<li><a href="${esc(K.urlLeccion(x.id))}">${esc(x.titulo)}</a> <span class="estado-${K.estado(x, prog)}">${{ superada: '✓ superada', disponible: 'disponible', bloqueada: '🔒 bloqueada' }[K.estado(x, prog)]}</span>
        ${(x.requiere || []).length > 1 ? `<span class="text-faint">(necesita ${x.requiere.map((r) => esc(datos.porId.get(r).titulo)).join(' + ')})</span>` : ''}</li>`;
    document.getElementById('siguientes').innerHTML = `
      ${req.length ? `<div><h2>${esc(C.textoVienesDe)}</h2><ul>${req.map(item).join('')}</ul></div>` : ''}
      ${sig.length ? `<div><h2>${esc(C.textoSiguientes)}</h2><ul>${sig.map(item).join('')}</ul></div>` : `<div><h2>${esc(C.textoSiguientes)}</h2><p>${esc(C.textoFinal)}</p></div>`}`;
  }

  // Con la cuenta Kopi, lo que llega de otro dispositivo puede desbloquear o superar esta lección.
  document.addEventListener('curso:sincronizado', () => {
    document.getElementById('leccion-cab').innerHTML = cabecera();
    pintarSiguientes();
    if (!cuerpo.querySelector('.ejercicio') && K.puede()) rondaNueva();
  });
  // Al entrar con la cuenta (o si queda pendiente de aprobación), los ejercicios aparecen o se cambia el aviso.
  if (window.KopiCuenta) window.KopiCuenta.alCambiar(() => { if (!cuerpo.querySelector('.ejercicio')) rondaNueva(); });
  rondaNueva();
  pintarSiguientes();
})();
