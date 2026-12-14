"""Web de Estudio Foco Digital v1 (plan aprobado por Frank el 14/12/2026).

Uso único: aplica el plan sobre las páginas existentes. Los precios del Catálogo v7.0
quedan marcados como "[por confirmar ...]" hasta que Frank los apruebe.
"""
import json, re, pathlib, shutil
from bs4 import BeautifulSoup

R = pathlib.Path(__file__).resolve().parent.parent / 'site'
D = 'https://estudiofocodigital.com'
V = '20261214'
WA = 'https://wa.me/525618765291'
PENDIENTE = '<span class="pendiente">[Precio desde: por confirmar con el catálogo v7.0]</span>'
AGENDA = '/diagnostico-gratuito/#agendar'

# ---------------------------------------------------------------- piezas comunes
HEADER = f'''<header class="site-header"><div class="header-inner">
<a aria-label="Estudio Foco Digital, inicio" class="brand brand-text" href="/"><span class="brand-small">Estudio</span><span class="brand-name">Foco Digital</span></a>
<button aria-controls="main-nav" aria-expanded="false" class="menu-toggle">Menú</button>
<nav aria-label="Navegación principal" id="main-nav">
<a href="/servicios/">Servicios</a>
<a href="/blog/">Guías</a>
<a href="/sobre-foco-digital/">Sobre el estudio</a>
<a href="/contacto/">Contacto</a>
<a class="button nav-cta yellow" href="/#calculadora">Calcula cuánto pierdes</a>
</nav>
<div aria-label="Contacta al estudio" class="header-social">
<a aria-label="Contactar por WhatsApp (abre en otra pestaña)" class="social-button" href="{WA}" rel="noopener noreferrer" target="_blank" title="WhatsApp"><svg aria-hidden="true" fill="none" height="21" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.7" viewBox="0 0 24 24" width="21"><path d="M21 11.5a9 9 0 0 1-13.2 8L3 21l1.5-4.8A9 9 0 1 1 21 11.5Z"></path><path d="M8 7.5c-.7.6-.8 1.5-.2 2.6a13 13 0 0 0 6.1 6.1c1.1.6 2 .5 2.6-.2l.7-1.1-3-1.5-.8 1c-1.6-.8-3-2.2-3.8-3.8l1-.8-1.5-3Z"></path></svg></a>
</div>
</div></header>'''

FOOTER = f'''<footer>
<div aria-label="Empieza aquí" class="footer-actions">
<a href="/#calculadora"><span>5 datos · 1 minuto</span><strong>Calcular cuánto pierdo</strong></a>
<a data-evento="agendar" href="{AGENDA}"><span>30 minutos · sin costo</span><strong>Agendar mi diagnóstico</strong></a>
<a href="{WA}" rel="noopener noreferrer" target="_blank"><span>56 1876 5291</span><strong>Escribir por WhatsApp</strong></a>
</div>
<div class="footer-grid">
<div>
<p class="footer-brand"><span class="brand-small">Estudio</span> Foco Digital</p>
<p>Sitios web y automatizaciones para que tu negocio consiga más clientes y no pierda ninguno.</p>
</div>
<div>
<h2>Servicios</h2>
<a href="/servicios/sitios-web/">Sitio web desde estrategia</a>
<a href="/servicios/webs-automatizadas/">Webs automatizadas</a>
<a href="/servicios/automatizaciones/">Automatizaciones</a>
</div>
<div>
<h2>Explora</h2>
<a href="/">Inicio</a>
<a href="/servicios/">Cómo trabajamos</a>
<a href="/blog/">Guías</a>
<a href="/sobre-foco-digital/">Sobre el estudio</a>
</div>
<div>
<h2>Hablemos</h2>
<a data-evento="agendar" href="{AGENDA}">Diagnóstico personalizado sin costo</a>
<a href="/contacto/">Contacto</a>
<a href="mailto:foco.digital.contacto@gmail.com">foco.digital.contacto@gmail.com</a>
<a href="{WA}" rel="noopener noreferrer" target="_blank">WhatsApp · 56 1876 5291</a>
<a href="https://www.instagram.com/agencia.foco.digital" rel="noopener noreferrer" target="_blank">Instagram</a>
</div>
</div>
<div class="footer-bottom">
<span>© 2026 Estudio Foco Digital · Ciudad de México · Atendemos todo México</span>
<a href="/privacidad/">Privacidad</a>
<span>estudiofocodigital.com</span>
</div>
</footer>'''

