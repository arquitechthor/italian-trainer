# Italian Trainer

Curso de **italiano** para hispanohablantes, gratuito y sin cuenta, en forma de un viaje por Italia: cada ciudad es una lección y cada ruta un requisito. Mapa con estilo antiguo y los colores terrosos del Coliseo.

**Web:** https://arquitechthor.github.io/italian-trainer/

- Cada lección trae vocabulario con pronunciación (la voz de tu navegador), explicaciones pensadas para
  hispanohablantes, frases útiles, una curiosidad y ejercicios de cuatro tipos: elegir, escribir, ordenar palabras
  y escuchar.
- Se supera acertando el 80 % a la primera. Una lección se desbloquea cuando superas **todas** las que requiere: a
  veces son dos.
- El progreso se guarda en tu navegador (`localStorage`) y, si quieres, también en tu cuenta Kopi para tenerlo en cualquier
  dispositivo (la misma que en AWS Trainer, Tech Trainer y AI Trainer). Sin cookies, sin analítica y sin recursos de terceros.

## Desarrollo

HTML, CSS y JavaScript sin compilar ni dependencias. Las lecciones se escriben en `scripts/lecciones_it.py`, que genera y
valida `data/lecciones.json`:

```bash
python scripts/lecciones_it.py        # tras editar las lecciones
python -m http.server 8765        # y abre http://localhost:8765
```

## Licencia

**[Creative Commons Atribución-CompartirIgual 4.0 Internacional (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/deed.es)**.
Ver [`LICENSE`](LICENSE). El logotipo queda fuera de la licencia.
