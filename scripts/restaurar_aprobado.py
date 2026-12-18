"""Devuelve la web v1 a lo aprobado (decisión de Frank, 17/12/2026).
Restaura cabecera, pie, nombre del menú, lema, portada, animaciones, imagen para compartir y
el diseño del 24/11 en lo que el plan del 14/12 no pedía cambiar. Conserva lo del plan:
oferta nueva, calculadora, guías, nombre Estudio, dominio y precios pendientes.
Uso único, sobre la rama web-estudio-v1."""
import re, pathlib, subprocess
from bs4 import BeautifulSoup

RAIZ = pathlib.Path(__file__).resolve().parent.parent
R = RAIZ / 'site'
BASE = 'd26340d'
WA = 'https://wa.me/525618765291'
AGENDA = '/diagnostico-gratuito/#agendar'


def base(path):
    return subprocess.run(['git', 'show', f'{BASE}:{path}'], capture_output=True, text=True, cwd=RAIZ, check=True).stdout


def estudio(s):
    s = s.replace('agenciafocodigital.com', 'estudiofocodigital.com')
    s = s.replace('Agencia Foco Digital', 'Estudio Foco Digital')
    s = re.sub(r'\?v=20261124r?\d*', '?v=20261214', s)
    return s


BASE_INDEX = base('site/index.html')
HEADER = re.search(r'<header class="site-header">.*?</header><div aria-label="Empieza aquí" class="header-axes">.*?</div>', BASE_INDEX, re.S).group(0)
FOOTER = re.search(r'<footer>.*?</footer>', BASE_INDEX, re.S).group(0)

# Cabecera: mismo diseño del 24/11; el amarillo ahora dice "Diagnóstico personalizado sin costo".
HEADER = HEADER.replace('Diagnóstico gratuito', 'Diagnóstico personalizado sin costo')
HEADER = HEADER.replace('href="/diagnostico-gratuito/"', f'data-evento="agendar" href="{AGENDA}"')
HEADER = HEADER.replace('alt="Agencia Foco Digital"', 'alt="Estudio Foco Digital"').replace('aria-label="Foco Digital, inicio"', 'aria-label="Estudio Foco Digital, inicio"')
HEADER = HEADER.replace('aria-label="Contacta con Foco Digital"', 'aria-label="Contacta con Estudio Foco Digital"')
# Menú, nombres de Soluciones: los de siempre (Soluciones, Guías prácticas, Sobre Foco Digital)

# Pie: lema y columnas de siempre; las 3 fichas llevan a lo que existe hoy.
FOOTER = FOOTER.replace('alt="Agencia Foco Digital"', 'alt="Estudio Foco Digital"')
FOOTER = re.sub(r'<a href="/diagnostico-gratuito/#autodiagnostico"><span>10 preguntas · 3 minutos</span><strong>Hacer mi autodiagnóstico gratis</strong></a>',
                f'<a data-evento="agendar" href="{AGENDA}"><span>30 minutos · sin costo</span><strong>Agendar mi diagnóstico</strong></a>', FOOTER)
FOOTER = FOOTER.replace('<span>4 datos · 1 minuto</span><strong>Calcular cuántos clientes pierdo</strong>', '<span>5 datos · 1 minuto</span><strong>Calcular cuánto pierdo</strong>')
FOOTER = FOOTER.replace('<a href="/servicios/redes-sociales-google/">Visibilidad</a><a href="/servicios/sitios-web/">Web</a><a href="/servicios/asistente-whatsapp-ia/">Asistentes de IA</a>',
                        '<a href="/servicios/sitios-web/">Sitio web desde estrategia</a><a href="/servicios/webs-automatizadas/">Webs automatizadas</a><a href="/servicios/automatizaciones/">Automatizaciones</a>')
FOOTER = FOOTER.replace('<a href="/diagnostico-gratuito/">Diagnóstico gratuito</a>', f'<a data-evento="agendar" href="{AGENDA}">Diagnóstico personalizado sin costo</a>')
FOOTER = FOOTER.replace('© 2026 Agencia Foco Digital', '© 2026 Estudio Foco Digital')
FOOTER = estudio(FOOTER)