CTA = f'''<section class="cta-band">
<div><h2>¿Cuánto te está costando<br/><span class="heading-accent">no resolverlo?</span></h2>
<p>Calcula en un minuto lo que se te va cada mes y, si quieres, agenda tu diagnóstico personalizado sin costo.</p></div>
<a class="button yellow" href="/#calculadora">Calcular cuánto pierdo</a>
<p class="cta-alt">¿Prefieres platicar? <a href="{WA}" rel="noopener noreferrer" target="_blank">Escríbenos por WhatsApp</a></p>
</section>'''


def frag(html):
    return BeautifulSoup(html, 'html.parser')


def comun(soup):
    """Cabecera, pie, nombre, iconos decorativos y llamadas a la acción en cualquier página."""
    old = soup.select_one('header.site-header')
    if old:
        old.replace_with(frag(HEADER))
    for el in soup.select('.header-axes'):
        el.decompose()
    old = soup.find('footer')
    if old:
        old.replace_with(frag(FOOTER))
    for el in soup.select('.card-symbol'):
        el.decompose()
    for el in soup.select('section.cta-band'):
        el.replace_with(frag(CTA))
    for name in ('diagnostico-foco-digital', 'calculadora-foco-digital'):
        for el in soup.select(f'form[name="{name}"][hidden]'):
            el.decompose()
    for a in soup.find_all('a', href=True):
        h = a['href']
        if 'autodiagnostico' in h:
            a['href'] = '/#calculadora'
            if 'autodiagn' in a.get_text():
                a.string = 'Calcular cuánto pierdo'
        elif h.startswith('/servicios/redes-sociales-google/'):
            a['href'] = '/servicios/sitios-web/'
        elif h.startswith('/servicios/asistente-whatsapp-ia/'):
            a['href'] = '/servicios/automatizaciones/'
    for s in soup.find_all('script', src=True):
        if 'diagnostico.js' in s['src']:
            s.decompose()
    return soup


def texto_global(s):
    s = s.replace('agenciafocodigital.com', 'estudiofocodigital.com')
    s = s.replace('Agencia Foco Digital', 'Estudio Foco Digital')
    s = s.replace('"Foco Digital" property="og:site_name"', '"Estudio Foco Digital" property="og:site_name"')
    s = s.replace("['estudiofocodigital.com','www.estudiofocodigital.com',", "['estudiofocodigital.com','www.estudiofocodigital.com',")
    s = re.sub(r'\?v=20261124r?\d*', f'?v={V}', s)
    s = re.sub(r', "priceRange": "[^"]*"', '', s)
    s = s.replace('| Foco Digital</title>', '| Estudio Foco Digital</title>')
    return s


def meta(soup, path, title, desc):
    url = f'{D}{path}'
    soup.title.string = title
    soup.find('meta', attrs={'name': 'description'})['content'] = desc
    soup.find('meta', property='og:title')['content'] = title
    soup.find('meta', property='og:description')['content'] = desc
    soup.find('meta', property='og:url')['content'] = url
    soup.find('link', rel='canonical')['href'] = url


def pagina(base, path, title, desc, main_html):
    soup = BeautifulSoup((R / base).read_text(), 'html.parser')
    meta(soup, path, title, desc)
    soup.find('main').replace_with(frag(f'<main id="contenido">{main_html}</main>'))
    for sc in soup.find_all('script', type='application/ld+json'):
        sc.decompose()
    comun(soup)
    out = R / path.strip('/') / 'index.html' if path != '/' else R / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(texto_global(str(soup)))
    return out


def hero(miga, eyebrow, h1, intro, extra=''):
    return (f'<section class="page-hero"><div class="wrap"><div class="breadcrumb"><a href="/">Inicio</a> / {miga}</div>'
            f'<p class="eyebrow blue">{eyebrow}</p><h1>{h1}</h1><p>{intro}</p>{extra}</div></section>')


def faq(items):
    return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)


