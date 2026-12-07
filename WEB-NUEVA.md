# Web nueva TERRA BEATS (7-dic-2026)
Generador: `python3 tools/construir_web.py` (edita el copy ahí). CSS `dist/web.css`, JS `dist/web.js`.
Páginas: `/`, `/plantas/`, `/plantas/romero/` (ficha de ejemplo, todo [verificar]), `/videos/`, `/gratis/`, `/sobre/`, `/tienda/`. Legal en `transparencia.html` (actualizar).

## Contraste (calculado)
| Par | Ratio | Nivel |
|---|---|---|
| Crema #F4EAD5 sobre Navy #07131F | 15.7:1 | AA |
| Dorado #F5BD64 sobre Navy #07131F | 11.0:1 | AA |
| Salvia #8FBF9F sobre Navy #07131F | 9.0:1 | AA |
| Navy #07131F sobre Dorado #F5BD64 | 11.0:1 | AA |
| Crema #F4EAD5 sobre Navy2 #0d2133 | 13.7:1 | AA |
| Dorado #F5BD64 sobre Navy2 #0d2133 | 9.6:1 | AA |
| Salvia #8FBF9F sobre Navy2 #0d2133 | 7.9:1 | AA |
Nunca dorado sobre crema.

## Captación
Formulario de 1 campo + casilla no premarcada + etiqueta oculta (web_ficha, web_jabon, web_reto, web_tienda). Doble opt-in: se activa en MailerLite (Ajustes > doble opt-in). Pon su URL en `FORM_ACTION` de `tools/construir_web.py`.
Bienvenida: asunto «Tu ficha de plantas, con fuentes». Texto (~120 palabras): saludo; enlace a la ficha; explicar Se decía/Se sabe/En casa; recordar que es divulgación, no consejo médico; invitar a responder con la planta que quieren.
Secuencia: día 2 «Cómo leemos una fuente»; día 4 «Una planta bajo la lupa» (romero); día 7 «Reto de 7 días» + palabra IDEA.

## Publicar (<30 min)
1. Revisar con vista previa: `python3 -m http.server 8000 -d dist`.
2. Crear cuenta MailerLite gratis [verificar límites vigentes], activar doble opt-in, copiar URL del formulario.
3. Pegarla en FORM_ACTION y ejecutar el generador.
4. Con OK de Antonio: PR y fusionar en main; Pages publica solo. Alta en Search Console.

## Pendientes de Antonio
- Cuenta de email (MailerLite/Brevo) y su URL de formulario.
- PDFs: ficha de plantas y receta de jabón (aún no existen).
- IDs de vídeos de YouTube (destacado, romero).
- Verificar cada [verificar] de la ficha con la monografía EMA/HMPC y enlazar fuentes.
- Legal: `transparencia.html` aún dice «sin tienda» y no tiene aviso legal ni sección de privacidad/cookies completas.
- Eslogan «Menos milagros. Más pruebas.» contiene «milagro» (palabra de la lista prohibida): ¿se mantiene como cita del concepto?
- Ilustraciones acuarela de cada planta (hoy solo hay romero-ia.jpg, recreación IA).
- Dominio: se mantiene terrabeatsstudio.com salvo decisión contraria.
- `tools/comprobar_sitio.py` no existe en el repo (solo `--comprobar` de Universo).