CTA_H2_VIEJO = re.compile(r'<h2>¿Cuánto te está costando<br/><span class="heading-accent">no resolverlo\?</span></h2>')
CTA_H2 = '<h2>Primero entendamos<br/><span class="heading-accent">qué necesita tu negocio.</span></h2>'

# ---- Portada: estructura y textos del 24/11, con la oferta nueva del plan
M = re.search(r'<main id="contenido">.*?</main>', BASE_INDEX, re.S).group(0)
M = M.replace('Agencia de marketing digital e IA en Ciudad de México', 'Estudio de marketing digital e IA en Ciudad de México')
M = M.replace('Empieza con un autodiagnóstico gratuito de 3 minutos.', 'Empieza calculando cuánto pierdes hoy, en un minuto.')
M = re.sub(r'<a class="hero-path hero-path-main" href="/diagnostico-gratuito/#autodiagnostico">.*?</a>',
           f'<a class="hero-path hero-path-main" data-evento="agendar" href="{AGENDA}"><span class="hero-path-q">¿Qué tan fácil te pueden encontrar tus clientes en internet?</span><span class="hero-path-link">Agendar mi diagnóstico sin costo</span><span class="hero-path-meta">30 minutos · sin costo</span></a>', M, flags=re.S)
M = M.replace('<span class="hero-path-q">¿Cuántos clientes pierdes por no responder a tiempo?</span><span class="hero-path-link">Calcular cuántos clientes pierdo</span><span class="hero-path-meta">4 datos · 1 minuto</span>',
              '<span class="hero-path-q">¿Cuánto pierdes por no responder a tiempo?</span><span class="hero-path-link">Calcular cuánto pierdo</span><span class="hero-path-meta">5 datos · 1 minuto</span>')
M = M.replace('Después, un diagnóstico gratuito de 30 minutos. Sin costo y sin compromiso de contratación.', 'Después, un diagnóstico personalizado de 30 minutos. Sin costo y sin compromiso de contratación.')
# tarjetas de "¿Tu esfuerzo se nota?": mismos textos, enlaces a las páginas nuevas
M = M.replace('href="/servicios/redes-sociales-google/">Mejorar mi presencia', 'href="/servicios/sitios-web/">Mejorar mi presencia')
M = M.replace('href="/servicios/asistente-whatsapp-ia/">Ver cómo responde un asistente', 'href="/servicios/automatizaciones/">Ver cómo responde un asistente')
# servicios: mismo bloque de 3 tarjetas, con la oferta nueva
svc = re.search(r'<section class="section"><div class="wrap"><div class="section-heading"><div><h2>Marketing digital.*?</section>', M, re.S).group(0)
nuevo = svc
nuevo = nuevo.replace('Marketing digital, páginas web y asistentes con IA,<br/>a la medida de tu negocio.', 'Sitios web y automatizaciones,<br/>a la medida de tu negocio.')
nuevo = nuevo.replace('Primero entendemos qué te frena; después elegimos el servicio. Puedes empezar por uno solo.', 'Puedes empezar por la primera y subir cuando tu negocio lo pida. En el diagnóstico te decimos por dónde conviene empezar.')
PEND = '<p><span class="pendiente">[Precio desde: por confirmar con el catálogo v7.0]</span></p>'
nuevo = nuevo.replace('<span class="number">Redes sociales y ficha de Google</span><h3>Haz visible lo que hace único a tu negocio.</h3><p>Un plan de 3 meses para tus redes y tu ficha de Google, para que te encuentren cuando buscan lo que ofreces.</p><a class="text-link" href="/servicios/redes-sociales-google/">Conocer Visibilidad</a><a class="text-link" href="/diagnostico-gratuito/#autodiagnostico">Hacer mi autodiagnóstico gratis</a>',
                      f'<span class="number">01 · Arranque</span><h3>Sitio web desde estrategia</h3><p>Primero definimos contigo a quién le vendes y qué tiene que pasar en tu página. Después la construimos para que te escriban.</p>{PEND}<a class="text-link" href="/servicios/sitios-web/">Ver qué incluye</a>')
