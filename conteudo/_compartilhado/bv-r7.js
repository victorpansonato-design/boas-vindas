/* =====================================================================
   bv-r7.js — formatos interativos da rodada 7 (um por tópico).
   Nada é salvo: tudo volta ao começo quando a página recarrega.
   Carregado depois do bv.js; usa só APIs do navegador.
   ===================================================================== */
(function () {
  'use strict';
  var doc = document;
  var reduzir = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $all(sel, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(sel)); }
  function aoVer(el, fn, limiar) {
    if (!('IntersectionObserver' in window)) { fn(); return; }
    var o = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { o.disconnect(); fn(); } }); }, { threshold: limiar || 0.3 });
    o.observe(el);
  }
  function avisar() { window.dispatchEvent(new Event('resize')); }
  function icone(id, cls) { return '<svg class="bv-i' + (cls ? ' ' + cls : '') + '" aria-hidden="true"><use href="../_compartilhado/icones.svg#' + id + '"></use></svg>'; }

  /* Hora de Brasília (dia da semana 0-6, minutos do dia) */
  function agoraBrasilia() {
    try {
      var p = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Sao_Paulo', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false }).formatToParts(new Date());
      var o = {}; p.forEach(function (x) { o[x.type] = x.value; });
      var dias = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
      return { dia: dias[o.weekday], min: (parseInt(o.hour, 10) % 24) * 60 + parseInt(o.minute, 10) };
    } catch (e) { var d = new Date(); return { dia: d.getDay(), min: d.getHours() * 60 + d.getMinutes() }; }
  }
  /* Equipe: seg-sex 8h-21h30, sáb 8h-13h */
  function statusEquipe() {
    var a = agoraBrasilia();
    var aberto = (a.dia >= 1 && a.dia <= 5 && a.min >= 480 && a.min < 1290) || (a.dia === 6 && a.min >= 480 && a.min < 780);
    if (aberto) return { aberto: true, texto: 'Equipe on-line agora' };
    var volta;
    if (a.dia >= 1 && a.dia <= 5 && a.min < 480) volta = 'hoje, às 8h';
    else if (a.dia >= 0 && a.dia <= 4) volta = 'amanhã, às 8h';
    else if (a.dia === 5) volta = 'sábado, às 8h';
    else volta = 'segunda, às 8h';
    return { aberto: false, texto: 'A equipe volta ' + volta };
  }
  $all('[data-bv-status-equipe]').forEach(function (el) {
    var s = statusEquipe();
    el.classList.toggle('bv-status--aberto', s.aberto);
    el.querySelector('[data-texto]').textContent = s.texto;
  });

  /* ---------- Cena alternável (U1: turno / semana / estudo) ---------- */
  $all('[data-bv-cena]').forEach(function (cena) {
    var botoes = $all('[data-cena-alvo]', cena);
    function ir(alvo) {
      cena.setAttribute('data-cena', alvo);
      botoes.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-cena-alvo') === alvo); });
      $all('[data-cena-so]', cena).forEach(function (p) { p.hidden = p.getAttribute('data-cena-so') !== alvo; });
      avisar();
    }
    botoes.forEach(function (b) { b.addEventListener('click', function () { ir(b.getAttribute('data-cena-alvo')); }); });
    ir(botoes[0].getAttribute('data-cena-alvo'));
  });

  /* ---------- Anel com número que sobe (75%, 48h, 3 tentativas) ---------- */
  $all('[data-bv-anel]').forEach(function (el) {
    var alvo = parseFloat(el.getAttribute('data-bv-anel'));
    var max = parseFloat(el.getAttribute('data-max') || '100');
    var num = el.querySelector('[data-num]');
    var arco = el.querySelector('.bv-anel__arco');
    var C = 2 * Math.PI * 52;
    arco.style.strokeDasharray = C;
    arco.style.strokeDashoffset = C;
    aoVer(el, function () {
      var t0 = performance.now(), dur = reduzir ? 1 : 1300;
      (function passo(t) {
        var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
        num.textContent = Math.round(alvo * e);
        arco.style.strokeDashoffset = C * (1 - (alvo / max) * e);
        if (k < 1) requestAnimationFrame(passo);
      })(t0);
    });
  });

  /* ---------- Fases (mapa de jogo: toque numa fase para ver) ---------- */
  $all('[data-bv-fases]').forEach(function (mapa) {
    var nos = $all('.bv-fase', mapa);
    var painel = mapa.querySelector('.bv-fases__painel');
    function ir(i) {
      nos.forEach(function (n, k) { n.setAttribute('aria-pressed', k === i); n.classList.toggle('bv-fase--feita', k < i); });
      var t = nos[i].querySelector('template');
      painel.innerHTML = t.innerHTML;
      painel.setAttribute('data-n', i + 1);
      if (!reduzir && painel.animate) painel.animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 260, easing: 'ease-out' });
      avisar();
    }
    nos.forEach(function (n, i) { n.addEventListener('click', function () { ir(i); }); });
    ir(0);
  });

  /* ---------- Chat com a Assistente (respostas prontas, nada é enviado) ---------- */
  $all('[data-bv-chat]').forEach(function (chat) {
    var corpo = chat.querySelector('.bv-chat__corpo');
    var opcoes = $all('.bv-chat__opcoes button', chat);
    var ocupado = false;
    function rolar() { corpo.scrollTo({ top: corpo.scrollHeight, behavior: reduzir ? 'auto' : 'smooth' }); }
    function bolha(html, quem) {
      var b = doc.createElement('div');
      b.className = 'bv-msg bv-msg--' + quem;
      b.innerHTML = html;
      corpo.appendChild(b);
      rolar();
      return b;
    }
    function digitando(cb, ms) {
      var d = bolha('<span class="bv-digitando"><i></i><i></i><i></i></span>', 'ela');
      d.classList.add('bv-msg--digitando');
      setTimeout(function () { d.remove(); cb(); }, reduzir ? 50 : ms);
    }
    function responder(partes, fim) {
      if (!partes.length) { if (fim) fim(); return; }
      digitando(function () { bolha(partes[0], 'ela'); setTimeout(function () { responder(partes.slice(1), fim); }, 260); }, 650 + Math.min(900, partes[0].length * 6));
    }
    function partesDe(id) {
      var t = chat.querySelector('template[data-resposta="' + id + '"]');
      return t ? $all('.bv-parte', t.content).map(function (p) { return p.innerHTML; }) : [];
    }
    opcoes.forEach(function (b) {
      b.addEventListener('click', function () {
        if (ocupado) return;
        ocupado = true;
        b.classList.add('bv-usada');
        bolha(b.textContent, 'voce');
        chat.classList.add('bv-chat--ocupado');
        responder(partesDe(b.getAttribute('data-resposta')), function () { ocupado = false; chat.classList.remove('bv-chat--ocupado'); });
      });
    });
    aoVer(chat, function () { responder(partesDe('ola')); }, 0.25);
  });

  /* ---------- Celular com pontos tocáveis (App Grupo Anchieta) ---------- */
  $all('[data-bv-app]').forEach(function (app) {
    var pontos = $all('.bv-ponto-app', app);
    var chips = $all('.bv-app__lista button', app);
    var painel = app.querySelector('.bv-app__detalhe');
    var folha = app.querySelector('.bv-app__folha');
    function ir(i) {
      pontos.forEach(function (p, k) { p.setAttribute('aria-pressed', k === i); });
      chips.forEach(function (c, k) { c.setAttribute('aria-pressed', k === i); });
      painel.innerHTML = pontos[i].querySelector('template').innerHTML;
      if (!reduzir && painel.animate) painel.animate([{ opacity: 0, transform: 'translateY(4px)' }, { opacity: 1, transform: 'none' }], { duration: 240, easing: 'ease-out' });
      var px = (parseFloat(pontos[i].style.left) || 0) / 100, py = (parseFloat(pontos[i].style.top) || 0) / 100;
      if (folha) {
        // celular: a folha sobe por baixo; se o ponto fica na metade de baixo da tela, ela desce do topo
        folha.setAttribute('data-lado', py > 0.55 ? 'topo' : 'base');
        folha.innerHTML = '<span class="bv-app__lupa"></span><span class="bv-app__folha-n">' + (i + 1) + '</span>' + painel.innerHTML;
        folha.classList.remove('bv-aberta'); void folha.offsetWidth; folha.classList.add('bv-aberta');
      }
      // lupa: o pedaço da tela em volta do ponto, ampliado (o print fica legível no celular)
      painel.insertAdjacentHTML('afterbegin', '<span class="bv-app__lupa"></span>');
      var foco = (pontos[i].getAttribute('data-lupa') || '').split(',');
      $all('.bv-app__lupa', app).forEach(function (l) { lupa(l, parseFloat(foco[0]) || px, parseFloat(foco[1]) || py); });
      avisar();
    }
    var foto = app.querySelector('.bv-app__celular > img');
    function lupa(l, px, py) {
      var W = l.clientWidth, H = l.clientHeight;
      if (!W || !foto) return;
      var iw = Math.min(W * 1.5, 620), ih = iw * (foto.naturalHeight || 1173) / (foto.naturalWidth || 540);
      var bx = Math.min(0, Math.max(W - iw, W / 2 - px * iw));
      var by = Math.min(0, Math.max(H - ih, H / 2 - py * ih));
      l.style.backgroundImage = 'url("' + foto.currentSrc + '")';
      l.style.backgroundSize = iw + 'px ' + ih + 'px';
      l.style.backgroundPosition = bx + 'px ' + by + 'px';
    }
    pontos.forEach(function (p, i) { p.addEventListener('click', function () { ir(i); }); });
    chips.forEach(function (c, i) { c.addEventListener('click', function () { ir(i); }); });
    ir(0);
  });

  /* ---------- Stories (financeiro em 1 minuto) ---------- */
  $all('[data-bv-stories]').forEach(function (st) {
    var slides = $all('.bv-story', st);
    var barras = st.querySelector('.bv-stories__barras');
    var bolhas = $all('.bv-stories__bolhas button', st.closest('section') || st);
    var TEMPO = 11000, i = 0, inicio = 0, pausado = false, rodando = false, decorrido = 0, raf = null;
    barras.innerHTML = slides.map(function () { return '<span><i></i></span>'; }).join('');
    var fills = $all('i', barras);
    function pintar(k) { fills.forEach(function (f, n) { f.style.width = n < i ? '100%' : n > i ? '0%' : (k * 100) + '%'; }); }
    function mostrar(n) {
      i = Math.max(0, Math.min(slides.length - 1, n));
      slides.forEach(function (s, k) { s.hidden = k !== i; });
      bolhas.forEach(function (b, k) { b.setAttribute('aria-pressed', k === i); b.classList.toggle('bv-vista', k < i); });
      decorrido = 0; inicio = performance.now(); pintar(0);
      st.classList.toggle('bv-stories--fim', i === slides.length - 1);
      if (!reduzir && slides[i].animate) slides[i].animate([{ opacity: 0, transform: 'scale(.985)' }, { opacity: 1, transform: 'none' }], { duration: 280, easing: 'ease-out' });
    }
    function laco(t) {
      if (!rodando) return;
      if (!pausado) {
        var k = (decorrido + (t - inicio)) / TEMPO;
        if (k >= 1) { if (i < slides.length - 1) mostrar(i + 1); else { pintar(1); rodando = false; return; } }
        else pintar(k);
      }
      raf = requestAnimationFrame(laco);
    }
    function tocar() { if (reduzir) return; rodando = true; inicio = performance.now(); cancelAnimationFrame(raf); raf = requestAnimationFrame(laco); }
    function pausar(p) {
      if (p && !pausado) { decorrido += performance.now() - inicio; }
      if (!p && pausado) { inicio = performance.now(); }
      pausado = p;
    }
    var tela0 = st.querySelector('.bv-stories__tela');
    // toque no terço esquerdo volta; no resto avança (links e botões dentro do story funcionam normalmente)
    tela0.addEventListener('click', function (e) {
      if (e.target.closest('a,button')) return;
      var r = tela0.getBoundingClientRect();
      if (e.clientX - r.left < r.width / 3) mostrar(i - 1); else if (i === slides.length - 1) mostrar(0); else mostrar(i + 1);
      tocar();
    });
    tela0.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { mostrar(i - 1); tocar(); }
      if (e.key === 'ArrowRight') { mostrar(Math.min(slides.length - 1, i + 1)); tocar(); }
    });
    bolhas.forEach(function (b, k) { b.addEventListener('click', function () { mostrar(k); tocar(); }); });
    var tela = st.querySelector('.bv-stories__tela');
    tela.addEventListener('pointerdown', function (e) { if (!e.target.closest('a,button')) pausar(true); });
    ['pointerup', 'pointerleave', 'pointercancel'].forEach(function (ev) { tela.addEventListener(ev, function () { pausar(false); }); });
    mostrar(0);
    aoVer(st, tocar, 0.5);
  });

  /* ---------- Cartões que viram (Pix / Boleto) ---------- */
  $all('[data-bv-virar]').forEach(function (c) {
    c.addEventListener('click', function () { c.classList.toggle('bv-virado'); c.setAttribute('aria-pressed', c.classList.contains('bv-virado')); });
  });

  /* ---------- Sala de espera do Meet (botões de microfone e câmera só de mentira) ---------- */
  $all('[data-bv-sala]').forEach(function (sala) {
    $all('[data-alterna]', sala).forEach(function (b) {
      b.addEventListener('click', function () {
        var off = b.getAttribute('aria-pressed') !== 'true';
        b.setAttribute('aria-pressed', off);
        sala.classList.toggle('bv-sala--' + b.getAttribute('data-alterna') + '-off', off);
      });
    });
    var entrar = sala.querySelector('[data-entrar]');
    if (entrar) entrar.addEventListener('click', function () {
      // só um retorno visual rápido: é um ensaio, não abre nada
      var txt = entrar.textContent;
      entrar.classList.add('bv-ok'); entrar.textContent = '✓ Pronto!';
      setTimeout(function () { entrar.classList.remove('bv-ok'); entrar.textContent = txt; }, 1600);
    });
  });

  /* ---------- Segmento com pílula deslizante (celular / computador) ---------- */
  $all('[data-bv-segmento]').forEach(function (s) {
    var bt = $all('.bv-segmento__opcoes button', s);
    var pilula = s.querySelector('.bv-segmento__pilula');
    function ir(k) {
      bt.forEach(function (b, n) { b.setAttribute('aria-pressed', n === k); });
      $all('[data-seg]', s).forEach(function (p) { p.hidden = p.getAttribute('data-seg') !== String(k); });
      pilula.style.transform = 'translateX(' + (k * 100) + '%)';
      avisar();
    }
    bt.forEach(function (b, k) { b.addEventListener('click', function () { ir(k); }); });
    ir(0);
  });

  /* ---------- Régua (arraste do "antes" ao "depois") ---------- */
  $all('[data-bv-regua]').forEach(function (r) {
    var input = r.querySelector('input[type="range"]');
    var passos = $all('.bv-regua__passo', r);
    var marcas = $all('.bv-regua__marcas span', r);
    function ir() {
      var v = parseInt(input.value, 10);
      passos.forEach(function (p, k) { p.hidden = k !== v; });
      marcas.forEach(function (m, k) { m.classList.toggle('bv-ativa', k === v); m.classList.toggle('bv-passou', k < v); });
      input.style.setProperty('--p', (v / (passos.length - 1) * 100) + '%');
      input.setAttribute('aria-valuetext', marcas[v] ? marcas[v].textContent : '');
    }
    input.addEventListener('input', ir);
    marcas.forEach(function (m, k) { m.addEventListener('click', function () { input.value = k; ir(); }); });
    ir();
  });

  /* ---------- Baralho de dicas (passe a carta) ---------- */
  $all('[data-bv-baralho]').forEach(function (b) {
    var pilha = b.querySelector('.bv-baralho__pilha');
    var cartas = $all('.bv-carta', pilha);
    var conta = b.querySelector('[data-conta]');
    var ordem = cartas.map(function (_, k) { return k; });
    var vistas = 1;
    function arrumar() {
      ordem.forEach(function (k, pos) {
        var c = cartas[k];
        c.style.zIndex = cartas.length - pos;
        c.style.setProperty('--pos', Math.min(pos, 3));
        c.style.opacity = pos > 3 ? 0 : 1;
        c.setAttribute('aria-hidden', pos !== 0);
        c.tabIndex = pos === 0 ? 0 : -1;
      });
      conta.textContent = (ordem[0] + 1) + ' de ' + cartas.length;
    }
    function passar(dir) {
      if (b._ocupado) return;
      var topo = cartas[ordem[0]];
      if (reduzir || !topo.animate) { ordem.push(ordem.shift()); arrumar(); return; }
      b._ocupado = true;
      var a = topo.animate([
        { transform: 'translate(0,0) rotate(var(--giro))' },
        { transform: 'translate(' + (dir * 115) + '%, -6%) rotate(' + (dir * 14) + 'deg)', opacity: 0 }
      ], { duration: 360, easing: 'cubic-bezier(.4,.1,.6,1)' });
      a.onfinish = function () { ordem.push(ordem.shift()); arrumar(); b._ocupado = false; vistas++; };
    }
    b.querySelector('[data-proxima]').addEventListener('click', function () { passar(1); });
    b.querySelector('[data-anterior]').addEventListener('click', function () { if (b._ocupado) return; ordem.unshift(ordem.pop()); arrumar(); });
    // arrastar: a carta segue o dedo, gira um pouco e, solta longe o bastante, voa para o lado
    var x0 = null, y0 = 0, dx = 0, puxando = false;
    pilha.addEventListener('pointerdown', function (e) {
      if (b._ocupado || e.target.closest('a,button')) return;
      x0 = e.clientX; y0 = e.clientY; dx = 0; puxando = false;
    });
    pilha.addEventListener('pointermove', function (e) {
      if (x0 === null) return;
      dx = e.clientX - x0;
      if (!puxando && Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(e.clientY - y0)) { puxando = true; try { pilha.setPointerCapture(e.pointerId); } catch (er) { /* ok */ } }
      if (!puxando) return;
      var topo = cartas[ordem[0]];
      topo.style.transition = 'none';
      topo.style.transform = 'translateX(' + dx + 'px) rotate(' + (dx / 18) + 'deg)';
    });
    function soltar() {
      if (x0 === null) return;
      x0 = null;
      if (!puxando) return;
      var topo = cartas[ordem[0]];
      topo.style.transition = '';
      if (Math.abs(dx) > 80 && !reduzir && topo.animate) {
        b._ocupado = true;
        var dir = dx > 0 ? 1 : -1;
        var a = topo.animate([
          { transform: 'translateX(' + dx + 'px) rotate(' + (dx / 18) + 'deg)' },
          { transform: 'translate(' + (dir * 130) + '%, -4%) rotate(' + (dir * 18) + 'deg)', opacity: 0 }
        ], { duration: 280, easing: 'ease-out' });
        a.onfinish = function () { topo.style.transform = ''; ordem.push(ordem.shift()); arrumar(); b._ocupado = false; };
      } else if (Math.abs(dx) > 80) { topo.style.transform = ''; ordem.push(ordem.shift()); arrumar(); }
      else { topo.style.transform = ''; }
      puxando = false;
    }
    pilha.addEventListener('pointerup', soltar);
    pilha.addEventListener('pointercancel', soltar);
    arrumar();
  });

  /* ---------- Carteira (toque num cartão para abrir) ---------- */
  $all('[data-bv-carteira]').forEach(function (w) {
    var cartoes = $all('.bv-wcard', w);
    function abrir(k) {
      var mudar = function () { cartoes.forEach(function (c, n) { var on = n === k && c.getAttribute('aria-expanded') !== 'true'; c.setAttribute('aria-expanded', on); }); };
      mudar(); avisar();
    }
    cartoes.forEach(function (c, k) {
      c.querySelector('.bv-wcard__topo').addEventListener('click', function () { abrir(k); });
    });
  });

  /* ---------- Mito ou verdade ---------- */
  $all('[data-bv-quiz] .bv-q').forEach(function (q) {
    var certo = q.getAttribute('data-certo');
    $all('[data-voto]', q).forEach(function (b) {
      b.addEventListener('click', function () {
        if (q.classList.contains('bv-q--feita')) return;
        var ok = b.getAttribute('data-voto') === certo;
        q.classList.add('bv-q--feita', ok ? 'bv-q--acertou' : 'bv-q--errou');
        b.classList.add('bv-escolhido');
        q.querySelector('.bv-q__veredito').textContent = (ok ? 'Acertou! ' : 'Quase! ') + (certo === 'verdade' ? 'É verdade.' : 'É mito.');
        avisar();
      });
    });
    var de_novo = q.querySelector('[data-refazer]');
    if (de_novo) de_novo.addEventListener('click', function () { q.classList.remove('bv-q--feita', 'bv-q--acertou', 'bv-q--errou'); $all('.bv-escolhido', q).forEach(function (x) { x.classList.remove('bv-escolhido'); }); avisar(); });
  });

  /* ---------- Vitrine com setas (cursos) ---------- */
  $all('[data-bv-vitrine]').forEach(function (v) {
    var lista = v.querySelector('.bv-vitrine__lista');
    var ant = v.querySelector('[data-ant]'), prox = v.querySelector('[data-prox]');
    function passo() { var c = lista.querySelector('.bv-poster'); return c ? c.getBoundingClientRect().width + 16 : 300; }
    function marcar() { ant.disabled = lista.scrollLeft < 8; prox.disabled = lista.scrollLeft + lista.clientWidth >= lista.scrollWidth - 8; }
    ant.addEventListener('click', function () { lista.scrollBy({ left: -passo(), behavior: 'smooth' }); });
    prox.addEventListener('click', function () { lista.scrollBy({ left: passo(), behavior: 'smooth' }); });
    lista.addEventListener('scroll', marcar, { passive: true });
    window.addEventListener('resize', marcar);
    marcar();
  });

  /* ---------- Monte suas horas (Prática Extensionista: simulação) ---------- */
  $all('[data-bv-horas]').forEach(function (h) {
    var barra = h.querySelector('.bv-horas__barra');
    var total = h.querySelector('[data-total]');
    var ESCALA = 320, soma = 0;
    function atualizar() { total.textContent = soma; h.classList.toggle('bv-horas--vazio', soma === 0); }
    $all('[data-mais]', h).forEach(function (b) {
      b.addEventListener('click', function () {
        var n = parseInt(b.getAttribute('data-mais'), 10);
        if (soma + n > ESCALA) { barra.classList.remove('bv-treme'); void barra.offsetWidth; barra.classList.add('bv-treme'); return; }
        soma += n;
        var bloco = doc.createElement('span');
        bloco.className = 'bv-horas__bloco bv-horas__bloco--' + n;
        bloco.style.setProperty('--k', n / ESCALA * 100);
        bloco.textContent = n + 'h';
        barra.appendChild(bloco);
        atualizar();
      });
    });
    h.querySelector('[data-zerar]').addEventListener('click', function () { $all('.bv-horas__bloco', barra).forEach(function (x) { x.remove(); }); soma = 0; atualizar(); });
    atualizar();
  });

  /* ---------- Marca-texto que pinta ao aparecer ---------- */
  $all('.bv-frases').forEach(function (f) { aoVer(f, function () { f.classList.add('bv-pintar'); }, 0.4); });

  /* ---------- Passos com linha que enche ao rolar ---------- */
  $all('[data-bv-trilha]').forEach(function (t) {
    var itens = $all('li', t);
    function medir() {
      var r = t.getBoundingClientRect(), vh = window.innerHeight || 800;
      var k = Math.max(0, Math.min(1, (vh * 0.7 - r.top) / Math.max(1, r.height)));
      t.style.setProperty('--enchido', (k * 100) + '%');
      itens.forEach(function (li) { var y = li.getBoundingClientRect().top; li.classList.toggle('bv-aceso', y < vh * 0.7); });
    }
    window.addEventListener('scroll', medir, { passive: true });
    window.addEventListener('resize', medir);
    medir();
    // dentro do iframe do AVA a página não rola (o AVA rola por fora): acende tudo em sequência ao aparecer
    aoVer(t, function () {
      if (window.parent !== window) itens.forEach(function (li, k) { setTimeout(function () { li.classList.add('bv-aceso'); t.style.setProperty('--enchido', ((k + 1) / itens.length * 100) + '%'); }, reduzir ? 0 : 280 * k); });
    }, 0.2);
  });
})();