# ---------------------------------------------------------------- portada
CALC = f'''<section class="section calc-section" id="calculadora"><div class="wrap split calc-split">
<div><p class="eyebrow blue">Calculadora</p><h2>¿Cuánto te cuesta cada mes no contestar a tiempo?</h2>
<p>Pon los números de tu negocio. En un minuto ves lo que se te va en dinero y en horas, cómo evitarlo y cuál es el siguiente paso.</p>
<p class="small-text">La cuenta se hace en tu navegador. No guardamos tus números.</p></div>
<div class="calc-app" data-agenda="{AGENDA}" id="calc-app"><noscript>Para usar la calculadora activa JavaScript o <a href="{WA}" rel="noopener noreferrer" target="_blank">escríbenos por WhatsApp</a>.</noscript></div>
</div></section>'''

ESCALERA = f'''<div class="ladder">
<article class="ladder-step"><p class="ladder-n">01 · Arranque</p><h3>Sitio web desde estrategia</h3>
<p>Primero definimos contigo a quién le vendes y qué tiene que pasar en tu página. Después la construimos para que te escriban.</p>
<p class="price-line">{PENDIENTE}</p><a class="text-link" href="/servicios/sitios-web/">Ver qué incluye</a></article>
<article class="ladder-step"><p class="ladder-n">02 · Crecimiento</p><h3>Webs automatizadas</h3>
<p>Tu sitio, con atención o citas automáticas y un calendario editorial de 3 meses para tus redes.</p>
<p class="price-line">{PENDIENTE}</p><a class="text-link" href="/servicios/webs-automatizadas/">Ver qué incluye</a></article>
<article class="ladder-step"><p class="ladder-n">03 · Acompañamiento mensual</p><h3>Automatizaciones con mensualidad</h3>
<p>Respuestas en WhatsApp y redes, citas con recordatorio y más, funcionando y vigiladas cada mes.</p>
<p class="price-line">{PENDIENTE}</p><a class="text-link" href="/servicios/automatizaciones/">Ver qué incluye</a></article>
</div>'''

INDEX = f'''<section class="hero"><div class="wrap"><div class="hero-grid"><div>
<p class="eyebrow blue">Estudio de sitios web y automatización · Ciudad de México</p>
<h1>Más clientes.<br/><em>Ninguno perdido.</em></h1>
<p class="intro">Hacemos sitios web desde una estrategia clara y automatizamos lo que hoy te quita tiempo: contestar lo mismo, agendar a mano y olvidar seguimientos.</p>
<div class="actions"><a class="button yellow" href="#calculadora">Calcular cuánto pierdo</a>
<a class="button dark-outline" data-evento="agendar" href="{AGENDA}">Agendar mi diagnóstico sin costo</a></div>
<p class="micro">5 datos, 1 minuto. Sin registrarte.</p></div>
<figure class="image-figure hero-image"><img alt="Una mujer teje una bufanda mientras en su celular llega un mensaje que pregunta el precio de una prenda" class="visual-image" decoding="async" fetchpriority="high" height="1400" sizes="(max-width: 900px) 92vw, 400px" src="/assets/hero-local.webp?v=20261124" srcset="/assets/hero-local-640.webp?v=20261124 640w, /assets/hero-local.webp?v=20261124 1120w" width="1120"/></figure>
</div></div></section>
{CALC}
<section class="section white"><div class="wrap">
<div class="section-heading"><div><h2>Tres formas de trabajar contigo.</h2></div>
<p>Puedes empezar por la primera y subir cuando tu negocio lo pida. En el diagnóstico te decimos por dónde conviene empezar.</p></div>
{ESCALERA}
</div></section>
<section class="section"><div class="wrap split">
<div><h2>Antes de proponerte algo,<br/>entendemos tu negocio.</h2>
<p>En el diagnóstico personalizado sin costo platicamos 30 minutos sobre cómo te llegan los clientes, qué te frena y qué conviene resolver primero.</p>
<ol class="plain-steps"><li>Calculas lo que pierdes o nos escribes.</li><li>Agendamos 30 minutos.</li><li>Te damos por escrito lo que vimos y lo que conviene hacer.</li></ol>
<div class="actions"><a class="button dark" data-evento="agendar" href="{AGENDA}">Agendar mi diagnóstico sin costo</a></div></div>
<div class="audit-panel"><p class="eyebrow blue">En el diagnóstico</p><h3>Qué revisamos contigo.</h3>
<div class="audit-line"><span>Cómo te encuentran</span><span>Tu ficha de Google, tus redes y tu página.</span></div>
<div class="audit-line"><span>Cómo respondes</span><span>Cuánto tardas en contestar y cuántos mensajes se quedan sin respuesta.</span></div>
<div class="audit-line"><span>Cómo das seguimiento</span><span>Si quien preguntó recibe un siguiente paso.</span></div>
<p class="caption">Sin costo y sin compromiso. La propuesta llega solo si hay algo que resolver.</p></div>
</div></section>
<section class="section white frank-section frank-home"><div class="wrap"><div class="frank-text">
<h2>Hola, soy Frank.</h2><p class="frank-role">La luz detrás de Foco Digital</p>
<p>Me mueve que los negocios que hacen bien su trabajo también se vean bien en internet y no pierdan clientes por no contestar a tiempo. En el estudio combinamos estrategia, sitios web y automatización para emprendedores, profesionistas independientes y negocios de todo México.</p>
<p>Vas a hablar conmigo desde el primer mensaje.</p><a class="text-link" href="/sobre-foco-digital/">Conocer el estudio</a></div></div></section>
<section class="section"><div class="wrap">
<div class="section-heading"><div><h2>Guías para decidir mejor.</h2></div><a class="text-link" href="/blog/">Ver todas las guías</a></div>
<div class="cards" id="home-articles">
<article class="card blog-card"><span class="category">Automatización</span><h3>Qué automatizar primero en tu negocio</h3><p>Cómo encontrar la tarea que más dinero o tiempo te cuesta y empezar por ahí, sin gastar de más.</p><a class="text-link" href="/blog/que-automatizar-primero-en-tu-negocio/">Leer la guía</a></article>
<article class="card blog-card"><span class="category">Precios</span><h3>¿Cuánto cuesta una página web o una automatización?</h3><p>Rangos de precio en México, qué debe incluir cada cotización y los costos que vienen después.</p><a class="text-link" href="/blog/cuanto-cuesta-pagina-web-negocio/">Leer la guía</a></article>
<article class="card blog-card"><span class="category">Decidir</span><h3>Cómo elegir a quién contratar</h3><p>Siete preguntas para comparar proveedores y no pagar por algo que no te sirve.</p><a class="text-link" href="/blog/como-elegir-a-quien-contratar-pagina-web/">Leer la guía</a></article>
</div></div></section>
{CTA}'''