nuevo = nuevo.replace('<span class="number">Página web</span><h3>Que te entiendan y te escriban.</h3><p>Una página que explica con claridad lo que haces, tus precios y cómo pedir, y lleva a tus clientes a tu WhatsApp.</p><a class="text-link" href="/servicios/sitios-web/">Conocer Web</a><a class="text-link" href="/servicios/sitios-web/#tipos">Ver tipos de página y precios</a>',
                      f'<span class="number">02 · Crecimiento</span><h3>Webs automatizadas</h3><p>Tu sitio, con atención o citas automáticas y un calendario editorial de 3 meses para tus redes.</p>{PEND}<a class="text-link" href="/servicios/webs-automatizadas/">Ver qué incluye</a>')
nuevo = nuevo.replace('<span class="number">Asistente de WhatsApp con IA</span><h3>Que ningún cliente se quede sin respuesta.</h3><p>Un asistente con IA contesta a tus clientes a cualquier hora en WhatsApp, Instagram o Facebook. Cuando hace falta una persona, le pasa la conversación a tu equipo.</p><a class="text-link" href="/servicios/asistente-whatsapp-ia/">Conocer Asistentes de IA</a><a class="text-link" href="/#calculadora">Calcular cuántos clientes pierdo</a>',
                      f'<span class="number">03 · Acompañamiento mensual</span><h3>Automatizaciones</h3><p>Respuestas en WhatsApp y redes, citas con recordatorio y más, funcionando y vigiladas cada mes.</p>{PEND}<a class="text-link" href="/servicios/automatizaciones/">Ver qué incluye</a>')
M = M.replace(svc, nuevo)
# calculadora: mismo bloque, textos de la calculadora nueva
M = M.replace('<h2>¿Cuántos clientes pierdes por no responder a tiempo?</h2><p>Pon los números de tu negocio y mira cuántos clientes y cuánto dinero podrías estar dejando ir cada mes por mensajes que no se responden a tiempo. Si quieres, te lo enviamos por WhatsApp junto con un plan para no perderlos.</p><p><a class="text-link" href="/servicios/asistente-whatsapp-ia/">Conocer cómo responde un asistente con IA</a></p>',
              '<h2>¿Cuánto pierdes por no responder a tiempo?</h2><p>Pon los números de tu negocio y mira cuánto dinero y cuántas horas podrías estar dejando ir cada mes. Después ves cómo evitarlo y, si quieres, te enviamos tu resultado por WhatsApp.</p><p><a class="text-link" href="/servicios/automatizaciones/">Conocer las automatizaciones</a></p>')
M = M.replace('<div class="calc-app" id="calc-app">', f'<div class="calc-app" data-agenda="{AGENDA}" id="calc-app">')
# diagnóstico: de gratuito de 10 preguntas a personalizado sin costo (agenda), mismos bloques
M = M.replace('En el diagnóstico gratuito platicamos 30 minutos sobre tu negocio y revisamos lo que ven tus clientes: tu ficha de Google, tus redes, tu sitio y qué tan rápido respondes.',
              'En el diagnóstico personalizado sin costo platicamos 30 minutos sobre tu negocio y revisamos lo que ven tus clientes: tu ficha de Google, tus redes, tu sitio y qué tan rápido respondes.')
M = M.replace('<p class="diag-steps">Así funciona: respondes 10 preguntas → agendamos → platicamos 30 minutos → te damos una recomendación.</p>',
              '<p class="diag-steps">Así funciona: calculas lo que pierdes o nos escribes → agendamos → platicamos 30 minutos → te damos una recomendación.</p>')
