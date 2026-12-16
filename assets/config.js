/** Configuración de Italian Trainer para el motor común (assets/datos.js, voz.js, leccion.js, inicio.js). */
window.CURSO_CONFIG = {
  nombre: 'Italian Trainer',
  clave: 'italian-trainer',            // prefijo de localStorage
  voz: 'it-IT',                        // idioma de la voz de la Web Speech API
  lang: 'it',
  nombreIdioma: 'italiano',
  nombreIdiomaMayus: 'Italiano',
  nombreMapa: 'mapa de Italia',
  iconoLugar: '📍',
  palabraLeccion: 'Parada',
  palabraLecciones: 'ciudades',
  textoBloqueada: 'Ciudad aún sin ruta.',
  textoSuperada: '¡Superada! Puedes seguir el viaje.',
  textoDesbloquea: 'Se abren nuevas rutas hacia',
  textoVienesDe: 'Rutas que llegan aquí',
  textoSiguientes: 'Rutas que salen de aquí',
  textoFinal: '¡Has completado el viaje por Italia! Pronto habrá más ciudades.',
};

// Progreso en la cuenta Kopi (assets/cuenta.js, fichero común a todas las webs de estudio): sin cuenta se
// pueden leer las lecciones, pero no hacer los ejercicios ni guardar nada.
window.KOPI_SITIO = {
  site: window.CURSO_CONFIG.clave,     // {site} de la API (STUDY_SITES en kopi-media-admin)
  nombre: window.CURSO_CONFIG.nombre,
  claves: { progreso: `${window.CURSO_CONFIG.clave}.progreso` },
  clavesAntiguas: [`${window.CURSO_CONFIG.clave}.sincronizacion`],
  eventoSincronizado: 'curso:sincronizado',
};