# ---------------------------------------------------------------- servicios
SERVICIOS = hero('Servicios', 'Servicios', 'Tres formas de trabajar contigo,<br/>de menos a más.',
                 'Arranque, Crecimiento y Acompañamiento mensual. Cada una parte del mismo principio: primero entender tu negocio y después construir lo que te ayuda a conseguir y atender clientes.') + f'''
<section class="section white"><div class="wrap">{ESCALERA}
<p class="small-text">Precios en pesos mexicanos más IVA. Cuestan lo mismo con transferencia o con tarjeta. El precio que ves es el total, con lo que incluye.</p></div></section>
<section class="section"><div class="wrap narrow"><h2>Cómo trabajamos.</h2>
<ol class="plain-steps"><li><strong>Diagnóstico personalizado sin costo.</strong> 30 minutos para entender tu negocio y lo que te frena.</li>
<li><strong>Propuesta por escrito.</strong> Qué hacemos, qué resultado buscamos y cómo lo medimos, con precio total.</li>
<li><strong>Anticipo y estrategia.</strong> Con el anticipo definimos contigo la estrategia y empezamos a construir.</li>
<li><strong>Entrega y acompañamiento.</strong> Revisamos que funcione y, si lo eliges, seguimos contigo cada mes.</li></ol>
</div></section>
<section class="section white"><div class="wrap narrow"><h2>Preguntas frecuentes.</h2>{faq([
    ('¿Por dónde empiezo?', 'Por el diagnóstico. Ahí vemos si te conviene empezar por el sitio, por una automatización o por ambos.'),
    ('¿Puedo pagar por etapas?', 'Sí. Se paga un anticipo para iniciar y el resto antes de publicar o de encender la automatización. Tu propuesta lo especifica.'),
    ('¿Qué pasa después de la entrega?', 'Revisamos contigo que todo funcione y ajustamos lo necesario. Después puedes seguir con una mensualidad. [Días de acompañamiento incluidos: por confirmar con el catálogo v7.0]'),
])}</div></section>
{CTA}'''

