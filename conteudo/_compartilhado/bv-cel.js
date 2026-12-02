/* =====================================================================
   bv-cel.js — rodada 8: comportamentos do celular e dos componentes novos.
   Gestos (deslizar, arrastar), pontinhos dos carrosséis, aparecer ao rolar,
   vibração curta no toque (Android), horário "hoje/agora" e placar do quiz.
   Nada é salvo. Carregado depois do bv.js e do bv-r7.js.
   ===================================================================== */
(function () {
  'use strict';
  var doc = document;
  var reduzir = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var celular = window.matchMedia ? window.matchMedia('(max-width: 719px)') : { matches: false };
  function $all(sel, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(sel)); }
  function avisar() { window.dispatchEvent(new Event('resize')); }
  function aoVer(el, fn, limiar) {
    if (!('IntersectionObserver' in window)) { fn(); return; }
    var o = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { o.disconnect(); fn(); } }); }, { threshold: limiar || 0.25 });
    o.observe(el);
  }
  function vibrar() { if (celular.matches && navigator.vibrate) { try { navigator.vibrate(8); } catch (e) { /* sem vibração */ } } }

  /* Gesto horizontal num elemento (sem atrapalhar a rolagem vertical) */
  function deslizar(el, aoIr) {
    var x0 = null, y0 = 0, t0 = 0;
    el.addEventListener('pointerdown', function (e) { if (e.pointerType === 'mouse') return; x0 = e.clientX; y0 = e.clientY; t0 = Date.now(); });
    el.addEventListener('pointerup', function (e) {
      if (x0 === null) return;
      var dx = e.clientX - x0, dy = e.clientY - y0; x0 = null;
      if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.4 && Date.now() - t0 < 800) {
        aoIr(dx < 0 ? 1 : -1);
        el._bvDeslizou = Date.now(); // depois do aoIr: os cliques que ele mesmo dispara passam
      }
    });
    el.addEventListener('pointercancel', function () { x0 = null; });
    // um deslize não vira toque
    el.addEventListener('click', function (e) { if (el._bvDeslizou && Date.now() - el._bvDeslizou < 400) { e.stopPropagation(); e.preventDefault(); } }, true);
  }

  /* ---------- Vibração curta nos toques que importam ---------- */
  doc.addEventListener('pointerdown', function (e) {
    if (e.target.closest && e.target.closest('.bv-fase, .bv-cena__seletor button, .bv-virar, .bv-ponto-app, .bv-app__lista button, [data-voto], .bv-horas__botoes button, .bv-wcard__topo, .bv-stories__bolhas button, .bv-sala__botoes button, .bv-sala__entrar, .bv-segmento__opcoes button, .bv-redondo, .bv-cel-pontos button')) vibrar();
  }, { passive: true });

  /* ---------- Aparecer ao rolar (só no celular) ---------- */
  if (celular.matches && !reduzir && 'IntersectionObserver' in window) {
    var blocos = $all('.bv-topico > *').filter(function (el, k) { return k > 0 && !el.matches('script, .bv-heroi, .bv-abertura'); });
    // Dentro do AVA o iframe tem a altura do conteúdo e quem rola é a página de fora:
    // o IntersectionObserver mede contra a tela de verdade. Na 1ª leitura, o que já está
    // visível fica como está; o resto se esconde e aparece quando chegar na tela.
    var vistos = new WeakSet();
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var el = e.target;
        if (!vistos.has(el)) {
          vistos.add(el);
          if (e.isIntersecting) { io.unobserve(el); return; }
          el.classList.add('bv-cel-revela');
          return;
        }
        if (e.isIntersecting) { el.classList.add('bv-visto'); io.unobserve(el); }
      });
    }, { threshold: 0.08 });
    blocos.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Elementos que se montam ao aparecer (semana, planta, impressora) ---------- */
  $all('.bv-expediente, .bv-planta, .bv-impressora, .bv-regra').forEach(function (el) {
    if (reduzir) return;
    el.classList.add('bv-espera');
    aoVer(el, function () { setTimeout(function () { el.classList.add('bv-ver'); }, 120); }, 0.35);
  });

  /* ---------- Carrossel de deslizar com pontinhos ---------- */
  $all('.bv-cel-deslize').forEach(function (lista) {
    var itens = Array.prototype.filter.call(lista.children, function (c) { return c.offsetParent !== null || getComputedStyle(c).display !== 'none'; });
    var pontos = doc.createElement('div');
    pontos.className = 'bv-cel-pontos';
    pontos.setAttribute('role', 'group');
    pontos.setAttribute('aria-label', 'Escolha o cartão');
    itens.forEach(function (it, k) {
      var b = doc.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', 'Cartão ' + (k + 1) + ' de ' + itens.length);
      b.addEventListener('click', function () { lista.scrollTo({ left: it.offsetLeft - parseFloat(getComputedStyle(lista).paddingLeft || 0), behavior: reduzir ? 'auto' : 'smooth' }); });
      pontos.appendChild(b);
    });
    lista.parentNode.insertBefore(pontos, lista.nextSibling);
    var bts = $all('button', pontos);
    function marcar() {
      var meio = lista.scrollLeft + lista.clientWidth * 0.4, atual = 0;
      itens.forEach(function (it, k) { if (it.offsetLeft <= meio) atual = k; });
      if (lista.scrollLeft + lista.clientWidth >= lista.scrollWidth - 4) atual = itens.length - 1;
      bts.forEach(function (b, k) { b.setAttribute('aria-current', k === atual); });
    }
    lista.addEventListener('scroll', marcar, { passive: true });
    window.addEventListener('resize', marcar);
    marcar();
  });

  /* ---------- U1 · Cena: deslize para trocar ---------- */
  $all('[data-bv-cena]').forEach(function (cena) {
    var bts = $all('[data-cena-alvo]', cena);
    deslizar(cena, function (dir) {
      var k = bts.findIndex(function (b) { return b.getAttribute('aria-pressed') === 'true'; });
      var n = Math.max(0, Math.min(bts.length - 1, k + dir));
      if (n !== k) { bts[n].click(); vibrar(); }
    });
  });

  /* ---------- U1 · Fases: deslize no painel ou toque nele para a próxima ---------- */
  $all('[data-bv-fases]').forEach(function (mapa) {
    var nos = $all('.bv-fase', mapa);
    var painel = mapa.querySelector('.bv-fases__painel');
    function atual() { return nos.findIndex(function (n) { return n.getAttribute('aria-pressed') === 'true'; }); }
    deslizar(painel, function (dir) { var n = Math.max(0, Math.min(nos.length - 1, atual() + dir)); nos[n].click(); vibrar(); });
    painel.addEventListener('click', function (e) {
      if (!celular.matches || e.target.closest('a,button')) return;
      var k = atual(); nos[k >= nos.length - 1 ? 0 : k + 1].click(); vibrar();
    });
  });

  /* ---------- U2 · Ana: o dedo toca exatamente na 4ª sugestão ---------- */
  $all('.bv-ana__tela').forEach(function (tela) {
    function mirar() {
      var alvo = tela.querySelector('.bv-ana__sug span:nth-child(4)');
      if (!alvo) return;
      var painel = tela.querySelector('.bv-ana__painel');
      var antes = painel.style.transform; painel.style.animation = 'none'; painel.style.transform = 'none';
      var rt = tela.getBoundingClientRect(), ra = alvo.getBoundingClientRect();
      painel.style.animation = ''; painel.style.transform = antes;
      if (!rt.width) return;
      tela.style.setProperty('--bv-ana-x', ((ra.left + ra.width * 0.55 - rt.left) / rt.width * 100) + '%');
      tela.style.setProperty('--bv-ana-y', ((ra.top + ra.height * 0.5 - rt.top) / rt.height * 100) + '%');
    }
    mirar();
    window.addEventListener('load', mirar);
  });

  /* ---------- U2 · Semana: marca hoje e a hora atual (Brasília) ---------- */
  function agoraBrasilia() {
    try {
      var p = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Sao_Paulo', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false }).formatToParts(new Date());
      var o = {}; p.forEach(function (x) { o[x.type] = x.value; });
      var dias = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
      return { dia: dias[o.weekday], hora: (parseInt(o.hour, 10) % 24) + parseInt(o.minute, 10) / 60 };
    } catch (e) { var d = new Date(); return { dia: d.getDay(), hora: d.getHours() + d.getMinutes() / 60 }; }
  }
  $all('[data-bv-expediente]').forEach(function (s) {
    var a = agoraBrasilia();
    var hoje = s.querySelector('li[data-dia="' + a.dia + '"]');
    if (!hoje) return;
    hoje.classList.add('bv-hoje');
    if (a.hora >= 6 && a.hora <= 24) {
      var linha = doc.createElement('span');
      linha.className = 'bv-expediente__agora';
      linha.style.top = ((a.hora - 6) / 18 * 100) + '%';
      hoje.querySelector('.bv-expediente__trilho').appendChild(linha);
    }
    avisar();
  });

  /* ---------- U2 · Stories: deslize para trocar; a dica some no primeiro toque ---------- */
  $all('[data-bv-stories]').forEach(function (st) {
    var tela = st.querySelector('.bv-stories__tela');
    tela.addEventListener('pointerdown', function () { st.classList.add('bv-stories--tocou'); }, { passive: true });
    deslizar(tela, function (dir) {
      tela.dispatchEvent(new KeyboardEvent('keydown', { key: dir > 0 ? 'ArrowRight' : 'ArrowLeft', bubbles: true }));
      vibrar();
    });
  });

  /* ---------- U2 · Pix/Boleto: o cutucão para de chamar depois do primeiro toque ---------- */
  $all('.bv-viradas').forEach(function (v) { v.addEventListener('click', function () { v.classList.add('bv-mexeu'); }); });

  /* ---------- U4 · Baralho: a dica de arrastar some quando a pessoa mexe ---------- */
  $all('[data-bv-baralho]').forEach(function (b) {
    ['pointerdown', 'click'].forEach(function (ev) { b.addEventListener(ev, function () { b.classList.add('bv-mexeu'); }, { passive: true }); });
  });

  /* ---------- U5 · Quiz: placar ao vivo, botão "Próxima" no celular e confete ---------- */
  $all('[data-bv-quiz]').forEach(function (quiz) {
    var qs = $all('.bv-q', quiz);
    var placar = quiz.querySelector('.bv-placar');
    var num = placar && placar.querySelector('[data-acertos]');
    var texto = placar && placar.querySelector('[data-placar-texto]');
    function confete() {
      if (reduzir) return;
      var cores = ['#f3bb13', '#ffffff', '#8fb2ff', '#7ee2b0', '#ff9f43'];
      for (var k = 0; k < 28; k++) {
        var c = doc.createElement('i');
        c.className = 'bv-confete';
        c.style.left = (Math.random() * 100) + '%';
        c.style.background = cores[k % cores.length];
        c.style.setProperty('--dx', (Math.random() * 80 - 40) + 'px');
        c.style.setProperty('--rot', (Math.random() * 720 - 360) + 'deg');
        c.style.animationDelay = (Math.random() * 0.3) + 's';
        placar.appendChild(c);
        setTimeout(function (el) { return function () { el.remove(); }; }(c), 2200);
      }
    }
    function atualizar() {
      if (!placar) return;
      var feitas = qs.filter(function (q) { return q.classList.contains('bv-q--feita'); }).length;
      var certas = qs.filter(function (q) { return q.classList.contains('bv-q--acertou'); }).length;
      if (num.textContent !== String(certas)) { num.textContent = certas; placar.classList.remove('bv-pulou'); void placar.offsetWidth; placar.classList.add('bv-pulou'); }
      if (feitas < qs.length) texto.textContent = feitas ? 'Faltam ' + (qs.length - feitas) + (qs.length - feitas === 1 ? ' resposta.' : ' respostas.') : 'Responda para ver seu placar.';
      else if (certas === qs.length) { texto.textContent = 'Gabaritou! Você já sabe o essencial sobre horas complementares.'; confete(); }
      else texto.textContent = 'Agora você sabe o essencial. As explicações ficam aqui para consultar quando quiser.';
    }
    qs.forEach(function (q, k) {
      var resp = q.querySelector('.bv-q__resposta');
      var prox = doc.createElement('button');
      prox.type = 'button';
      prox.className = 'bv-q__prox';
      prox.textContent = k === qs.length - 1 ? 'Ver meu placar →' : 'Próxima →';
      prox.addEventListener('click', function () {
        var alvo = q.nextElementSibling;
        if (alvo) quiz.scrollTo({ left: alvo.offsetLeft - parseFloat(getComputedStyle(quiz).paddingLeft || 0), behavior: reduzir ? 'auto' : 'smooth' });
      });
      resp.appendChild(prox);
      q.addEventListener('click', function () { setTimeout(atualizar, 0); });
    });
    atualizar();
  });
  // o botão "Próxima" só existe no celular (no computador as perguntas ficam lado a lado)
  var estilo = doc.createElement('style');
  estilo.textContent = '@media (min-width: 720px) { .bv-q__prox { display: none !important; } }';
  doc.head.appendChild(estilo);
})();