M = M.replace('<a class="button dark" href="/diagnostico-gratuito/#autodiagnostico">Hacer mi autodiagnóstico gratis</a>', f'<a class="button dark" data-evento="agendar" href="{AGENDA}">Agendar mi diagnóstico sin costo</a>')
M = M.replace('<p class="eyebrow blue">En la llamada gratuita</p><h3>Qué revisamos contigo.</h3>', '<p class="eyebrow blue">En el diagnóstico</p><h3>Qué revisamos contigo.</h3>')
# guías: las 3 piezas nuevas del plan, en las mismas tarjetas
g = re.search(r'<div class="cards" id="home-articles">.*?</div></div></section>', M, re.S).group(0)
M = M.replace(g, '''<div class="cards" id="home-articles"><article class="card blog-card" data-category="Automatización"><span class="category">Automatización</span><h3>Qué automatizar primero en tu negocio</h3><p>Cómo encontrar la tarea que más dinero o tiempo te cuesta y empezar por ahí, sin gastar de más.</p><a class="text-link" href="/blog/que-automatizar-primero-en-tu-negocio/">Leer la guía</a></article><article class="card blog-card" data-category="Precios"><span class="category">Precios</span><h3>¿Cuánto cuesta una página web o una automatización?</h3><p>Rangos de precio en México, qué debe incluir cada cotización y los costos que vienen después.</p><a class="text-link" href="/blog/cuanto-cuesta-pagina-web-negocio/">Leer la guía</a></article><article class="card blog-card" data-category="Decidir"><span class="category">Decidir</span><h3>Cómo elegir a quién contratar</h3><p>Siete preguntas para comparar proveedores y no pagar por algo que no te sirve.</p><a class="text-link" href="/blog/como-elegir-a-quien-contratar-pagina-web/">Leer la guía</a></article></div></div></section>''')
# franja final
M = re.sub(r'<section class="cta-band">.*?</section>',
           f'<section class="cta-band"><div>{CTA_H2}<p>Calcula en un minuto lo que se te va cada mes y, si quieres, agenda tu diagnóstico personalizado sin costo.</p></div><a class="button yellow" href="/#calculadora">Calcular cuánto pierdo</a><p class="cta-alt">¿Prefieres platicar? <a href="{WA}" rel="noopener noreferrer" target="_blank">Escríbenos por WhatsApp</a></p></section>', M, flags=re.S)
M = re.sub(r'<form data-netlify="true" hidden="" method="POST" name="calculadora-foco-digital".*?</form>',
           '<form data-netlify="true" hidden="" method="POST" name="calculadora-foco-digital" netlify-honeypot="bot-field"><input name="mensajes_semana"/><input name="tarde_de_10"/><input name="compran_de_10"/><input name="ticket_promedio"/><input name="horas_semana"/><input name="valor_hora"/><input name="mensajes_perdidos_mes"/><input name="estimacion_mes"/><input name="horas_perdidas_mes"/><input name="dinero_horas_mes"/><input name="whatsapp"/><input name="privacyConsent"/><input name="bot-field"/></form>', M, flags=re.S)
M = estudio(M)


def aplicar(path):
    t = path.read_text()
    if path == R / 'index.html':
        t = re.sub(r'<main id="contenido">.*?</main>', lambda m: M, t, flags=re.S)
        t = re.sub(r'<title>.*?</title>', '<title>Estudio de marketing digital en CDMX con IA | Estudio Foco Digital</title>', t)
        t = t.replace('og:title"', 'og:title"')
        t = re.sub(r'(<meta content=")[^"]*("(?: property="og:title"))', r'\1Estudio de marketing digital en CDMX con IA | Estudio Foco Digital\2', t)
        desc = 'Estudio de marketing digital e IA en CDMX: que te encuentren en Google y en redes, y que ningún mensaje de WhatsApp se quede sin respuesta.'
        t = re.sub(r'(<meta content=")[^"]*(" name="description")', r'\1' + desc + r'\2', t)
        t = re.sub(r'(<meta content=")[^"]*(" property="og:description")', r'\1' + desc + r'\2', t)
    soup = BeautifulSoup(t, 'html.parser')
    h = soup.select_one('header.site-header')
    if h:
        h.replace_with(BeautifulSoup(HEADER, 'html.parser'))
    for el in soup.select('.header-axes'):
        if el.find_previous('header', class_='site-header') is None or True:
            pass
    f = soup.find('footer')
    if f:
        f.replace_with(BeautifulSoup(FOOTER, 'html.parser'))
    out = str(soup)
    # el pie y la cabecera traen su propio .header-axes: quitar duplicados
    out = re.sub(r'(<div aria-label="Empieza aquí" class="header-axes">.*?</div>)(?=.*<div aria-label="Empieza aquí" class="header-axes">)', '', out, count=1, flags=re.S) if out.count('class="header-axes"') > 1 else out
    out = CTA_H2_VIEJO.sub(CTA_H2, out)
    out = out.replace('og-estudio-foco-digital.jpg', 'og-foco-digital.jpg')
    out = out.replace('"alternateName": "Foco Digital"', '"alternateName": "Foco Digital"')
    path.write_text(out)


for p in sorted(R.rglob('index.html')):
    aplicar(p)
print('listo')
