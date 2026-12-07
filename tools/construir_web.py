#!/usr/bin/env python3
"""Genera las páginas nuevas de TERRA BEATS (inicio, plantas, ficha, vídeos, gratis, sobre, tienda).
Uso: python3 tools/construir_web.py   (solo biblioteca estándar)
Edita aquí el copy y vuelve a ejecutar. Universo se genera aparte (publicar_universo.py)."""
import pathlib, json

DIST = pathlib.Path(__file__).resolve().parent.parent / "dist"
BASE = "https://terrabeatsstudio.com"
YT = "https://www.youtube.com/channel/UCzatnJKJq3KuVGhTSa4xmCQ"
IG = "https://www.instagram.com/terrabeats.studio/"
V = "20261207-1"
FORM_ACTION = "https://[PENDIENTE-URL-FORMULARIO-MAILERLITE]"  # ver WEB-NUEVA.md

HEAD_GA = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
 "(function(){var c=null;try{c=localStorage.getItem('terra_consent_v1');}catch(e){}"
 "gtag('consent','default',{'analytics_storage':c==='granted'?'granted':'denied','ad_storage':'denied',"
 "'ad_user_data':'denied','ad_personalization':'denied'});})();</script>"
 "<script async src=\"https://www.googletagmanager.com/gtag/js?id=G-6LKQTT1BGC\"></script>"
 "<script>gtag('js',new Date());gtag('config','G-6LKQTT1BGC');</script>")

NAV = [("/plantas/", "Plantas"), ("/videos/", "Vídeos"), ("/gratis/", "Gratis"),
       ("/sobre/", "Sobre nosotros"), ("/tienda/", "Tienda")]

def esc(s): return s.replace("&", "&amp;").replace('"', "&quot;")

def form(origen, boton, texto_extra=""):
    if "[PENDIENTE" in FORM_ACTION:
        kw_map = {
            "web_jabon": "JABÓN",
            "web_reto": "RETO",
            "web_tienda": "TIENDA",
            "web_ficha": "FICHA",
        }
        kw = kw_map.get(origen, "IDEA")
        return f'''<div class="lead" data-origen="{origen}">
<h3 class="lead-t">{texto_extra}</h3>
<p>Estamos conectando el envío automático por correo. Mientras tanto, puedes pedirnos esta guía directamente por mensaje privado en Instagram escribiendo la palabra <strong>{kw}</strong>.</p>
<p class="cta-row"><a class="btn" href="{IG}" rel="noopener" target="_blank">Pedir por Instagram ({kw})</a></p>
<p class="small">Respuesta automática por mensaje privado en @terrabeats.studio. Consulta también nuestra <a href="/transparencia.html#analitica">política de privacidad</a>.</p></div>'''
    return f'''<form class="lead" method="post" action="{FORM_ACTION}" data-origen="{origen}" novalidate>
<h3 class="lead-t">{texto_extra}</h3>
<label for="em-{origen}">Tu correo electrónico</label>
<input id="em-{origen}" name="email" type="email" autocomplete="email" required placeholder="tucorreo@ejemplo.com">
<input type="hidden" name="etiqueta" value="{origen}">
<label class="chk"><input type="checkbox" name="consentimiento" required> Acepto recibir correos de TERRA BEATS y la <a href="/transparencia.html#analitica">política de privacidad</a>. Puedo darme de baja cuando quiera.</label>
<button class="btn" type="submit">{boton}</button>
<p class="small">Te enviaremos un correo para confirmar tu suscripción (doble confirmación). Responsable: TERRA BEATS Studio. Finalidad: enviarte lo que pides y novedades. Puedes ejercer tus derechos RGPD escribiéndonos.</p>
<p class="msg" role="status" aria-live="polite"></p></form>'''