SITIO = hero('<a href="/servicios/">Servicios</a> / Sitio web desde estrategia', '01 · Arranque',
             'Sitio web desde estrategia,<br/>para que te escriban.',
             'Antes de diseñar definimos contigo a quién le vendes, qué te distingue y qué tiene que pasar cuando alguien llega a tu página. Después la construimos para que te escriba por WhatsApp.') + f'''
<section class="section white"><div class="wrap split">
<div><h2>Qué incluye.</h2><ul class="check-list">
<li>Estrategia: tu cliente ideal, tu oferta y el camino desde que te encuentran hasta que te escriben.</li>
<li>Diseño que se ve bien en celular y computadora.</li>
<li>Botones de WhatsApp con mensaje listo, para que te escriban con un solo toque.</li>
<li>Revisión y mejora de tu ficha de Google, y una estrategia para tus redes.</li>
<li>Preparada para que Google entienda tu página.</li>
<li>Dominio, hospedaje del primer año y un correo con tu dominio.</li></ul></div>
<div class="price-box"><p class="eyebrow">Tipos de sitio</p>
<div class="price-row"><span>Página de ventas</span><span>{PENDIENTE}</span></div>
<div class="price-row"><span>Web de una página</span><span>{PENDIENTE}</span></div>
<div class="price-row"><span>Sitio de hasta 5 páginas</span><span>{PENDIENTE}</span></div>
<p class="small-text">Pesos mexicanos más IVA, el mismo precio con transferencia o con tarjeta.</p>
<a class="button dark" data-evento="agendar" href="{AGENDA}">Agendar mi diagnóstico sin costo</a></div>
</div></section>
<section class="section"><div class="wrap narrow"><h2>Preguntas frecuentes.</h2>{faq([
    ('¿Cuánto tarda?', 'Depende del tipo de sitio. Los días cuentan desde que recibimos tus textos, imágenes y accesos. Tu propuesta da la fecha.'),
    ('¿Puedo pagar por etapas?', 'Sí. Un anticipo para iniciar y el resto antes de publicar. Tu propuesta lo especifica.'),
    ('¿Y si después quiero automatizar?', 'Tu sitio queda listo para sumarle atención o citas automáticas. Es el paso de Crecimiento.'),
])}</div></section>
{CTA}'''

WEBAUTO = hero('<a href="/servicios/">Servicios</a> / Webs automatizadas', '02 · Crecimiento',
               'Tu sitio, contestando y agendando<br/>aunque no estés.',
               'Un sitio desde estrategia con atención o citas automáticas, para que nadie se quede sin respuesta, y un calendario editorial de 3 meses para tus redes.') + f'''
<section class="section white"><div class="wrap split">
<div><h2>Qué incluye.</h2><ul class="check-list">
<li>Todo lo del sitio web desde estrategia.</li>
<li>Atención automática: responde al momento lo que se repite y te pasa la conversación cuando hace falta una persona.</li>
<li>O citas con recordatorio: tus clientes eligen su horario y reciben un aviso antes.</li>
<li>Calendario editorial de 3 meses para tus redes, alineado con tu estrategia.</li>
<li>Revisión de que todo funcione después de la entrega.</li></ul>
<p>Ejemplo: un restaurante con reservas y dudas de horario, menú y ubicación resueltas en el momento.</p></div>
<div class="price-box"><p class="eyebrow">Implementación</p><p class="price-line">{PENDIENTE}</p>
<p>Más una mensualidad para que siga funcionando. [Mensualidad: por confirmar con el catálogo v7.0]</p>
<p class="small-text">Pesos mexicanos más IVA, el mismo precio con transferencia o con tarjeta.</p>
<a class="button dark" data-evento="agendar" href="{AGENDA}">Agendar mi diagnóstico sin costo</a></div>
</div></section>
<section class="section"><div class="wrap narrow"><h2>Preguntas frecuentes.</h2>{faq([
    ('¿Por qué lleva mensualidad?', 'Porque una automatización necesita vigilarse: revisamos que responda bien, la ajustamos y cubrimos las herramientas que usa.'),
    ('¿Hay costo por mensaje en WhatsApp?', 'Si se usa la conexión oficial de WhatsApp para empresas, Meta cobra algunos mensajes. Te lo explicamos con números en tu propuesta.'),
    ('¿Quién produce las publicaciones?', 'El calendario editorial dice qué publicar y cuándo. La producción de las publicaciones se cotiza aparte si la necesitas.'),
])}</div></section>
{CTA}'''