/* ---------- Prática · roda das ODS: toque numa cor ou sorteie ---------- */
(function () {
  'use strict';
  var reduzir = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  Array.prototype.forEach.call(document.querySelectorAll('[data-bv-ods]'), function (ods) {
    var fatias = Array.prototype.slice.call(ods.querySelectorAll('.bv-ods__fatia'));
    var q = function (s) { return ods.querySelector(s); };
    var girando = false;
    function escolher(k, silencioso) {
      var f = fatias[k], cor = f.getAttribute('data-cor');
      fatias.forEach(function (x, n) { x.setAttribute('aria-pressed', n === k); });
      ods.classList.add('bv-ods--escolheu');
      ods.style.setProperty('--cor', cor);
      q('[data-ods-num]').textContent = f.getAttribute('data-n');
      if (silencioso) return;
      q('[data-ods-tag]').textContent = 'ODS ' + f.getAttribute('data-n');
      q('[data-ods-nome]').textContent = f.getAttribute('data-nome');
      q('[data-ods-ideia]').textContent = 'Ideia de projeto: ' + f.getAttribute('data-ideia');
      if (navigator.vibrate && window.matchMedia('(max-width: 719px)').matches) { try { navigator.vibrate(10); } catch (e) { /* sem vibração */ } }
    }
    fatias.forEach(function (f, k) {
      f.addEventListener('click', function () { if (!girando) escolher(k); });
      f.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); if (!girando) escolher(k); } });
    });
    // sorteio: a luz corre pela roda, desacelera e para numa causa
    q('[data-ods-sortear]').addEventListener('click', function () {
      if (girando) return;
      var alvo = Math.floor(Math.random() * fatias.length);
      if (reduzir) { escolher(alvo); return; }
      girando = true; ods.classList.add('bv-ods--girando');
      var atual = fatias.findIndex(function (x) { return x.getAttribute('aria-pressed') === 'true'; });
      var inicio = atual < 0 ? 0 : atual;
      var total = fatias.length * 2 + ((alvo - inicio + fatias.length) % fatias.length);
      var passo = 0, k = inicio;
      (function girar() {
        k = (k + 1) % fatias.length; passo++;
        if (passo >= total) { escolher(alvo); girando = false; ods.classList.remove('bv-ods--girando'); return; }
        escolher(k, true);
        setTimeout(girar, 40 + Math.pow(passo / total, 3) * 260);
      })();
    });
  });
})();

/* ---------- Ajuda · rotas no celular: toque numa dúvida para ver o caminho ---------- */
(function () {
  'use strict';
  if (!window.matchMedia || !window.matchMedia('(max-width: 719px)').matches) return;
  Array.prototype.forEach.call(document.querySelectorAll('.bv-rota'), function (r, k) {
    var se = r.querySelector('.bv-rota__se');
    se.setAttribute('role', 'button');
    se.setAttribute('tabindex', '0');
    se.setAttribute('aria-expanded', 'false');
    function alternar() {
      var aberta = r.classList.toggle('bv-rota--aberta');
      se.setAttribute('aria-expanded', aberta);
      window.dispatchEvent(new Event('resize'));
    }
    se.addEventListener('click', alternar);
    se.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); alternar(); } });
    if (k === 0) alternar(); // a primeira já vem aberta, para mostrar como funciona
  });
})();