def page(path, title, desc, h1, body, kw="", schema=None, og_img="/assets/brand/terra_beats_youtube_claro_16x9.png", hero=False):
    assert len(title) <= 60 and len(desc) <= 155, (path, len(title), len(desc))
    url = BASE + path
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{cur if h == path else ""}>{t}</a>' for h, t in NAV)
    crumbs = [("Inicio", "/")]
    parts = [p for p in path.strip("/").split("/") if p]
    ld = [{"@context": "https://schema.org", "@type": "Organization", "name": "TERRA BEATS", "url": BASE + "/",
           "logo": BASE + "/assets/brand/terra_beats_youtube_claro.png", "sameAs": [YT, IG]}]
    if schema: ld += schema
    ld_s = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">{HEAD_GA}
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}"><meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:locale" content="es_ES"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{og_img}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#07131F"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="/assets/brand/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest">
<link rel="preload" href="/assets/brand/Montserrat-600.ttf" as="font" type="font/ttf" crossorigin><link rel="stylesheet" href="/web.css?v={V}">{ld_s}</head>
<body><a class="skip" href="#main">Saltar al contenido</a>
<header class="top"><a class="logo-h" href="/" aria-label="TERRA BEATS, inicio"><img src="/assets/brand/terra_beats_youtube_claro.png" width="1024" height="320" alt="TERRA BEATS"></a><nav aria-label="Principal">{nav}</nav></header>
<main id="main">{body}</main>
<footer class="foot"><div class="wrap"><a href="/" aria-label="TERRA BEATS, inicio"><img class="logo-f" src="/assets/brand/terra_beats_youtube_claro.png" width="1024" height="320" alt="TERRA BEATS" loading="lazy"></a>
<p class="ia">Ilustraciones y voces generadas con IA; guion revisado y con fuentes. <a href="/sobre/#como-trabajamos">Cómo trabajamos</a>.</p>
<p class="small">La información de este sitio es divulgativa y no sustituye el consejo de un profesional sanitario. Si estás embarazada, tomas medicación o tienes una enfermedad, consúltalo antes de usar cualquier planta.</p>
<nav aria-label="Pie"><a href="/transparencia.html">Aviso legal y privacidad</a><a href="/transparencia.html#analitica">Cookies</a><a href="/faq.html">Preguntas frecuentes</a><a href="/universo/">Universo TERRA</a><a href="{YT}" rel="noopener" target="_blank">YouTube</a><a href="{IG}" rel="noopener" target="_blank">Instagram</a></nav>
<p class="small">© 2026 TERRA BEATS Studio</p></div></footer>
<script src="/web.js?v={V}" defer></script><script src="/consent.js" defer></script></body></html>'''

def write(path, html):
    f = DIST / path.strip("/") / "index.html" if path != "/" else DIST / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8")

def bc(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}

PLANTAS = [  # slug, nombre, uso, resumen, publicada
    ("romero", "Romero", "cocina", "Ácido rosmarínico, tradición culinaria y qué se ha estudiado.", True),
    ("tomillo", "Tomillo", "infusion", "Timol y uso tradicional en infusión.", False),
    ("hierbabuena", "Hierbabuena", "infusion", "Mentol y digestión: qué hay detrás.", False),
    ("jengibre", "Jengibre", "cocina", "Gingerol y náuseas: lo que dice la evidencia.", False),
    ("curcuma", "Cúrcuma", "cocina", "Curcumina y absorción: matices importantes.", False),
    ("aloe-vera", "Aloe vera", "piel", "Gel de la hoja: usos externos y precauciones.", False),
]

# ---------------- INICIO ----------------
home = f'''<section class="hero"><div class="wrap">
<img class="logo-hero" src="/assets/brand/terra_beats_youtube_claro.png" width="1024" height="320" alt="TERRA BEATS" fetchpriority="high">
<h1>Plantas y alimentos naturales, explicados con pruebas</h1>
<p class="lead-p">Lo natural, con pruebas. Menos promesas vacías. Más pruebas.</p>
<p class="cta-row"><a class="btn" href="/gratis/">Descarga la ficha gratis</a> <a class="btn btn-o" href="/videos/">Ver vídeos</a></p>
</div></section>
<section class="sec"><div class="wrap"><h2>¿En quién te fías?</h2>
<div class="two"><div class="card"><h3>Los que prometen</h3><p>«Esta planta lo arregla todo.» Suena bien, pero casi nunca trae una fuente.</p></div>
<div class="card"><h3>Los que desmienten</h3><p>«Todo es mentira.» Tampoco ayuda: muchas plantas tienen compuestos reales y estudios.</p></div></div>
<p>Aquí hay otra opción: mirar qué se decía, qué se sabe hoy y cómo usarlo en casa con cuidado.</p></div></section>
<section class="sec alt"><div class="wrap"><h2>Cómo lo hacemos: Se decía, se sabe, en casa</h2>
<div class="three"><div class="card"><h3>Se decía</h3><p>La tradición y la historia de uso, contadas sin adornos.</p></div>
<div class="card"><h3>Se sabe</h3><p>Compuestos y estudios, con el nivel de evidencia: alto, medio, bajo o sin datos.</p></div>
<div class="card"><h3>En casa</h3><p>Preparaciones sencillas paso a paso y un bloque de precauciones siempre visible.</p></div></div></div></section>
<section class="sec"><div class="wrap"><h2>Tres territorios</h2>
<div class="three"><div class="card"><h3>Bajo la lupa</h3><p>Compuestos y evidencia de cada planta.</p></div>
<div class="card"><h3>De dónde viene</h3><p>Tradición e historia de uso.</p></div>
<div class="card"><h3>En tu cocina</h3><p>Preparaciones con plantas y sus precauciones.</p></div></div></div></section>
<section class="sec alt"><div class="wrap"><h2>Últimas fichas</h2>
<ul class="grid"><li class="card"><h3><a href="/plantas/romero/">Para qué sirve el romero</a></h3><p>Ácido rosmarínico, tradición y evidencia. Ficha de ejemplo en revisión.</p></li></ul>
<p><a href="/plantas/">Ver todas las plantas</a></p></div></section>
<section class="sec"><div class="wrap"><h2>Vídeo destacado</h2>
<div class="video" data-yt="[ID-VIDEO-YOUTUBE]"><p>[VÍDEO DESTACADO: pega aquí el ID de YouTube en <code>data-yt</code>; se carga solo al pulsar.]</p><a class="btn btn-o" href="{YT}" rel="noopener" target="_blank">Ver el canal en YouTube</a></div></div></section>
<section class="sec alt"><div class="wrap"><h2>Lo que dicen quienes nos siguen</h2><p>[PRUEBA SOCIAL: pendiente de datos reales. No se muestran testimonios ni cifras inventados.]</p></div></section>
<section class="sec"><div class="wrap narrow"><h2>Recibe la ficha de plantas gratis</h2>
{form("web_ficha", "Quiero la ficha", "Ficha de plantas en PDF")}</div></section>
<section class="sec alt"><div class="wrap"><h2>Transparencia sobre la IA</h2><p>Ilustraciones y voces generadas con IA; guion revisado y con fuentes. Cada ficha enseña de dónde sale lo que cuenta. <a href="/sobre/#como-trabajamos">Así trabajamos</a>.</p></div></section>'''
write("/", page("/", "TERRA BEATS: plantas y alimentos naturales con pruebas",
    "Fichas de plantas con compuestos, tradición, evidencia y precauciones. Lo natural, con pruebas. Descarga la ficha gratis.",
    "", home, schema=[{"@context": "https://schema.org", "@type": "WebSite", "name": "TERRA BEATS", "url": BASE + "/", "inLanguage": "es"}]))

# ---------------- PLANTAS ----------------
cards = "".join(
    f'<li class="card" data-uso="{u}" data-nombre="{n.lower()}"><h3>' +
    (f'<a href="/plantas/{s}/">{n}</a>' if ok else f'{n} <span class="tag">Próximamente</span>') +
    f'</h3><p>{r}</p></li>' for s, n, u, r, ok in PLANTAS)
plantas = f'''<section class="sec"><div class="wrap"><h1>Plantas medicinales: fichas con pruebas</h1>
<p class="lead-p">Cada ficha responde a «¿para qué sirve?» en pocas líneas y enseña las fuentes. Filtra por planta o por uso.</p>
<div class="filtros"><label for="f-q">Buscar planta</label><input id="f-q" type="search" placeholder="Romero, tomillo…">
<label for="f-u">Uso</label><select id="f-u"><option value="">Todos</option><option value="cocina">Cocina</option><option value="infusion">Infusión</option><option value="piel">Piel (uso externo)</option></select></div>
<ul class="grid" id="lista">{cards}</ul>
<p class="small">Fichas nuevas cada semana. ¿Quieres proponer una planta? Escribe IDEA por Instagram.</p></div></section>'''
write("/plantas/", page("/plantas/", "Plantas medicinales con pruebas | TERRA BEATS",
    "Índice de fichas de plantas: romero, tomillo, jengibre y más. Compuestos, evidencia, uso en casa y precauciones.",
    "", plantas, schema=[bc([("Inicio", "/"), ("Plantas", "/plantas/")])]))

# ---------------- FICHA ROMERO ----------------
V_ = "<span class=\"ver\">[verificar en monografía EMA/HMPC]</span>"
faq_r = [("¿Para qué sirve el romero?", "Tradicionalmente se usa como condimento y en infusión para la digestión. Su uso medicinal tradicional está recogido por la EMA/HMPC, pero conviene confirmar indicaciones concretas en la monografía. [verificar]"),
 ("¿Se puede tomar romero todos los días?", "En cocina, en cantidades normales, es habitual. Como infusión o extracto no hay una pauta única: consulta con un profesional si piensas hacerlo a diario. [verificar]"),
 ("¿Quién debe evitar el romero medicinal?", "Embarazo, lactancia, epilepsia y medicación anticoagulante son casos que suelen pedir cautela. Confirma cada caso con un profesional. [verificar]"),
 ("¿El aceite de romero hace crecer el pelo?", "Hay estudios pequeños, pero la evidencia es limitada. No lo presentamos como resultado seguro. [verificar]")]
ficha = f'''<article class="sec"><div class="wrap narrow">
<nav class="bc" aria-label="Migas de pan"><a href="/">Inicio</a> › <a href="/plantas/">Plantas</a> › Romero</nav>
<h1>Para qué sirve el romero: qué se sabe y cómo usarlo</h1>
<p class="small">Última revisión: [FECHA] · Borrador de ejemplo: todas las afirmaciones llevan [verificar] hasta contrastarlas con la monografía EMA/HMPC.</p>
<figure class="fig"><img src="/universo/romero-ia.jpg" width="1200" height="800" alt="Planta de romero en maceta bajo el sol mediterráneo" loading="lazy"><figcaption>Recreación visual con IA</figcaption></figure>
<section class="resp"><h2>Respuesta rápida</h2><p>El romero es una planta aromática muy usada en cocina. Contiene ácido rosmarínico y aceites esenciales, y se ha estudiado por su actividad antioxidante en laboratorio. En personas, la evidencia es limitada, salvo su uso tradicional en infusión. {V_}</p></section>
<section><h2>Se decía</h2><p>Se ha usado desde hace siglos como condimento y en infusiones tradicionales, y como aroma en el hogar. Su fama de «estimular la memoria» viene de tradiciones antiguas, no de pruebas. {V_}</p></section>
<section><h2>Se sabe</h2>
<table><caption>Compuestos y nivel de evidencia</caption><thead><tr><th scope="col">Compuesto o afirmación</th><th scope="col">Evidencia</th></tr></thead><tbody>
<tr><td>Ácido rosmarínico: antioxidante in vitro {V_}</td><td>Bajo (laboratorio)</td></tr>
<tr><td>Uso tradicional en infusión para la digestión {V_}</td><td>Uso tradicional reconocido</td></tr>
<tr><td>Efecto sobre la memoria o el pelo {V_}</td><td>Sin datos suficientes</td></tr></tbody></table>
<p>Esto no está demostrado en personas, y lo decimos.</p></section>
<section><h2>En casa: infusión de romero</h2><ol><li>Pon una cucharadita de hojas secas (o una ramita fresca) en una taza.</li><li>Añade agua recién hervida y tapa.</li><li>Deja reposar unos 5 minutos y cuela.</li><li>Tómala sin endulzar; una taza ocasional, sin hacerla hábito. {V_}</li></ol></section>
<section class="prec"><h2>Precauciones</h2><ul><li>Embarazo y lactancia: evita dosis medicinales. {V_}</li><li>Epilepsia o medicación anticoagulante: consulta antes. {V_}</li><li>El aceite esencial no se ingiere ni se aplica puro sobre la piel. {V_}</li></ul>
<p><strong>Aviso:</strong> contenido divulgativo; no sustituye el consejo médico.</p></section>
<section><h2>Fuentes</h2><ul><li>EMA/HMPC: monografía de <em>Rosmarini folium</em>. [enlace y fecha de consulta pendientes]</li><li>[Estudio revisado 1: enlace y fecha]</li><li>[Estudio revisado 2: enlace y fecha]</li></ul></section>
<section><h2>Vídeo del Reel</h2><div class="video" data-yt="[ID-VIDEO-ROMERO]"><p>[VÍDEO: pendiente del ID de YouTube.]</p></div></section>
<section class="cta"><h2>Lleva la ficha contigo</h2>{form("web_ficha", "Descargar la ficha de romero", "Ficha de plantas en PDF")}</section>
<section><h2>Preguntas frecuentes</h2>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq_r)}</section>
</div></article>'''
fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_r]}
art = {"@context": "https://schema.org", "@type": "Article", "headline": "Para qué sirve el romero: qué se sabe y cómo usarlo",
       "inLanguage": "es", "author": {"@type": "Organization", "name": "TERRA BEATS"}, "image": BASE + "/universo/romero-ia.jpg",
       "mainEntityOfPage": BASE + "/plantas/romero/"}
write("/plantas/romero/", page("/plantas/romero/", "Para qué sirve el romero: qué se sabe | TERRA BEATS",
    "Qué contiene el romero, qué se decía, qué se sabe con nivel de evidencia, cómo usarlo en casa y sus precauciones.",
    "", ficha, schema=[art, fq, bc([("Inicio", "/"), ("Plantas", "/plantas/"), ("Romero", "/plantas/romero/")])]))

# ---------------- VÍDEOS ----------------
videos = f'''<section class="sec"><div class="wrap"><h1>Vídeos sobre plantas, con fuentes</h1>
<p class="lead-p">Reels, Shorts y vídeos largos por territorio. Cada uno enseña de dónde sale lo que cuenta.</p>
<div class="three"><div class="card"><h2>Bajo la lupa</h2><p>Compuestos y evidencia.</p></div><div class="card"><h2>De dónde viene</h2><p>Tradición e historia de uso.</p></div><div class="card"><h2>En tu cocina</h2><p>Preparaciones y precauciones.</p></div></div>
<p>[LISTA DE VÍDEOS: pendiente de IDs de YouTube; cada uno con su propia ficha enlazada.]</p>
<p class="cta-row"><a class="btn" href="{YT}" rel="noopener" target="_blank">Ver en YouTube</a> <a class="btn btn-o" href="{IG}" rel="noopener" target="_blank">Ver en Instagram</a></p></div></section>'''
write("/videos/", page("/videos/", "Vídeos de plantas y remedios naturales | TERRA BEATS",
    "Vídeos y Reels sobre plantas medicinales: compuestos, tradición y usos en casa, con las fuentes a la vista.",
    "", videos, schema=[bc([("Inicio", "/"), ("Vídeos", "/videos/")])]))

# ---------------- GRATIS ----------------
gratis = f'''<section class="sec"><div class="wrap narrow"><h1>Descargas gratis: fichas de plantas y jabón casero</h1>
<p class="lead-p">Dos recursos sin coste. Te pedimos solo el correo para enviártelos.</p>
<h2 id="ficha">Ficha de plantas en PDF</h2><p>Un resumen de cada planta con compuestos, nivel de evidencia y precauciones.</p>{form("web_ficha", "Quiero la ficha", "Ficha de plantas en PDF")}
<h2 id="jabon">Receta de jabón casero</h2><p>Paso a paso y con medidas de seguridad. Si vienes de Instagram, escribe JABÓN en el mensaje. [PDF pendiente]</p>{form("web_jabon", "Quiero la receta", "Receta de jabón casero")}
<h2 id="reto">Reto de 7 días</h2><p>Una planta al día, una prueba al día. Escribe RETO en Instagram o apúntate aquí.</p>{form("web_reto", "Apuntarme al reto", "Reto de 7 días")}</div></section>'''
write("/gratis/", page("/gratis/", "Descargas gratis: ficha de plantas y jabón casero",
    "Descarga gratis la ficha de plantas en PDF y la receta de jabón casero. Apúntate también al reto de 7 días.",
    "", gratis, schema=[bc([("Inicio", "/"), ("Gratis", "/gratis/")])]))

# ---------------- SOBRE ----------------
sobre = f'''<section class="sec"><div class="wrap narrow"><h1>Sobre TERRA BEATS: lo natural, con pruebas</h1>
<p>Divulgamos las propiedades de plantas y alimentos naturales: qué se decía, qué compuestos tienen, qué sabe hoy la ciencia y cómo usarlos en casa con cuidado.</p>
<h2>Propósito</h2><p>Ayudar a quien siente curiosidad por lo natural a entender qué tiene cada planta y en qué fiarse.</p>
<h2 id="como-trabajamos">Cómo trabajamos</h2><ul><li>Cada ficha tiene fuente visible y fecha.</li><li>Tradición y ciencia, del mismo lado: Se decía, Se sabe, En casa.</li><li>Indicamos el nivel de evidencia: alto, medio, bajo o sin datos.</li><li>Cada ficha incluye precauciones.</li></ul>
<h2>Declaración de IA</h2><p>Ilustraciones y voces generadas con IA; guion revisado y con fuentes. No usamos cámara ni caras reales. Lo decimos siempre.</p>
<h2>Lo que no hacemos</h2><ul><li>No sustituimos el consejo médico.</li><li>No prometemos resultados.</li><li>No publicamos una afirmación de salud sin fuente.</li></ul>
<p><a href="/gratis/">Descarga la ficha gratis</a></p></div></section>'''
write("/sobre/", page("/sobre/", "Sobre TERRA BEATS y cómo trabajamos",
    "Quiénes somos, cómo elegimos las fuentes, qué hacemos con la IA y qué no hacemos. Lo natural, con pruebas.",
    "", sobre, schema=[bc([("Inicio", "/"), ("Sobre", "/sobre/")])]))

# ---------------- TIENDA ----------------
tienda = f'''<section class="sec"><div class="wrap narrow"><h1>Tienda: lista de espera de productos naturales</h1>
<p class="lead-p">Próximamente, productos naturales seleccionados. Aún no hay productos ni precios.</p>
<p>Apúntate y te avisamos cuando haya novedades.</p>{form("web_tienda", "Apuntarme a la lista", "Lista de espera")}</div></section>'''
write("/tienda/", page("/tienda/", "Tienda: lista de espera | TERRA BEATS",
    "Próximamente productos naturales seleccionados. Apúntate a la lista de espera de TERRA BEATS.",
    "", tienda, schema=[bc([("Inicio", "/"), ("Tienda", "/tienda/")])]))
print("OK")
