/**
 * Datos y progreso del curso (window.Curso). Común a Italian Trainer y English Trainer (los repos son
 * independientes: copia, no enlace). La configuración de cada web está en assets/config.js
 * (window.CURSO_CONFIG): clave de almacenamiento, idioma de la voz, nombres.
 *
 * Lecciones: data/lecciones.json → { lecciones: [{ id, titulo, requiere: [ids], ... }] }.
 * Una lección está DISPONIBLE cuando se han superado todas las de "requiere" (si dos lecciones
 * desbloquean una, hay que superar las dos). Se SUPERA acertando al menos el 80 % de sus ejercicios.
 * Progreso en la cuenta Kopi (assets/cuenta.js, común a las webs de estudio): "<clave>.progreso" =
 * { "<id>": { superada: "AAAA-MM-DD", mejor: 0–100 } }. Sin sesión aprobada no se puede evaluar ni guardar.
 * Lo que llega de otro dispositivo lanza "curso:sincronizado" (la portada y la lección se repintan). Las
 * preferencias (velocidad de la voz) siguen en localStorage, siempre en try/catch.
 */
(function () {
  const C = window.CURSO_CONFIG;
  const RAIZ = new URL('../', document.currentScript.src);
  const APROBADO = 80;
  let cache = null;

  const url = (ruta) => new URL(ruta, RAIZ).href;

  async function json(ruta) {
    const res = await fetch(url(ruta), { cache: 'no-cache' });
    if (!res.ok) throw new Error(`${ruta}: HTTP ${res.status}`);
    return res.json();
  }

  const cuenta = () => window.KopiCuenta;
  const DE_LA_CUENTA = new Set(Object.values(window.KOPI_SITIO.claves));

  function cargar() {
    if (!cache) {
      // Se espera también al progreso de la cuenta Kopi: después de cargar(), progreso() ya lo tiene.
      const listo = cuenta() ? cuenta().listo.catch(() => null) : Promise.resolve();
      cache = Promise.all([json('data/lecciones.json'), listo]).then(([d]) => {
        const porId = new Map(d.lecciones.map((l) => [l.id, l]));
        const desbloquea = new Map(d.lecciones.map((l) => [l.id, []]));
        for (const l of d.lecciones) for (const r of l.requiere || []) desbloquea.get(r).push(l.id);
        return { ...d, porId, desbloquea };
      });
    }
    return cache;
  }

  const clave = (nombre) => `${C.clave}.${nombre}`;

  function leer(nombre, porDefecto = {}) {
    if (DE_LA_CUENTA.has(clave(nombre))) {
      const v = cuenta() ? cuenta().leer(clave(nombre)) : null;
      return v ? JSON.parse(JSON.stringify(v)) : porDefecto;
    }
    try {
      const v = JSON.parse(localStorage.getItem(clave(nombre)) || 'null');
      return v ?? porDefecto;
    } catch {
      return porDefecto;
    }
  }

  function guardar(nombre, valor) {
    if (DE_LA_CUENTA.has(clave(nombre))) return Boolean(cuenta() && cuenta().escribir(clave(nombre), valor));
    try {
      localStorage.setItem(clave(nombre), JSON.stringify(valor));
      return true;
    } catch {
      return false;
    }
  }

  function hoy() {
    const d = new Date();
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  }

  function formatoFecha(iso) {
    const [a, m, d] = String(iso).split('-');
    return `${d}/${m}/${a}`;
  }

  const progreso = () => leer('progreso');

  /** "superada" | "disponible" | "bloqueada" */
  function estado(l, prog = progreso()) {
    if (prog[l.id] && prog[l.id].superada) return 'superada';
    return (l.requiere || []).every((r) => prog[r] && prog[r].superada) ? 'disponible' : 'bloqueada';
  }

  /** Guarda el resultado de una ronda de ejercicios; devuelve las lecciones que acaba de desbloquear. */
  function registrar(datos, id, pct) {
    const prog = progreso();
    const antes = new Set(datos.lecciones.filter((l) => estado(l, prog) !== 'bloqueada').map((l) => l.id));
    const e = prog[id] || {};
    e.mejor = Math.max(e.mejor || 0, pct);
    if (pct >= APROBADO && !e.superada) e.superada = hoy();
    prog[id] = e;
    guardar('progreso', prog);
    return datos.lecciones.filter((l) => !antes.has(l.id) && estado(l, prog) !== 'bloqueada');
  }

  function reiniciar() {
    guardar('progreso', {});
  }

  function esc(texto) {
    return String(texto ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }

  /** Sin tildes, minúsculas, sin signos y con los espacios normalizados: para comparar respuestas escritas. */
  function normalizar(texto, { tildes = false } = {}) {
    let t = String(texto || '').toLowerCase().replace(/[’`´]/g, "'");
    if (!tildes) t = t.normalize('NFD').replace(/[̀-ͯ]/g, '');
    return t.replace(/[¿?¡!.,;:"«»()]/g, ' ').replace(/\s+/g, ' ').trim();
  }

  const urlLeccion = (id) => url(`leccion.html?id=${encodeURIComponent(id)}`);

  /** Se puede evaluar y guardar progreso: sesión Kopi aprobada y progreso cargado. */
  const puede = () => Boolean(cuenta() && cuenta().puede());
  const avisoCuenta = (que) => (cuenta() ? cuenta().aviso(que) : '');

  window.Curso = { puede, avisoCuenta, C, APROBADO, url, json, cargar, leer, guardar, progreso, estado, registrar, reiniciar, esc, normalizar, hoy, formatoFecha, urlLeccion };
})();
