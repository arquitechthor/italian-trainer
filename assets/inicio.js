/**
 * Portada (index.html): resumen del progreso, el mapa de lecciones (lo dibuja assets/mapa.js, distinto
 * en cada web: window.CursoMapa.dibujar(contenedor, datos, progreso)) y la lista de lecciones, que es
 * la alternativa accesible del mapa. Común a Italian Trainer y English Trainer.
 */
(async function () {
  const K = window.Curso;
  const C = K.C;
  const { esc } = K;
  const mapa = document.getElementById('mapa-dibujo');
  const resumen = document.getElementById('progreso-resumen');
  const lista = document.getElementById('lista-lecciones');

  let datos;
  try {
    datos = await K.cargar();
  } catch (e) {
    console.error(e);
    mapa.innerHTML = '<p class="callout">No se ha podido cargar el mapa. Prueba a recargar la página.</p>';
    return;
  }

  function pintar() {
    const prog = K.progreso();
    const est = new Map(datos.lecciones.map((l) => [l.id, K.estado(l, prog)]));
    const superadas = datos.lecciones.filter((l) => est.get(l.id) === 'superada').length;
    const disponibles = datos.lecciones.filter((l) => est.get(l.id) === 'disponible');
    const total = datos.lecciones.length;
    const pct = Math.round((superadas / total) * 100);
    const siguiente = disponibles[0];
    resumen.innerHTML = `
      <div class="resumen-cifras"><strong>${superadas}</strong> de ${total} ${esc(C.palabraLecciones)} superadas</div>
      <div class="barra" role="progressbar" aria-label="Lecciones superadas" aria-valuemin="0" aria-valuemax="${total}" aria-valuenow="${superadas}"><span style="width:${pct}%"></span></div>
      <div class="resumen-acciones">
        ${siguiente ? `<a class="btn btn-primario" href="${esc(K.urlLeccion(siguiente.id))}">${superadas ? 'Continuar' : 'Empezar'}: ${esc(siguiente.titulo)} →</a>` : `<p>${esc(C.textoFinal)}</p>`}
        ${superadas && K.puede() ? '<button class="btn btn-secundario btn-sm" type="button" id="reiniciar">Empezar de cero</button>' : ''}
      </div>`;
    window.CursoMapa.dibujar(mapa, datos, prog);
    lista.innerHTML = datos.lecciones.map((l, i) => {
      const e = est.get(l.id);
      const req = (l.requiere || []).map((r) => datos.porId.get(r).titulo);
      return `<li class="lista-${e}">
          <a href="${esc(K.urlLeccion(l.id))}"><span class="lista-num">${i + 1}</span> ${esc(l.titulo)}</a>
          ${l.lugar ? `<span class="lista-lugar">${esc(C.iconoLugar)} ${esc(l.lugar)}</span>` : ''}
          <span class="lista-estado">${{ superada: '✓ Superada', disponible: 'Disponible', bloqueada: '🔒 Bloqueada' }[e]}</span>
          ${req.length ? `<span class="lista-req">Requiere: ${req.map(esc).join(' + ')}</span>` : ''}
        </li>`;
    }).join('');
  }

  resumen.addEventListener('click', (e) => {
    const b = e.target.closest('#reiniciar');
    if (!b) return;
    if (b.dataset.confirmar) {
      K.reiniciar();
      pintar();
      return;
    }
    b.dataset.confirmar = '1';
    b.textContent = '¿Seguro? Pulsa otra vez para borrar tu progreso';
  });

  document.addEventListener('curso:sincronizado', pintar);
  if (window.KopiCuenta) window.KopiCuenta.alCambiar(pintar);
  pintar();
})();
