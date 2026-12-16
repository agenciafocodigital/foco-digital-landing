"""Guías de la web v1: 2 guías nuevas, guía de costos ampliada, índice, sitemap y redirecciones (14/12/2026)."""
import json, pathlib, re
from bs4 import BeautifulSoup

R = pathlib.Path(__file__).resolve().parent.parent / 'site'
D = 'https://estudiofocodigital.com'
PLANTILLA = (R / 'blog/te-recomiendan-pero-no-encuentran-tu-negocio/index.html').read_text()
CIERRE = ''  # el botón a la calculadora ya está en la navegación de cada guía

NUEVAS = [
    {
        'slug': 'que-automatizar-primero-en-tu-negocio',
        'title': 'Qué automatizar primero en tu negocio | Estudio Foco Digital',
        'desc': 'Qué automatizar primero en un negocio pequeño: cómo encontrar la tarea que más dinero o tiempo te cuesta y empezar por ahí, sin gastar de más.',
        'cat': 'Atención y tiempo',
        'h1': 'Qué automatizar primero en tu negocio (y qué dejar para después)',
        'intro': 'La pregunta útil no es qué puedes automatizar, sino qué te está costando más dinero o más tiempo hoy. Por ahí se empieza.',
        'cuerpo': '''<p>Automatizar está de moda, y es fácil terminar pagando por algo que no te hacía falta. Antes de contratar nada, conviene saber dónde se te va el dinero y el tiempo.</p>
<h2>1. Haz la cuenta de una semana normal</h2>
<p>Durante una semana anota tres cosas:</p>
<ul class="check-list"><li>Cuántos mensajes te llegan y cuántos contestas tarde (más de una hora) o no contestas.</li><li>Cuántas horas pasas contestando lo mismo: precios, horarios, ubicación, disponibilidad.</li><li>Cuántas citas, reservas o cotizaciones se quedan sin un siguiente paso.</li></ul>
<p>Con esos tres números ya sabes dónde se te va el dinero. Si no quieres hacer la cuenta a mano, nuestra calculadora la hace en un minuto con tus datos.</p>
<h2>2. Empieza por lo que se repite y tiene una respuesta clara</h2>
<p>Lo primero que conviene automatizar cumple dos condiciones: pasa muchas veces y casi siempre se resuelve igual. Por ejemplo:</p>
<ul class="check-list"><li><strong>Responder preguntas frecuentes</strong> (precio desde, horario, cómo llegar) en el momento, también fuera de horario.</li><li><strong>Agendar citas y mandar recordatorios</strong>, para que la agenda se llene sola y falte menos gente.</li><li><strong>Dar seguimiento a quien pidió una cotización</strong>, con un mensaje a los 2 y a los 7 días.</li></ul>
<h2>3. Deja para después lo que necesita tu criterio</h2>
<p>Las quejas, las negociaciones, los casos especiales y los clientes que ya te conocen merecen una persona. Una buena automatización sabe cuándo pasarte la conversación.</p>
<h2>4. Una sola cosa a la vez</h2>
<p>Elige una tarea, ponla a funcionar, mide un mes y luego decide la siguiente. Automatizar todo de golpe cuesta más, tarda más y es difícil saber qué funcionó.</p>
<h2>5. Cómo saber si valió la pena</h2>
<p>Antes de empezar, define una o dos cifras: mensajes sin contestar al mes, citas perdidas, horas a la semana contestando. Si al mes bajaron, vas bien.</p>
<p>¿No sabes cuál es tu caso? Calcula en un minuto cuánto pierdes hoy por mensajes sin contestar y horas de trabajo repetido.</p>''' + CIERRE,
        'related': ('responder-las-mismas-preguntas-todos-los-dias', 'Respuestas automáticas en WhatsApp: qué automatizar y qué no'),
        'serv': ('/servicios/automatizaciones/', 'Conocer las automatizaciones del estudio'),
    },
    {
        'slug': 'como-elegir-a-quien-contratar-pagina-web',
        'title': 'Cómo elegir a quién contratar para tu página web | Estudio Foco Digital',
        'desc': 'Cómo elegir a quién contratar para tu página web o automatización: 7 preguntas para comparar proveedores en México y no pagar por algo que no te sirve.',
        'cat': 'Oferta y comunicación',
        'h1': 'Cómo elegir a quién contratar para tu página web o tu automatización',
        'intro': 'Lo que de verdad importa es si entiende tu negocio y si te deja algo que funcione. Estas siete preguntas te ayudan a comparar.',
        'cuerpo': '''<p>Elegir proveedor por el precio más bajo o por el portafolio más bonito suele salir caro. Antes de decidir, hazle estas preguntas a cada opción.</p>
<h2>1. ¿Te preguntó por tu negocio antes de cotizar?</h2>
<p>Quien cotiza sin saber quiénes son tus clientes, cómo te llegan y qué te frena, va a entregar algo genérico. Una buena primera conversación es sobre tu negocio, no sobre colores.</p>
<h2>2. ¿Te dice qué resultado busca y cómo se va a medir?</h2>
<p>Por ejemplo: más mensajes por WhatsApp, menos citas perdidas o menos horas contestando. Si nadie habla de resultados, nadie se hace responsable de ellos.</p>
<h2>3. ¿El precio es total y dice qué incluye?</h2>
<p>Pide un precio total por escrito, con lo que incluye y lo que no: textos, fotos, dominio, hospedaje, cambios y tiempos. Así comparas precio contra precio.</p>
<h2>4. ¿Qué pasa después de la entrega?</h2>
<p>Pregunta cuántas semanas de ajustes incluye, cuánto cuesta un cambio sencillo y si hay mensualidad. Una página o una automatización necesita atención después de publicarse.</p>
<h2>5. ¿A nombre de quién quedan las cuentas?</h2>
<p>El dominio, la página y tus datos deben ser tuyos. Si el proveedor desaparece, no deberías perder tu sitio ni tu información.</p>
<h2>6. ¿Te explica sin tecnicismos?</h2>
<p>Si no entiendes lo que te ofrecen, no puedes saber si lo necesitas. Pide que te lo expliquen con ejemplos de tu propio negocio.</p>
<h2>7. ¿Te pide un anticipo razonable y un contrato?</h2>
<p>Un anticipo y un contrato sencillo te protegen a ti también: dejan claro qué se entrega, cuándo y qué pasa si algo cambia.</p>
<p>En nuestro diagnóstico personalizado sin costo empezamos justo por ahí: tu negocio, lo que te frena y qué conviene resolver primero. Antes, si quieres, calcula cuánto pierdes hoy.</p>''' + CIERRE,
        'related': ('cuanto-cuesta-pagina-web-negocio', '¿Cuánto cuesta una página web o una automatización para un negocio en México?'),
        'serv': ('/servicios/', 'Conocer cómo trabaja el estudio'),
    },
]