AUTO = hero('<a href="/servicios/">Servicios</a> / Automatizaciones', '03 · Acompañamiento mensual',
            'Automatizaciones que trabajan<br/>mientras tú atiendes tu negocio.',
            'Sistemas listos para lo que más tiempo te quita, funcionando y vigilados cada mes.') + f'''
<section class="section white"><div class="wrap">
<div class="systems">
<article class="system" id="atencion"><h3>Atención a clientes</h3>
<p>Responde al momento, también fuera de horario, las preguntas que se repiten: precios, horario, ubicación y disponibilidad. Cuando hace falta una persona, te pasa la conversación.</p>
<p class="price-line">{PENDIENTE}</p></article>
<article class="system" id="citas"><h3>Citas con recordatorio</h3>
<p>Tus clientes eligen su horario, reciben la confirmación y un recordatorio antes de su cita. Incluye la atención a clientes.</p>
<p class="price-line">{PENDIENTE}</p></article>
</div>
<p class="small-text">Implementación más mensualidad, en pesos mexicanos más IVA, el mismo precio con transferencia o con tarjeta.</p>
<p class="small-text">Si usas la conexión oficial de WhatsApp para empresas, Meta cobra algunos mensajes por separado. Te lo explicamos con números en tu propuesta. [Tarifa vigente de Meta: se confirma antes de publicar]</p>
<div class="actions"><a class="button dark" data-evento="agendar" href="{AGENDA}">Agendar mi diagnóstico sin costo</a>
<a class="text-link" href="/#calculadora">Calcular cuánto pierdo</a></div>
</div></section>
<section class="section"><div class="wrap narrow"><h2>Preguntas frecuentes.</h2>{faq([
    ('¿Qué incluye la mensualidad?', 'Que la automatización siga funcionando: revisión, ajustes y las herramientas que usa. [Detalle: por confirmar con el catálogo v7.0]'),
    ('¿Necesito muchos mensajes para que valga la pena?', 'No siempre. Con la calculadora ves cuánto te cuesta hoy y en el diagnóstico revisamos si conviene.'),
    ('¿Qué pasa con mi información?', 'Se usa solo para que tu automatización funcione. No la compartimos con nadie.'),
])}</div></section>
{CTA}'''

DIAG = hero('Diagnóstico personalizado sin costo', 'Diagnóstico personalizado sin costo',
            'Antes de proponerte algo,<br/>entendamos tu negocio.',
            '30 minutos sobre cómo te llegan los clientes, qué te frena y qué conviene resolver primero. Sin costo y sin compromiso.',
            f'<a class="button yellow hero-cta" data-evento="agendar" href="#agendar">Agendar mi diagnóstico</a>') + f'''
<section class="section white"><div class="wrap"><h2>Cómo funciona.</h2>
<div class="steps">
<div class="step"><span class="number">01</span><h3>Agendamos</h3><p>Eliges un horario o nos escribes por WhatsApp. En persona o por llamada.</p></div>
<div class="step"><span class="number">02</span><h3>Platicamos</h3><p>Escuchamos cómo funciona hoy tu negocio y revisamos lo que ven tus clientes.</p></div>
<div class="step"><span class="number">03</span><h3>Te lo damos por escrito</h3><p>Lo que vimos y lo que conviene resolver primero. Si hay algo que hacer, después llega la propuesta.</p></div>
</div></div></section>
<section class="section" id="agendar"><div class="wrap split">
<div><h2>Agenda tu diagnóstico.</h2>
<p>Escríbenos por WhatsApp y acordamos el día y la hora. Si ya usaste la calculadora, puedes mandarnos tu resultado.</p>
<div class="actions"><a class="button yellow" data-evento="agendar" href="{WA}?text=Hola%2C%20quiero%20agendar%20mi%20diagn%C3%B3stico%20personalizado%20sin%20costo." rel="noopener noreferrer" target="_blank">Agendar por WhatsApp</a>
<a class="text-link" href="/#calculadora">Antes, calcular cuánto pierdo</a></div>
<p class="small-text">[Agenda en línea: se conecta el 28/12]</p></div>
<div class="audit-panel"><p class="eyebrow blue">En el diagnóstico</p><h3>Qué revisamos contigo.</h3>
<div class="audit-line"><span>Cómo te encuentran</span><span>Tu ficha de Google, tus redes y tu página.</span></div>
<div class="audit-line"><span>Cómo respondes</span><span>Cuánto tardas en contestar y cuántos mensajes se quedan sin respuesta.</span></div>
<div class="audit-line"><span>Cómo das seguimiento</span><span>Si quien preguntó recibe un siguiente paso.</span></div>
<p class="caption">Partimos de lo que hoy te funciona. No tener sitio ni redes no significa que lo estés haciendo mal.</p></div>
</div></section>
<section class="section white"><div class="wrap narrow"><h2>Antes de empezar.</h2>{faq([
    ('¿Tiene algún costo?', 'No. El diagnóstico es sin costo y no te obliga a contratar nada.'),
    ('¿Me van a dar precios en la llamada?', 'No. Primero entendemos tu caso. Si hay algo que resolver, te mandamos una propuesta por escrito con precio total.'),
    ('¿Qué pasa si no tengo sitio web ni redes?', 'Puedes agendar igual. Revisamos cómo llegan hoy tus clientes y qué te conviene, sin dar por hecho que necesitas todo.'),
    ('¿Qué datos me piden?', 'Tu nombre, el de tu negocio y tu WhatsApp para agendar. No pedimos contraseñas ni datos de tus clientes.'),
])}</div></section>'''


