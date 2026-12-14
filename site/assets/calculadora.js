/* Calculadora de Estudio Foco Digital: lo que pierdes, cómo evitarlo y siguiente paso.
   La cuenta se hace en el navegador y no se guarda ni se envía nada.
   El resultado solo sale del navegador si la persona decide mandarlo por WhatsApp. */
(() => {
  const mount = document.querySelector('#calc-app');
  if (!mount) return;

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
        <p class="calc-alt"><a id="calc-wa" href="https://wa.me/${WA}" rel="noopener noreferrer" target="_blank">O mándanos tu resultado por WhatsApp</a></p>
        <p class="calc-note">Tu resultado solo nos llega si tú lo envías por WhatsApp. Lo usamos para responderte, conforme a nuestro <a href="/privacidad/">aviso de privacidad</a>.</p>
      </div>
    </div>`;

  const $ = (sel) => mount.querySelector(sel);
  const inputs = {
    mensajes: $('#calc-mensajes'), tarde: $('#calc-tarde'), compran: $('#calc-compran'),
    ticket: $('#calc-ticket'), horas: $('#calc-horas'),
  };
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

    const texto = `Hola, usé la calculadora del Estudio Foco Digital. Recibo ${mensajes} mensajes a la semana; calculé ${money.format(mes)} al mes que se me podrían ir y ${horasMes} horas al mes de trabajo repetido. Quiero agendar mi diagnóstico.`;
    $('#calc-wa').href = `https://wa.me/${WA}?text=${encodeURIComponent(texto)}`;
    ultimo = { mes, horasMes };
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

  calcular();
})();