AUTOMATIZAR = '''<h2>¿Y cuánto cuesta automatizar?</h2>
<p>Aquí los precios varían todavía más, porque se cotizan cosas muy distintas. En México hay tres caminos comunes (precios revisados en diciembre de 2026):</p>
<ul class="check-list"><li><strong>Plataformas que configuras tú.</strong> Herramientas para responder WhatsApp con respuestas automáticas o con IA. Van de planes gratis a unos $4,000 al mes, y algunas cobran en dólares por usuario. Tú pones el tiempo de configurarlas.</li><li><strong>Implementación con mensualidad.</strong> Alguien la arma, la prueba con tu negocio y la mantiene funcionando. Pagas una implementación y una mensualidad.</li><li><strong>Desarrollos a la medida.</strong> Consultoras que construyen un sistema completo con IA. Suelen empezar en decenas de miles de pesos de implementación y varios miles al mes.</li></ul>
<p>Además, si usas WhatsApp con su conexión oficial para empresas, Meta cobra por mensaje. Por ejemplo, los mensajes de promoción cuestan alrededor de 73 centavos cada uno, y las respuestas a tus clientes son gratis hasta mil al mes por número.</p>
<h2>Cómo comparar cotizaciones de automatización</h2>
<p>Pregunta por escrito qué tarea resuelve, qué pasa cuando un cliente pregunta algo que no sabe responder, cuánto es la mensualidad y qué incluye, si hay costo por mensaje y quién lo paga, y qué pasa con tu información si dejas de pagar.</p>'''


def crear(g):
    soup = BeautifulSoup(PLANTILLA, 'html.parser')
    url = f"{D}/blog/{g['slug']}/"
    soup.title.string = g['title']
    soup.find('meta', attrs={'name': 'description'})['content'] = g['desc']
    soup.find('meta', property='og:title')['content'] = g['title']
    soup.find('meta', property='og:description')['content'] = g['desc']
    soup.find('meta', property='og:url')['content'] = url
    soup.find('link', rel='canonical')['href'] = url
    hero = soup.select_one('.page-hero .wrap')
    bc = hero.select_one('.breadcrumb'); bc.clear()
    bc.append(BeautifulSoup(f'<a href="/">Inicio</a> / <a href="/blog/">Guías</a> / {g["h1"]}', 'html.parser'))
    hero.select_one('.eyebrow').string = g['cat']
    hero.find('h1').string = g['h1']
    hero.find('p', class_=None).string = g['intro']
    art = soup.select_one('.wrap.article')
    nav = art.select_one('.article-nav')
    byline = art.select_one('.byline')
    for el in list(byline.find_next_siblings()):
        if el is nav or el.name == 'hr' or (el.name == 'a' and 'Volver' in el.get_text()):
            break
        el.decompose()
    nav.insert_before(BeautifulSoup(g['cuerpo'] + f'<p class="related">Sigue leyendo: <a href="/blog/{g["related"][0]}/">{g["related"][1]}</a>.</p>', 'html.parser'))
    link = nav.find('a', class_='text-link')
    if link:
        link['href'], link.string = g['serv']
    sc = soup.find('script', type='application/ld+json')
    if sc:
        data = json.loads(sc.string)
        for n in data.get('@graph', []):
            if n['@type'] == 'Article':
                n['headline'] = g['h1']; n['description'] = g['desc']; n['mainEntityOfPage'] = url
            if n['@type'] == 'BreadcrumbList':
                n['itemListElement'][-1]['name'] = g['h1']; n['itemListElement'][-1]['item'] = url
        sc.string = json.dumps(data, ensure_ascii=False)
    out = R / 'blog' / g['slug']
    out.mkdir(parents=True, exist_ok=True)
    (out / 'index.html').write_text(str(soup))