def main():
    pagina('index.html', '/', 'Sitios web y automatización para negocios en CDMX | Estudio Foco Digital',
           'Estudio Foco Digital: sitios web desde estrategia y automatizaciones para que tu negocio consiga más clientes y no pierda ninguno. Calcula cuánto pierdes hoy.', INDEX)
    pagina('servicios/index.html', '/servicios/', 'Servicios: sitios web y automatización | Estudio Foco Digital',
           'Arranque, Crecimiento y Acompañamiento mensual: sitio web desde estrategia, webs automatizadas y automatizaciones para negocios en México.', SERVICIOS)
    pagina('servicios/sitios-web/index.html', '/servicios/sitios-web/', 'Sitio web desde estrategia para tu negocio | Estudio Foco Digital',
           'Sitio web para negocios en México, hecho desde una estrategia: a quién le vendes, qué te distingue y cómo llevar a tus clientes a WhatsApp.', SITIO)
    pagina('servicios/sitios-web/index.html', '/servicios/webs-automatizadas/', 'Webs automatizadas: sitio con atención y citas | Estudio Foco Digital',
           'Sitio web con atención automática o citas con recordatorio y calendario editorial de 3 meses, para que ningún cliente se quede sin respuesta.', WEBAUTO)
    pagina('servicios/sitios-web/index.html', '/servicios/automatizaciones/', 'Automatizaciones para WhatsApp y citas | Estudio Foco Digital',
           'Atención a clientes y citas con recordatorio automáticas para negocios en México, con mensualidad para que sigan funcionando.', AUTO)
    pagina('diagnostico-gratuito/index.html', '/diagnostico-gratuito/', 'Diagnóstico personalizado sin costo | Estudio Foco Digital',
           'Agenda 30 minutos sin costo para revisar cómo te llegan los clientes, qué te frena y qué conviene resolver primero en tu negocio.', DIAG)
    for viejo in ('servicios/redes-sociales-google', 'servicios/asistente-whatsapp-ia'):
        shutil.rmtree(R / viejo, ignore_errors=True)

    # resto de páginas: cabecera, pie, nombre y llamadas a la acción
    hechas = {'index.html', 'servicios/index.html', 'servicios/sitios-web/index.html', 'servicios/webs-automatizadas/index.html',
              'servicios/automatizaciones/index.html', 'diagnostico-gratuito/index.html'}
    for p in R.rglob('index.html'):
        rel = str(p.relative_to(R))
        if rel in hechas:
            continue
        soup = comun(BeautifulSoup(p.read_text(), 'html.parser'))
        sel = soup.select_one('select#service')
        if sel:
            sel.clear()
            sel.append(frag('<option disabled="" selected="" value="">Elige un servicio</option>'
                            '<option value="web">Sitio web desde estrategia</option>'
                            '<option value="web-automatizada">Web automatizada</option>'
                            '<option value="automatizacion">Automatizaciones</option>'))
        p.write_text(texto_global(str(soup)))


if __name__ == '__main__':
    main()
