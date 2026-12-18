/* Calculadora de Estudio Foco Digital: lo que pierdes, cómo evitarlo y siguiente paso.
   La cuenta se hace en el navegador y no se guarda nada en el dispositivo.
   El resultado se envía a Netlify Forms solo si la persona escribe su WhatsApp y acepta el aviso de privacidad. */
(() => {
  const mount = document.querySelector('#calc-app');
  if (!mount) return;

  const FORM = 'calculadora-foco-digital';
  const WA = '525618765291';
  const AGENDA = mount.dataset.agenda || '/diagnostico-gratuito/#agendar';
  const SEMANAS_POR_MES = 4.3;
  const money = new Intl.NumberFormat('es-MX', { style: 'currency', currency: 'MXN', maximumFractionDigits: 0 });
  const num = new Intl.NumberFormat('es-MX', { maximumFractionDigits: 0 });
  const evento = (nombre) => { if (typeof window.gtag === 'function') window.gtag('event', nombre, { ubicacion: location.pathname }); };

  // Servicios que sugiere el paso 2. Los precios salen del Catálogo v7.0 (pendiente).
  const SERVICIOS = {
    atencion: {
      nombre: 'Atención a clientes',
      texto: 'Responde al momento, también fuera de horario, las preguntas que se repiten, y te pasa la conversación cuando hace falta una persona.',
      precio: '[Precio desde: por confirmar con el catálogo v7.0]',
      url: '/servicios/automatizaciones/#atencion',
    },
    citas: {
      nombre: 'Citas con recordatorio',
      texto: 'Tus clientes eligen su horario y reciben un recordatorio, sin que tú agendes a mano.',
      precio: '[Precio desde: por confirmar con el catálogo v7.0]',
      url: '/servicios/automatizaciones/#citas',
    },
  };

  const range = (id, label, min, max, step, value, unidad) =>
    `<div class="calc-field"><label for="${id}"><span>${label}</span><output id="${id}-out" for="${id}">${value}${unidad || ''}</output></label>` +
    `<input id="${id}" name="${id}" type="range" min="${min}" max="${max}" step="${step}" value="${value}"></div>`;

  mount.innerHTML = `
    <div class="calc-shell">
      <h3 class="calc-step-title">1. Lo que pierdes</h3>
      ${range('calc-mensajes', 'Mensajes que recibes a la semana', 5, 300, 5, 40)}
      ${range('calc-tarde', 'De cada 10, ¿cuántos contestas tarde o no contestas?', 0, 10, 1, 3)}
      ${range('calc-compran', 'De cada 10 que preguntan, ¿cuántos te compran?', 0, 10, 1, 3)}
      <div class="calc-field">
        <label for="calc-ticket"><span>¿Cuánto vale en promedio una venta o una cita? (pesos)</span></label>
        <input id="calc-ticket" name="calc-ticket" type="number" inputmode="numeric" min="0" step="50" value="500">
      </div>
      ${range('calc-horas', 'Horas a la semana contestando lo mismo o agendando a mano', 0, 40, 1, 5, ' h')}
      <div class="calc-result" aria-live="polite">
        <p class="calc-label" id="calc-label">Ejemplo con números de muestra. Pon los tuyos: cada mes se te podrían ir</p>
        <p class="calc-amount" id="calc-mes">$0</p>
        <p class="calc-hours" id="calc-horas-mes">0 horas</p>
        <p class="calc-detail" id="calc-cuenta"></p>
        <p class="calc-note">Estimación orientativa con tus datos.</p>
      </div>
      <button class="button dark calc-next" type="button" id="calc-ver">Ver cómo evitarlo</button>
      <div class="calc-solution" id="calc-solucion" hidden tabindex="-1">
        <h3 class="calc-step-title">2. Cómo evitarlo</h3>
        <div id="calc-servicios"></div>
        <h3 class="calc-step-title">3. Siguiente paso</h3>
        <p>En el diagnóstico personalizado sin costo revisamos tu caso y te decimos qué conviene resolver primero.</p>
        <a class="button yellow" id="calc-agendar" href="${AGENDA}">Agendar mi diagnóstico sin costo</a>
        <form class="calc-form" name="${FORM}" method="POST" novalidate>
          <input type="hidden" name="form-name" value="${FORM}">
          <p hidden><label>No completar <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
          <label for="calc-whatsapp">O recibe este cálculo y un plan para no perder esos mensajes</label>
          <input id="calc-whatsapp" name="whatsapp" type="tel" inputmode="numeric" autocomplete="tel" maxlength="14" placeholder="Tu WhatsApp, 10 dígitos">
          <label class="calc-consent"><input id="calc-consent" name="privacyConsent" type="checkbox" value="sí">
            <span>Leí el <a href="/privacidad/">aviso de privacidad</a> y acepto que me envíen mi resultado por WhatsApp.</span></label>
          <p class="calc-error" id="calc-error" role="alert"></p>
          <button class="button yellow" type="submit" disabled>Enviarme mi resultado</button>
        </form>
        <div class="calc-done" hidden tabindex="-1">
          <p class="calc-title">Listo. Te escribimos por WhatsApp.</p>
          <p>Si prefieres no esperar, mándanos tu resultado ahora y lo revisamos contigo.</p>
          <a class="button yellow" id="calc-wa" href="#" rel="noopener noreferrer" target="_blank">Abrir WhatsApp</a>
        </div>
      </div>
    </div>`;

  const $ = (sel) => mount.querySelector(sel);
  const inputs = {
    mensajes: $('#calc-mensajes'), tarde: $('#calc-tarde'), compran: $('#calc-compran'),
    ticket: $('#calc-ticket'), horas: $('#calc-horas'),
  };
  const form = $('.calc-form');
  const phone = $('#calc-whatsapp');
  const consent = $('#calc-consent');
  const submit = form.querySelector('button[type="submit"]');
  const error = $('#calc-error');
  let ultimo = null;
  let iniciada = false;

  function tarjeta(s) {
    return `<div class="calc-service"><p class="calc-service-name">${s.nombre}</p><p>${s.texto}</p>` +
      `<p class="calc-price">${s.precio}</p><a class="text-link" href="${s.url}">Qué incluye</a></div>`;
  }

  function calcular() {
    const mensajes = Number(inputs.mensajes.value) || 0;
    const tarde = Number(inputs.tarde.value) || 0;
    const compran = Number(inputs.compran.value) || 0;
    const ticket = Math.max(0, Number(inputs.ticket.value) || 0);
    const horas = Number(inputs.horas.value) || 0;
    const perdidos = Math.round(mensajes * SEMANAS_POR_MES * tarde / 10);
    const ventas = Math.round(perdidos * compran / 10);
    const mes = ventas * ticket;
    const horasMes = Math.round(horas * SEMANAS_POR_MES);
    $('#calc-mensajes-out').value = mensajes;
    $('#calc-tarde-out').value = tarde;
    $('#calc-compran-out').value = compran;
    $('#calc-horas-out').value = `${horas} h`;
    $('#calc-mes').textContent = money.format(mes);
    $('#calc-horas-mes').textContent = `y ${num.format(horasMes)} ${horasMes === 1 ? 'hora' : 'horas'} de trabajo repetido`;
    $('#calc-cuenta').textContent =
      `La cuenta: ${num.format(perdidos)} mensajes al mes sin respuesta a tiempo × ${compran} de cada 10 compran = ${num.format(ventas)} ${ventas === 1 ? 'venta' : 'ventas'} × ${money.format(ticket)} = ${money.format(mes)}. ` +
      `Horas: ${horas} a la semana × 4.3 semanas = ${num.format(horasMes)} al mes.`;

    // Paso 2: solo con las 5 respuestas. Dinero perdido (preguntas 1 a 4): atención a clientes.
    // Horas de trabajo repetido (pregunta 5): citas con recordatorio. Si hay ambas, se muestran las dos.
    const sugeridos = [];
    if (mes > 0) sugeridos.push(SERVICIOS.atencion);
    if (horasMes > 0) sugeridos.push(SERVICIOS.citas);
    $('#calc-servicios').innerHTML = sugeridos.length
      ? sugeridos.map(tarjeta).join('')
      : '<p>Con estos números no vemos pérdidas. Si aun así algo te frena, platiquemos en el diagnóstico.</p>';

    ultimo = { mensajes, tarde, compran, ticket, horas, perdidos, ventas, mes, horasMes };
  }

  Object.values(inputs).forEach((el) => el.addEventListener('input', () => {
    if (!iniciada) { iniciada = true; evento('calculadora_inicio'); $('#calc-label').textContent = 'Con tus números, cada mes se te podrían ir'; }
    calcular();
  }));
  $('#calc-ver').addEventListener('click', () => {
    const sol = $('#calc-solucion');
    sol.hidden = false;
    $('#calc-ver').hidden = true;
    sol.focus();
    evento('calculadora_fin');
  });
  $('#calc-agendar').addEventListener('click', () => evento('clic_agendar'));

  const telefono = () => phone.value.replace(/\D/g, '');
  const validar = () => { submit.disabled = !(consent.checked && telefono().length === 10); };
  phone.addEventListener('input', () => { error.textContent = ''; validar(); });
  consent.addEventListener('change', validar);

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (telefono().length !== 10) { error.textContent = 'Escribe tu WhatsApp a 10 dígitos.'; phone.focus(); return; }
    if (!consent.checked) { error.textContent = 'Para enviarte el resultado necesitamos que aceptes el aviso de privacidad.'; consent.focus(); return; }
    submit.disabled = true;
    submit.textContent = 'Enviando…';
    const body = new URLSearchParams({
      'form-name': FORM,
      'bot-field': form.querySelector('[name="bot-field"]').value,
      mensajes_semana: ultimo.mensajes,
      tarde_de_10: ultimo.tarde,
      compran_de_10: ultimo.compran,
      ticket_promedio: ultimo.ticket,
      horas_semana: ultimo.horas,
      mensajes_perdidos_mes: ultimo.perdidos,
      estimacion_mes: ultimo.mes,
      horas_perdidas_mes: ultimo.horasMes,
      whatsapp: telefono(),
      privacyConsent: 'sí',
    });
    try {
      const res = await fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: body.toString() });
      if (!res.ok) throw new Error(String(res.status));
      evento('calculadora_envio');
      const texto = `Hola, usé la calculadora del Estudio Foco Digital. Recibo ${ultimo.mensajes} mensajes a la semana; calculé ${money.format(ultimo.mes)} al mes que se me podrían ir y ${ultimo.horasMes} horas al mes de trabajo repetido. Quiero revisar cómo evitarlo.`;
      $('#calc-wa').href = `https://wa.me/${WA}?text=${encodeURIComponent(texto)}`;
      form.hidden = true;
      const done = $('.calc-done');
      done.hidden = false;
      done.focus();
    } catch (e) {
      error.textContent = 'No pudimos enviar tu resultado. Inténtalo de nuevo o escríbenos por WhatsApp al 56 1876 5291.';
      submit.textContent = 'Enviarme mi resultado';
      validar();
    }
  });

  calcular();
})();