def costos():
    p = R / 'blog/cuanto-cuesta-pagina-web-negocio/index.html'
    s = p.read_text()
    h1 = '¿Cuánto cuesta una página web o una automatización para un negocio en México?'
    s = s.replace('¿Cuánto cuesta una página web para un negocio en México?', h1)
    s = s.replace('Cuánto cuesta una página web para un negocio en México', 'Cuánto cuesta una página web o una automatización en México')
    soup = BeautifulSoup(s, 'html.parser')
    art = soup.select_one('.wrap.article')
    comparar = next(h for h in art.find_all('h2') if 'Cómo comparar' in h.get_text())
    comparar.insert_before(BeautifulSoup(AUTOMATIZAR, 'html.parser'))
    for p_ in art.find_all('p'):
        if 'precios publicados' in p_.get_text():
            p_.replace_with(BeautifulSoup('<p>En Estudio Foco Digital publicamos nuestros precios: <span class="pendiente">[precios desde: por confirmar con el catálogo v7.0]</span>. Si no sabes por dónde empezar, calcula cuánto pierdes hoy y agenda tu diagnóstico personalizado sin costo.</p>' + CIERRE, 'html.parser'))
    nav = art.select_one('.article-nav')
    if nav and nav.find('a', class_='text-link'):
        nav.find('a', class_='text-link')['href'] = '/servicios/'
        nav.find('a', class_='text-link').string = 'Conocer los servicios del estudio'
    p.write_text(str(soup))


def indice():
    p = R / 'blog/index.html'
    s = p.read_text()
    tarjetas = ''.join(
        f'<article class="card blog-card" data-category="{g["cat"]}"><span class="category">{g["cat"]}</span><h3>{g["h1"]}</h3><p>{g["intro"]}</p><a class="text-link" href="/blog/{g["slug"]}/">Leer la guía</a></article>'
        for g in NUEVAS)
    i = s.index('<div class="cards">') + len('<div class="cards">')
    s = s[:i] + tarjetas + s[i:]
    s = s.replace('¿Cuánto cuesta una página web para un negocio en México?', '¿Cuánto cuesta una página web o una automatización para un negocio en México?')
    p.write_text(s)


def sitemap():
    sm = R / 'sitemap.xml'
    t = sm.read_text().replace('agenciafocodigital.com', 'estudiofocodigital.com')
    t = re.sub(r'\s*<url><loc>[^<]*/servicios/(redes-sociales-google|asistente-whatsapp-ia)/</loc>.*?</url>', '', t, flags=re.S)
    for path in ['/servicios/webs-automatizadas/', '/servicios/automatizaciones/'] + [f'/blog/{g["slug"]}/' for g in NUEVAS]:
        loc = f'{D}{path}'
        if loc not in t:
            t = t.replace('</urlset>', f'  <url><loc>{loc}</loc><lastmod>2026-12-29</lastmod></url>\n</urlset>')
    sm.write_text(t)
    for f in ('robots.txt', 'llms.txt'):
        q = R / f
        q.write_text(q.read_text().replace('agenciafocodigital.com', 'estudiofocodigital.com').replace('Agencia Foco Digital', 'Estudio Foco Digital'))


def redirecciones():
    p = R.parent / 'netlify.toml'
    t = p.read_text()
    nuevas = '''# Páginas de la oferta anterior → oferta nueva (14/12/2026)
[[redirects]]
  from = "/servicios/redes-sociales-google/*"
  to = "/servicios/sitios-web/"
  status = 301

[[redirects]]
  from = "/servicios/asistente-whatsapp-ia/*"
  to = "/servicios/automatizaciones/"
  status = 301

'''
    if 'asistente-whatsapp-ia' not in t:
        t = t.replace('[[redirects]]\n  from = "/*"', nuevas + '[[redirects]]\n  from = "/*"')
    p.write_text(t)


if __name__ == '__main__':
    for g in NUEVAS:
        crear(g)
    costos(); indice(); sitemap(); redirecciones()
