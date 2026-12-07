# Registro de cambios · TERRA BEATS Web

## 2026-12-07 · Antigravity
- Descomprimido `WEB_TEXTO-2026-12-07.zip` encima de la copia del repositorio `terra-beats-web-git` respetando las rutas (`tools/construir_web.py`, `tools/sitio.json`, `tools/publicar_universo.py`, `WEB-NUEVA.md`, `dist/web.css`, `dist/web.js`, `dist/sw.js`, páginas de `dist/` y `dist/sitemap.xml`).
- Leído `WEB-NUEVA.md`.
- Regenerado el sitio y comprobado sin errores mediante:
  - `python3 tools/construir_web.py` (`OK`)
  - `python3 tools/publicar_universo.py` (`6 guías, índice, feed RSS y sitemap`)
  - `python3 tools/publicar_universo.py --comprobar` (`Todo al día.`)
- Sin `git push` ni publicación.
- Cambiado el eslogan en `tools/construir_web.py` a «Lo natural, con pruebas. Menos promesas vacías. Más pruebas.» para eliminar la palabra «milagros».
- Adaptado `form()` en `tools/construir_web.py` para mostrar el acceso directo por Instagram (`@terrabeats.studio` / ManyChat) con la palabra clave correspondiente mientras `FORM_ACTION` siga pendiente.
- Actualizada `dist/transparencia.html` para reflejar las guías gratuitas, la lista de espera de la tienda (`/tienda/`) y la privacidad RGPD de suscripciones.
- Regenerado y verificado sin errores (`construir_web.py`, `publicar_universo.py` y `--comprobar`).
