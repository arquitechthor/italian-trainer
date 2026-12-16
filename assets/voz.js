/**
 * Pronunciación con la voz del navegador (Web Speech API, window.CursoVoz): sin librerías ni peticiones
 * propias. Busca una voz del idioma del curso (CURSO_CONFIG.voz, p. ej. "it-IT"); si no hay ninguna,
 * los botones 🔊 se ocultan y los ejercicios de escuchar enseñan el texto.
 * La velocidad elegida se guarda en "<clave>.voz" (preferencia del dispositivo).
 */
(function () {
  const C = window.CURSO_CONFIG;
  const sintesis = 'speechSynthesis' in window ? window.speechSynthesis : null;
  let voz = null;
  let listo = null;

  function elegir() {
    const voces = sintesis ? sintesis.getVoices() : [];
    const idioma = C.voz.toLowerCase();
    const base = idioma.split('-')[0];
    const delIdioma = voces.filter((v) => v.lang && v.lang.toLowerCase().replace('_', '-').startsWith(base));
    voz = delIdioma.find((v) => v.lang.toLowerCase().replace('_', '-') === idioma && v.localService)
      || delIdioma.find((v) => v.lang.toLowerCase().replace('_', '-') === idioma)
      || delIdioma[0] || null;
    return voz;
  }

  /** Promesa que se resuelve con la voz (o null) cuando el navegador ha cargado sus voces. */
  function preparar() {
    if (!listo) {
      listo = new Promise((resolver) => {
        if (!sintesis) { resolver(null); return; }
        if (sintesis.getVoices().length) { resolver(elegir()); return; }
        const fin = () => resolver(elegir());
        sintesis.addEventListener('voiceschanged', fin, { once: true });
        setTimeout(fin, 1500);
      });
    }
    return listo;
  }

  function velocidad() {
    try {
      return Number(JSON.parse(localStorage.getItem(`${C.clave}.voz`) || '{}').velocidad) || 0.9;
    } catch {
      return 0.9;
    }
  }

  function decir(texto, { lento = false } = {}) {
    if (!sintesis || !voz) return false;
    sintesis.cancel();
    const u = new SpeechSynthesisUtterance(texto);
    u.voice = voz;
    u.lang = voz.lang;
    u.rate = lento ? 0.65 : velocidad();
    sintesis.speak(u);
    return true;
  }

  /** Activa los botones [data-decir="texto"] de un contenedor (o los oculta si no hay voz). */
  async function activar(raiz = document) {
    const v = await preparar();
    raiz.querySelectorAll('[data-decir]').forEach((b) => {
      if (!v) { b.hidden = true; return; }
      if (b.dataset.vozActiva) return;
      b.dataset.vozActiva = '1';
      b.addEventListener('click', () => decir(b.dataset.decir, { lento: b.hasAttribute('data-lento') }));
    });
    return v;
  }

  /** Botón 🔊 para un texto. */
  function boton(texto, etiqueta = 'Escuchar') {
    const e = window.Curso.esc;
    return `<button class="btn-voz" type="button" data-decir="${e(texto)}" aria-label="${e(etiqueta)}: ${e(texto)}" title="${e(etiqueta)}">🔊</button>`;
  }

  window.CursoVoz = { preparar, decir, activar, boton, hayVoz: () => Boolean(voz) };
})();
