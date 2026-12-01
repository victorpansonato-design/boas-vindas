/* =====================================================================
   bv.js — comportamentos dos tópicos do card Boas-vindas (UniAnchieta)
   Sem dependências. Funciona dentro do iframe do Brightspace e no clone.
   Documentação: .claude/skills/ava-brightspace/references/componentes.md
   ===================================================================== */
(function () {
  'use strict';

  var doc = document;
  var raiz = doc.documentElement;
  var noIframe = window.parent !== window;
  var FUSO_BRASILIA = 'America/Sao_Paulo';

  /* ---------- utilidades ---------- */
  function $all(sel, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(sel)); }
  function guardar(chave, valor) { try { localStorage.setItem('bv:' + chave, JSON.stringify(valor)); } catch (e) {} }
  function ler(chave, padrao) { try { var v = localStorage.getItem('bv:' + chave); return v ? JSON.parse(v) : padrao; } catch (e) { return padrao; } }
  function postar(msg) { if (noIframe) { try { window.parent.postMessage(msg, '*'); } catch (e) {} } }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function baixar(nome, tipo, conteudo) {
    var blob = new Blob([conteudo], { type: tipo });
    var url = URL.createObjectURL(blob);
    var a = doc.createElement('a');
    a.href = url; a.download = nome; doc.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 1000);
  }
  function hora(data, fuso) {
    try { return new Intl.DateTimeFormat('pt-BR', { hour: '2-digit', minute: '2-digit', timeZone: fuso }).format(data).replace(':00', 'h').replace(':', 'h'); }
    catch (e) { return pad(data.getHours()) + 'h' + (data.getMinutes() ? pad(data.getMinutes()) : ''); }
  }
  function fusoDiferente() {
    try { return Intl.DateTimeFormat().resolvedOptions().timeZone !== FUSO_BRASILIA && new Date().getTimezoneOffset() !== 180; }
    catch (e) { return false; }
  }

  /* ---------- 1. Altura do iframe (mesmo protocolo LTI do Brightspace) ---------- */
  /* mede o fim real do conteúdo (nunca documentElement.scrollHeight, que não diminui) */
  function alturaConteudo() {
    var m = doc.querySelector('.bv-topico') || doc.body;
    var estilo = window.getComputedStyle(doc.body);
    return Math.ceil(m.getBoundingClientRect().bottom + (window.scrollY || 0) + parseFloat(estilo.paddingBottom || 0) + 2);
  }
  var ultimaAltura = 0;
  function avisarAltura() {
    var h = alturaConteudo();
    if (Math.abs(h - ultimaAltura) < 2) return;
    ultimaAltura = h;
    postar(JSON.stringify({ subject: 'lti.frameResize', height: h }));
  }
  if ('ResizeObserver' in window) { new ResizeObserver(avisarAltura).observe(doc.querySelector('.bv-topico') || doc.body); }
  window.addEventListener('load', avisarAltura);

  /* ---------- 2. Configuração vinda do clone / modo revisão ---------- */
  function mostrarPendencias(ligar) { raiz.classList.toggle('bv-mostrar-pendencias', !!ligar); }
  if (/[?&]pendencias=1/.test(location.search) || !noIframe) mostrarPendencias(true);
  /* modalidade: vem do clone (mensagem), da URL (?modalidade=ead) ou do empacotador (<html data-modalidade>) */
  var modUrl = (location.search.match(/[?&]modalidade=(presencial|hibrido|ead)/) || [])[1];
  if (modUrl) raiz.setAttribute('data-modalidade', modUrl);
  window.addEventListener('message', function (ev) {
    var d = ev.data;
    if (typeof d === 'string') { try { d = JSON.parse(d); } catch (e) { return; } }
    if (d && d.bv === 'config') {
      mostrarPendencias(d.pendencias);
      if (d.modalidade) { raiz.setAttribute('data-modalidade', d.modalidade); avisarAltura(); }
    }
  });

  /* ---------- 3. Arte que ainda não existe: some sem quebrar o layout ---------- */
  $all('img[data-bv-arte]').forEach(function (img) {
    function falhou() { img.classList.add('bv-falhou'); }
    if (img.complete && img.naturalWidth === 0) falhou();
    img.addEventListener('error', falhou);
  });

  /* ---------- 3b. Movimento: expansões fluidas (altura animada, nunca "teletransporte") ---------- */
  var reduzir = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var EASE = 'cubic-bezier(.2, .7, .2, 1)';
  function duracao(dh) { return Math.min(520, 240 + Math.abs(dh) * 0.35); }
  function acompanharIframe(el, anim) {
    var t0 = performance.now();
    (function passo() { avisarAltura(); if (el._bvAnim === anim && performance.now() - t0 < 1000) window.requestAnimationFrame(passo); })();
  }
  function animarAltura(el, mudar) {
    if (reduzir || !el.animate) { mudar(); avisarAltura(); return; }
    if (el._bvAnim) el._bvAnim.cancel();
    var h0 = el.getBoundingClientRect().height;
    mudar();
    var h1 = el.getBoundingClientRect().height;
    if (Math.abs(h1 - h0) < 1) { avisarAltura(); return; }
    el.style.overflow = 'hidden';
    var a = el._bvAnim = el.animate([{ height: h0 + 'px' }, { height: h1 + 'px' }], { duration: duracao(h1 - h0), easing: EASE });
    a.onfinish = function () { el.style.overflow = ''; el._bvAnim = null; avisarAltura(); };
    a.oncancel = function () { el.style.overflow = ''; };
    acompanharIframe(el, a);
  }
  function surgir(el) {
    if (!reduzir && el && el.animate) el.animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 320, easing: EASE });
  }

  /* Sanfonas (<details>): abre e fecha animando a altura */
  $all('details.bv-sanfona').forEach(function (d) {
    var sum = d.querySelector('summary');
    if (!sum) return;
    sum.addEventListener('click', function (e) {
      if (reduzir || !d.animate) return;
      e.preventDefault();
      if (d._bvAnim) d._bvAnim.cancel();
      var inicio = d.getBoundingClientRect().height, fim, abrindo = !d.open || d.classList.contains('bv-fechando');
      d.classList.remove('bv-fechando');
      if (abrindo) {
        d.open = true;
        fim = d.getBoundingClientRect().height;
        surgir(d.querySelector('.bv-sanfona__corpo'));
      } else {
        fim = sum.getBoundingClientRect().height + (d.offsetHeight - d.clientHeight);
        d.classList.add('bv-fechando');
      }
      var a = d._bvAnim = d.animate([{ height: inicio + 'px' }, { height: fim + 'px' }], { duration: duracao(fim - inicio), easing: EASE });
      a.onfinish = function () { if (!abrindo) { d.open = false; d.classList.remove('bv-fechando'); } d._bvAnim = null; avisarAltura(); };
      acompanharIframe(d, a);
    });
  });

  /* ---------- 4. Abas ---------- */
  $all('[data-bv-abas]').forEach(function (grupo) {
    var botoes = $all('[role="tab"]', grupo);
    var chave = grupo.getAttribute('data-bv-abas');
    function ativar(btn, foco, inicial) {
      var trocar = function () {
        botoes.forEach(function (b) {
          var sel = b === btn;
          b.setAttribute('aria-selected', sel);
          b.tabIndex = sel ? 0 : -1;
          var painel = doc.getElementById(b.getAttribute('aria-controls'));
          if (painel) painel.hidden = !sel;
        });
      };
      if (inicial) trocar();
      else { animarAltura(grupo, trocar); surgir(doc.getElementById(btn.getAttribute('aria-controls'))); }
      if (foco) btn.focus();
      if (chave) guardar('aba:' + chave, btn.id);
      avisarAltura();
    }
    botoes.forEach(function (b, i) {
      b.addEventListener('click', function () { ativar(b); });
      b.addEventListener('keydown', function (e) {
        var n = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (n) { e.preventDefault(); ativar(botoes[(i + n + botoes.length) % botoes.length], true); }
      });
    });
    var salvo = chave && doc.getElementById(ler('aba:' + chave, ''));
    ativar(salvo && botoes.indexOf(salvo) > -1 ? salvo : botoes[0], false, true);
  });

  /* ---------- 5. Trilho deslizável com pontos (iniciado no fim, depois da agenda) ---------- */
  function iniciarTrilhos() { $all('.bv-trilho-cartoes').forEach(function (trilho) {
    var lista = trilho.querySelector('.bv-trilho-cartoes__lista');
    var itens = Array.prototype.slice.call(lista.children);
    var pontos = doc.createElement('div');
    pontos.className = 'bv-trilho-cartoes__pontos';
    itens.forEach(function (item, i) {
      var b = doc.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', 'Ir para o item ' + (i + 1) + ' de ' + itens.length);
      b.addEventListener('click', function () { lista.scrollTo({ left: item.offsetLeft - lista.offsetLeft - 16, behavior: 'smooth' }); });
      pontos.appendChild(b);
    });
    trilho.appendChild(pontos);
    function atualizar() {
      var atual = 0, menor = Infinity;
      itens.forEach(function (item, i) { var d = Math.abs(item.offsetLeft - lista.offsetLeft - 16 - lista.scrollLeft); if (d < menor) { menor = d; atual = i; } });
      $all('button', pontos).forEach(function (b, i) { b.setAttribute('aria-current', i === atual); });
    }
    lista.addEventListener('scroll', function () { window.requestAnimationFrame(atualizar); }, { passive: true });
    atualizar();
  }); }

  /* ---------- 6. Seletor (pergunta → resposta) ---------- */
  $all('[data-bv-seletor]').forEach(function (sel) {
    var botoes = $all('[data-alvo]', sel);
    botoes.forEach(function (b) {
      b.setAttribute('aria-pressed', 'false');
      b.addEventListener('click', function () {
        animarAltura(sel, function () {
          botoes.forEach(function (o) {
            var ativo = o === b;
            o.setAttribute('aria-pressed', ativo);
            var alvo = doc.getElementById(o.getAttribute('data-alvo'));
            if (alvo) alvo.hidden = !ativo;
          });
        });
        var alvo = doc.getElementById(b.getAttribute('data-alvo'));
        if (alvo) { surgir(alvo); alvo.setAttribute('tabindex', '-1'); alvo.focus({ preventScroll: true }); }
        avisarAltura();
      });
    });
  });

  /* ---------- 7. Calendário: .ics e Google Agenda ---------- */
  function utc(d) { return d.getUTCFullYear() + pad(d.getUTCMonth() + 1) + pad(d.getUTCDate()) + 'T' + pad(d.getUTCHours()) + pad(d.getUTCMinutes()) + '00Z'; }
  function escIcs(t) { return String(t || '').replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\n/g, '\\n'); }
  function ics(ev) {
    var fim = new Date(ev.inicio.getTime() + (ev.duracao || 60) * 60000);
    var linhas = [
      'BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//UniAnchieta//Boas-vindas//PT-BR', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
      'BEGIN:VEVENT',
      'UID:' + (ev.uid || Date.now()) + '@boas-vindas.unianchieta',
      'DTSTAMP:' + utc(new Date()),
      'DTSTART:' + utc(ev.inicio), 'DTEND:' + utc(fim),
      'SUMMARY:' + escIcs(ev.titulo),
      'DESCRIPTION:' + escIcs(ev.descricao),
      'LOCATION:' + escIcs(ev.local || '')
    ];
    if (ev.rrule) linhas.push('RRULE:' + ev.rrule);
    linhas.push('BEGIN:VALARM', 'TRIGGER:-PT30M', 'ACTION:DISPLAY', 'DESCRIPTION:' + escIcs(ev.titulo), 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR');
    return linhas.join('\r\n');
  }
  function linkGoogle(ev) {
    var fim = new Date(ev.inicio.getTime() + (ev.duracao || 60) * 60000);
    var p = 'action=TEMPLATE&text=' + encodeURIComponent(ev.titulo) + '&dates=' + utc(ev.inicio) + '/' + utc(fim) +
      '&details=' + encodeURIComponent(ev.descricao || '') + '&location=' + encodeURIComponent(ev.local || '');
    if (ev.rrule) p += '&recur=' + encodeURIComponent('RRULE:' + ev.rrule);
    return 'https://calendar.google.com/calendar/render?' + p;
  }
  doc.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-bv-ics]');
    if (!b) return;
    e.preventDefault();
    var ev = JSON.parse(b.getAttribute('data-bv-ics'));
    ev.inicio = new Date(ev.inicio);
    baixar((ev.arquivo || 'evento') + '.ics', 'text/calendar;charset=utf-8', ics(ev));
  });

  /* ---------- 8. Agenda dos Sábados ao vivo ---------- */
  var ICONES = { calendar: 'calendar-dots', time: 'clock', 'profile-default': 'user-circle', lock: 'lock-simple', 'online-rooms': 'video-camera', 'file-video': 'film-strip', download: 'download-simple' };
  var MESES = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'];
  function esc(t) { var d = doc.createElement('div'); d.textContent = t == null ? '' : String(t); return d.innerHTML; }
  function icone(id) { return '<svg class="bv-i" aria-hidden="true"><use href="../_compartilhado/icones.svg#' + (ICONES[id] || id) + '"></use></svg>'; }
  function pend(texto, motivo) { return motivo ? '<span class="bv-pendente" data-pendente="' + esc(motivo) + '">' + esc(texto) + '</span>' : esc(texto); }

  $all('[data-bv-agenda]').forEach(function (agenda) {
    var fonte = doc.getElementById(agenda.getAttribute('data-bv-agenda'));
    if (!fonte) return;
    var dados = JSON.parse(fonte.textContent);
    var agora = window.BV_AGORA ? new Date(window.BV_AGORA) : new Date();
    var duracao = dados.duracaoMin || 60;
    var proximo = null;
    var html = '';

    dados.encontros.forEach(function (en) {
      if (en.pausa) { html += '<p class="bv-encontro__pausa" role="listitem">' + esc(en.pausa) + '</p>'; return; }
      var inicio = new Date(en.inicio);
      var fim = new Date(inicio.getTime() + duracao * 60000);
      var mesmoDia = inicio.toDateString() === agora.toDateString();
      var estado = agora > fim ? 'encerrado' : (mesmoDia ? 'hoje' : 'futuro');
      if (!proximo && agora <= fim) { proximo = en; if (estado === 'futuro') estado = 'proximo'; }
      var aoVivo = agora >= new Date(inicio.getTime() - 10 * 60000) && agora <= fim;
      var horaTxt = en.horarioDefinido === false ? 'Horário a definir' : hora(inicio, FUSO_BRASILIA) + ' (horário de Brasília)';
      var horaLocal = en.horarioDefinido !== false && fusoDiferente() ? ' · no seu fuso: ' + hora(inicio) : '';
      var evento = { titulo: 'Sábado ao vivo: ' + en.tema, inicio: en.inicio, duracao: duracao, descricao: en.tema + (en.especialista ? ' — com ' + en.especialista : '') + '\nPelo Google Meet. Entre com seu RA@escolas.anchieta.br.\n' + (en.meet || ''), local: en.meet || 'Google Meet', uid: 'sabado-' + en.inicio.slice(0, 10), arquivo: 'sabado-ao-vivo-' + en.inicio.slice(0, 10) };

      var botoes = '';
      if (estado === 'encerrado') {
        botoes = en.gravacao
          ? '<a class="bv-botao" href="' + esc(en.gravacao) + '" target="_blank" rel="noopener">' + icone('file-video') + 'Ver gravação</a>'
          : '<span class="bv-chip bv-chip--neutro">' + icone('time') + 'Gravação disponível em breve</span>';
      } else {
        var meetAtivo = aoVivo && en.meet;
        botoes =
          (meetAtivo
            ? '<a class="bv-botao bv-botao--amarelo" href="' + esc(en.meet) + '" target="_blank" rel="noopener">' + '<img class="bv-marca-mini" src="../_compartilhado/img/marcas/google-meet.svg" alt="">Entrar no Meet</a>'
            : '<span class="bv-botao" aria-disabled="true" title="O botão é liberado 10 minutos antes do início">' + icone('lock') + 'Meet abre no dia</span>') +
          (en.horarioDefinido === false ? '' :
            '<a class="bv-botao bv-botao--sec" href="' + linkGoogle({ titulo: evento.titulo, inicio: inicio, duracao: duracao, descricao: evento.descricao, local: evento.local }) + '" target="_blank" rel="noopener">' + icone('calendar') + 'Google Agenda</a>' +
            '<button type="button" class="bv-botao bv-botao--sec" data-bv-ics=\'' + esc(JSON.stringify(evento)).replace(/'/g, '&#39;') + '\'>' + icone('download') + 'Outra agenda (.ics)</button>');
      }

      html +=
        '<article class="bv-encontro" role="listitem" data-estado="' + estado + '">' +
          '<div class="bv-encontro__data" aria-hidden="true"><span class="bv-mes">' + MESES[inicio.getMonth()] + '</span><span class="bv-dia">' + pad(inicio.getDate()) + '</span><span class="bv-semana">sáb</span></div>' +
          '<div class="bv-encontro__corpo">' +
            (estado === 'hoje' ? '<span class="bv-ao-vivo">Hoje</span>' : estado === 'proximo' ? '<span class="bv-chip bv-chip--amarelo" style="justify-self:start">Próximo</span>' : '') +
            '<h3 class="bv-encontro__tema">' + esc(en.tema) + '</h3>' +
            '<div class="bv-encontro__meta">' +
              '<span>' + icone('calendar') + '<span class="bv-sr">Data: </span>sábado, ' + pad(inicio.getDate()) + '/' + pad(inicio.getMonth() + 1) + '</span>' +
              '<span>' + icone('time') + esc(horaTxt) + esc(horaLocal) + '</span>' +
              '<span>' + icone('profile-default') + esc(en.especialista || 'Especialista a confirmar') + '</span>' +
            '</div>' +
            '<div class="bv-botoes">' + botoes + '</div>' +
          '</div>' +
        '</article>';
    });
    agenda.innerHTML = html;
    /* No celular a agenda é um trilho: começa mostrando o próximo encontro */
    setTimeout(function () {
      var alvo = agenda.querySelector('[data-estado="hoje"], [data-estado="proximo"]');
      if (alvo && agenda.scrollWidth > agenda.clientWidth) agenda.scrollLeft = alvo.offsetLeft - agenda.offsetLeft - 16;
    }, 60);

    /* Destaque e contagem regressiva */
    var destaque = doc.querySelector('[data-bv-destaque="' + agenda.getAttribute('data-bv-agenda') + '"]');
    if (destaque) {
      if (!proximo) { destaque.hidden = true; }
      else {
        var ini = new Date(proximo.inicio);
        if (proximo.horarioDefinido === false) ini = new Date(ini.getFullYear(), ini.getMonth(), ini.getDate());
        destaque.querySelector('[data-campo="tema"]').textContent = proximo.tema;
        destaque.querySelector('[data-campo="quando"]').textContent = 'Sábado, ' + pad(ini.getDate()) + '/' + pad(ini.getMonth() + 1) + (proximo.horarioDefinido === false ? ' · horário a definir' : ', às ' + hora(ini, FUSO_BRASILIA) + ' (horário de Brasília)');
        var cont = destaque.querySelector('.bv-contagem');
        var tick = function () {
          var agoraTick = window.BV_AGORA ? new Date(window.BV_AGORA) : new Date();
          var ms = Math.max(0, ini - agoraTick);
          var d = Math.floor(ms / 864e5), h = Math.floor(ms / 36e5) % 24, m = Math.floor(ms / 6e4) % 60;
          if (ms === 0) { cont.innerHTML = '<span class="bv-ao-vivo">' + (proximo.horarioDefinido === false ? 'É hoje' : 'Acontecendo agora') + '</span>'; return; }
          if (proximo.horarioDefinido === false) { cont.innerHTML = '<div><b>' + Math.ceil(ms / 864e5) + '</b><small>' + (Math.ceil(ms / 864e5) === 1 ? 'dia' : 'dias') + '</small></div>'; cont.setAttribute('aria-label', 'Faltam ' + Math.ceil(ms / 864e5) + ' dias'); return; }
          cont.innerHTML = '<div><b>' + d + '</b><small>' + (d === 1 ? 'dia' : 'dias') + '</small></div><div><b>' + pad(h) + '</b><small>horas</small></div><div><b>' + pad(m) + '</b><small>min</small></div>';
          cont.setAttribute('aria-label', 'Faltam ' + d + ' dias, ' + h + ' horas e ' + m + ' minutos');
        };
        tick(); setInterval(tick, 30000);
      }
    }
  });

  /* ---------- 9. Copiar ---------- */
  doc.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-bv-copiar]');
    if (!b) return;
    var texto = b.getAttribute('data-bv-copiar');
    var ok = function () {
      var original = b.innerHTML;
      b.setAttribute('data-copiado', 'true'); b.innerHTML = icone('check') + 'Copiado';
      setTimeout(function () { b.removeAttribute('data-copiado'); b.innerHTML = original; }, 1800);
    };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(texto).then(ok, function () {});
    else { var t = doc.createElement('textarea'); t.value = texto; doc.body.appendChild(t); t.select(); try { doc.execCommand('copy'); ok(); } catch (er) {} t.remove(); }
  });

  /* ---------- 10. vCard (salvar contato) ---------- */
  doc.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-bv-vcard]');
    if (!b) return;
    var c = JSON.parse(b.getAttribute('data-bv-vcard'));
    var v = ['BEGIN:VCARD', 'VERSION:3.0', 'FN:' + c.nome, 'ORG:UniAnchieta'];
    if (c.telefone) v.push('TEL;TYPE=CELL:' + c.telefone);
    if (c.email) v.push('EMAIL:' + c.email);
    if (c.site) v.push('URL:' + c.site);
    if (c.nota) v.push('NOTE:' + c.nota);
    v.push('END:VCARD');
    baixar((c.arquivo || 'contato') + '.vcf', 'text/vcard;charset=utf-8', v.join('\r\n'));
  });

  /* ---------- 11. Lista de verificação salva no aparelho ---------- */
  $all('[data-bv-checklist]').forEach(function (lista) {
    var chave = 'check:' + lista.getAttribute('data-bv-checklist');
    var estado = ler(chave, {});
    var caixas = $all('input[type="checkbox"]', lista);
    var barra = lista.querySelector('.bv-checklist__barra span');
    var texto = lista.querySelector('[data-campo="progresso"]');
    function atualizar() {
      var feitos = caixas.filter(function (c) { return c.checked; }).length;
      if (barra) barra.style.width = (feitos / caixas.length * 100) + '%';
      if (texto) texto.textContent = feitos === caixas.length ? 'Tudo pronto!' : feitos + ' de ' + caixas.length;
    }
    caixas.forEach(function (c) {
      c.checked = !!estado[c.value];
      c.addEventListener('change', function () { estado[c.value] = c.checked; guardar(chave, estado); atualizar(); });
    });
    atualizar();
  });

  /* ---------- 12. Planejador de horários de estudo ---------- */
  $all('[data-bv-planejador]').forEach(function (pl) {
    var chave = 'plano:' + pl.getAttribute('data-bv-planejador');
    var salvo = ler(chave, { dias: [], hora: '21:00', minutos: 30 });
    var dias = $all('[data-dia]', pl);
    var selHora = pl.querySelector('[data-campo="hora"]');
    var selMin = pl.querySelector('[data-campo="minutos"]');
    var resumo = pl.querySelector('[data-campo="resumo"]');
    var acoes = pl.querySelector('[data-campo="acoes"]');
    var NOMES = { MO: 'seg', TU: 'ter', WE: 'qua', TH: 'qui', FR: 'sex', SA: 'sáb', SU: 'dom' };
    var ORDEM = ['MO', 'TU', 'WE', 'TH', 'FR', 'SA', 'SU'];
    function proximaData(codigos, hhmm) {
      var alvo = codigos.map(function (c) { return (ORDEM.indexOf(c) + 1) % 7; });
      var d = new Date(); var p = hhmm.split(':');
      for (var i = 0; i < 8; i++) {
        var c = new Date(d.getFullYear(), d.getMonth(), d.getDate() + i, +p[0], +p[1]);
        if (alvo.indexOf(c.getDay()) > -1 && c > d) return c;
      }
      return d;
    }
    function render() {
      var escolhidos = dias.filter(function (b) { return b.getAttribute('aria-pressed') === 'true'; }).map(function (b) { return b.getAttribute('data-dia'); });
      salvo = { dias: escolhidos, hora: selHora.value, minutos: +selMin.value };
      guardar(chave, salvo);
      if (!escolhidos.length) { resumo.innerHTML = 'Escolha pelo menos um dia.'; acoes.hidden = true; avisarAltura(); return; }
      var lista = escolhidos.map(function (c) { return NOMES[c]; }).join(', ');
      var total = escolhidos.length * salvo.minutos;
      resumo.innerHTML = 'Seu combinado: <strong>' + lista + ', às ' + salvo.hora.replace(':00', 'h').replace(':', 'h') + '</strong>, por <strong>' + salvo.minutos + ' minutos</strong>. São <strong>' + (total >= 60 ? (total / 60).toString().replace('.', ',') + ' h' : total + ' min') + ' por semana</strong>.';
      var ev = { titulo: 'Meu horário de estudo — UniAnchieta', inicio: proximaData(escolhidos, salvo.hora), duracao: salvo.minutos, descricao: 'Combinado que eu fiz comigo no Boas-vindas.', rrule: 'FREQ=WEEKLY;BYDAY=' + escolhidos.join(','), arquivo: 'meu-horario-de-estudo' };
      acoes.hidden = false;
      acoes.innerHTML =
        '<a class="bv-botao" href="' + linkGoogle(ev) + '" target="_blank" rel="noopener">' + icone('calendar') + 'Salvar no Google Agenda</a>' +
        '<button type="button" class="bv-botao bv-botao--sec" data-bv-ics=\'' + esc(JSON.stringify(ev)).replace(/'/g, '&#39;') + '\'>' + icone('download') + 'Outra agenda (.ics)</button>';
      avisarAltura();
    }
    dias.forEach(function (b) {
      b.setAttribute('aria-pressed', salvo.dias.indexOf(b.getAttribute('data-dia')) > -1);
      b.addEventListener('click', function () { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true'); render(); });
    });
    selHora.value = salvo.hora; selMin.value = String(salvo.minutos);
    selHora.addEventListener('change', render); selMin.addEventListener('change', render);
    render();
  });

  /* ---------- 13. Compartilhar no WhatsApp ---------- */
  $all('[data-bv-whatsapp]').forEach(function (a) {
    var campo = a.getAttribute('data-bv-whatsapp-campo') && doc.getElementById(a.getAttribute('data-bv-whatsapp-campo'));
    function atualizar() { a.href = 'https://wa.me/?text=' + encodeURIComponent(campo ? campo.value : a.getAttribute('data-bv-whatsapp')); }
    if (campo) campo.addEventListener('input', atualizar);
    a.target = '_blank'; a.rel = 'noopener';
    atualizar();
  });

  /* ---------- 13a. Lembrete mensal (ex.: vencimento do boleto) ---------- */
  $all('[data-bv-lembrete]').forEach(function (bloco) {
    var sel = bloco.querySelector('select');
    var acoes = bloco.querySelector('[data-campo="acoes"]');
    var titulo = bloco.getAttribute('data-bv-lembrete');
    var antes = +(bloco.getAttribute('data-antes') || 2);
    function render() {
      var dia = +sel.value;
      var lembrar = Math.max(1, dia - antes);
      var hoje = new Date();
      var inicio = new Date(hoje.getFullYear(), hoje.getMonth() + (hoje.getDate() >= lembrar ? 1 : 0), lembrar, 9, 0);
      var ev = { titulo: titulo, inicio: inicio, duracao: 15, descricao: 'Seu boleto da UniAnchieta vence no dia ' + dia + '. Pague pelo Portal do Aluno.', rrule: 'FREQ=MONTHLY;BYMONTHDAY=' + lembrar, arquivo: 'lembrete-boleto' };
      acoes.innerHTML = '<a class="bv-botao" href="' + linkGoogle(ev) + '" target="_blank" rel="noopener">' + icone('calendar') + 'Salvar no Google Agenda</a>' +
        '<button type="button" class="bv-botao bv-botao--sec" data-bv-ics=\'' + esc(JSON.stringify(ev)).replace(/'/g, '&#39;') + '\'>' + icone('download') + 'Outra agenda (.ics)</button>';
      var txt = bloco.querySelector('[data-campo="resumo"]');
      if (txt) txt.innerHTML = 'Você será lembrado(a) todo dia <strong>' + lembrar + '</strong>, às 9h, ' + antes + ' dias antes do vencimento.';
      guardar('lembrete', dia);
    }
    sel.value = String(ler('lembrete', sel.value));
    sel.addEventListener('change', render);
    render();
  });

  /* ---------- 13b. Texto salvo no aparelho ---------- */
  $all('[data-bv-salvar]').forEach(function (campo) {
    var chave = 'texto:' + campo.getAttribute('data-bv-salvar');
    var aviso = campo.parentNode.querySelector('[data-campo="salvo"]');
    var t;
    campo.value = ler(chave, campo.value);
    campo.addEventListener('input', function () {
      clearTimeout(t);
      t = setTimeout(function () { guardar(chave, campo.value); if (aviso) aviso.textContent = 'Salvo neste aparelho.'; }, 500);
    });
  });

  /* ---------- 14. Próximo tópico ---------- */
  $all('a.bv-proximo').forEach(function (a) {
    var id = a.getAttribute('data-proximo') || '';
    var mapa = window.BV_TOPICOS || {};
    var dica = a.parentNode.querySelector('.bv-proximo__dica');
    if (mapa[id]) { a.href = mapa[id]; a.target = '_top'; return; }
    a.href = '#';
    a.addEventListener('click', function (e) {
      e.preventDefault();
      postar({ bv: 'proximo', id: id });
      if (dica) dica.hidden = false;
    });
  });

  /* ---------- 14b. Quadros: carrossel no celular (setas, contador e barra), grade no computador ---------- */
  $all('.bv-quadros').forEach(function (q) {
    var lista = q.querySelector('.bv-quadros__lista');
    if (!lista) return;
    var itens = Array.prototype.slice.call(lista.children);
    itens.forEach(function (li, i) { li.style.setProperty('--i', i); });
    var nav = doc.createElement('div');
    nav.className = 'bv-quadros__nav';
    nav.innerHTML = '<button type="button" class="bv-quadros__seta" aria-label="Quadro anterior"><svg class="bv-i" aria-hidden="true" style="transform:rotate(180deg)"><use href="../_compartilhado/icones.svg#caret-right"></use></svg></button>' +
      '<span class="bv-quadros__barra" aria-hidden="true"><span></span></span><span class="bv-quadros__conta" aria-live="polite"></span>' +
      '<button type="button" class="bv-quadros__seta" aria-label="Próximo quadro"><svg class="bv-i" aria-hidden="true"><use href="../_compartilhado/icones.svg#caret-right"></use></svg></button>';
    q.appendChild(nav);
    var setas = nav.querySelectorAll('.bv-quadros__seta');
    var barra = nav.querySelector('.bv-quadros__barra span');
    var conta = nav.querySelector('.bv-quadros__conta');
    function atual() {
      var x = lista.scrollLeft, melhor = 0, dist = Infinity;
      itens.forEach(function (li, i) { var d = Math.abs(li.offsetLeft - lista.offsetLeft - 16 - x); if (d < dist) { dist = d; melhor = i; } });
      if (lista.scrollLeft + lista.clientWidth >= lista.scrollWidth - 4) melhor = itens.length - 1;
      return melhor;
    }
    function marcar() {
      var i = atual();
      conta.textContent = (i + 1) + '/' + itens.length;
      barra.style.width = ((i + 1) / itens.length * 100) + '%';
      setas[0].disabled = i === 0;
      setas[1].disabled = i === itens.length - 1;
    }
    function ir(d) {
      var i = Math.max(0, Math.min(itens.length - 1, atual() + d));
      lista.scrollTo({ left: itens[i].offsetLeft - lista.offsetLeft - 16, behavior: reduzir ? 'auto' : 'smooth' });
    }
    setas[0].addEventListener('click', function () { ir(-1); });
    setas[1].addEventListener('click', function () { ir(1); });
    var pedido = null;
    lista.addEventListener('scroll', function () { if (pedido) return; pedido = requestAnimationFrame(function () { pedido = null; marcar(); }); }, { passive: true });
    marcar();
    if (reduzir) return;
    if ('IntersectionObserver' in window) {
      var obs = new IntersectionObserver(function (es) {
        es.forEach(function (en) { if (en.isIntersecting) { q.classList.add('bv-quadros--animar'); obs.disconnect(); } });
      }, { threshold: 0.12 });
      obs.observe(q);
    } else q.classList.add('bv-quadros--animar');
  });

  /* ---------- 15. Revelar ao rolar ---------- */
  var revelaveis = $all('.bv-revelar');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('bv-visivel'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    revelaveis.forEach(function (el) { io.observe(el); });
    /* dentro do iframe do AVA o viewport é o iframe inteiro: garante que tudo aparece */
    setTimeout(function () { revelaveis.forEach(function (el) { el.classList.add('bv-visivel'); }); }, 1800);
  } else revelaveis.forEach(function (el) { el.classList.add('bv-visivel'); });

  iniciarTrilhos();
  avisarAltura();
})();
