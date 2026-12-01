import { html, nothing } from 'lit';
import { obterManifesto, obterEstado, atualizarEstado, topicosDaUnidade, progressoDaUnidade, unidadePorId, marcarConcluido, situacaoLiberacao, urlConteudo, concluidos, base, modalidadeInfo } from './estado.js';

const LARGURA_MOVEL = 929;
let carregandoTela = true;      // #loadingscreen (75px) ao entrar no visualizador
let carregandoTopico = true;    // spinner sobre o quadro ao trocar de tópico
let alturaQuadro = 0;
let topicoMontado = null;
let ouvinteMensagens = null;
let ouvinteResize = null;
let observadorAltura = null;
let medindoDireto = false;

function movel() { return window.innerWidth <= LARGURA_MOVEL; }
function pequeno() { return window.innerWidth <= 767; }

function barraAberta() {
	const v = obterEstado().barraLateralAberta;
	if (movel()) return sessaoBarraMovel;
	return v === null ? true : v;
}
let sessaoBarraMovel = false;
// No celular, o AVA abre a unidade com a gaveta de tópicos aberta por cima do conteúdo.
let abrirGavetaAoEntrar = false;

function alternarBarra() {
	const aberta = barraAberta();
	if (movel()) sessaoBarraMovel = !aberta;
	atualizarEstado({ barraLateralAberta: !aberta });
}

function navegar(hash) { if (location.hash !== hash) location.hash = hash; }

// Sequência da unidade: tópicos visíveis + "Fim da unidade"
function sequencia(unidade) {
	return [...topicosDaUnidade(unidade).map((t) => ({ tipo: 'topico', t })), { tipo: 'fim' }];
}

function posicao(rota, unidade) {
	const seq = sequencia(unidade);
	if (rota.nome === 'fim') return seq.length - 1;
	const i = seq.findIndex((s) => s.tipo === 'topico' && s.t.id === rota.topico);
	return i < 0 ? 0 : i;
}

function hashDe(unidade, item) {
	return item.tipo === 'fim' ? `${base()}/u/${unidade.id}/fim` : `${base()}/u/${unidade.id}/t/${item.t.id}`;
}

function iconeTopico(t) {
	return t.tipo === 'video' ? 'tier1:file-video' : 'tier1:browser';
}

function cabecalhoLicao(unidade, total) {
	const m = obterManifesto();
	const { feitos, total: tot } = progressoDaUnidade(unidade);
	return html`
	<div class="m-module-heading">
		<div class="border">
			<div class="d2l-lesson-header">
				<a class="d2l-header-lesson-link" href="${`${base()}/u/${unidade.id}/t/${topicosDaUnidade(unidade)[0]?.id}`}">
					<div class="title-container">
						<div class="title">
							<div class="unit-info"><span>${modalidadeInfo().curso}</span><d2l-icon icon="tier1:bullet"></d2l-icon><span>Unidade ${unidade.numero} de ${total}</span></div>
							<span class="module-title">${unidade.titulo}</span>
						</div>
						<d2l-meter-circle class="d2l-progress" foreground-light value="${feitos}" max="${tot}"></d2l-meter-circle>
					</div>
				</a>
			</div>
		</div>
	</div>`;
}

function barraLateral(unidade, rota) {
	const m = obterManifesto();
	const estado = obterEstado();
	const topicos = topicosDaUnidade(unidade);
	const atual = rota.nome === 'fim' ? '__fim' : (rota.topico || topicos[0]?.id);
	return html`
	<div id="sidebar">
		${cabecalhoLicao(unidade, m.unidades.length)}
		<div id="content">
			<div class="module-content">
				<ul class="module-item-list">
					${topicos.map((t, i) => html`
					<li>
						<div class="d2l-activity-link ${t.id === atual ? 'is-current' : ''} ${i < topicos.length - 1 ? 'show-underline' : ''}">
							<div class="outer-container">
								<a class="content-container" href="${base()}/u/${unidade.id}/t/${t.id}" aria-current="${t.id === atual ? 'page' : 'false'}">
									<span class="title-and-completion">
										<span class="title-container">
											<d2l-icon icon="${iconeTopico(t)}"></d2l-icon>
											<span class="d2l-activity-link-title">${t.titulo}</span>
										</span>
										${concluidos()[t.id] ? html`<d2l-icon class="bv-concluido" icon="tier1:check" aria-label="concluído"></d2l-icon>` : nothing}
									</span>
								</a>
							</div>
						</div>
					</li>`)}
				</ul>
				<div class="d2l-sequence-end ${atual === '__fim' ? 'd2l-asv-current' : ''}">
					<a class="d2l-sequence-end-link" href="${base()}/u/${unidade.id}/fim">Fim da unidade</a>
				</div>
			</div>
		</div>
	</div>`;
}

function telaFim(unidade) {
	const { feitos, total, completa } = progressoDaUnidade(unidade);
	return html`
	<div class="bv-fim">
		<d2l-meter-circle class="bv-fim-medidor" value="${feitos}" max="${total}"></d2l-meter-circle>
		${completa
			? html`<h2 class="bv-fim-titulo">Parabéns!</h2><p class="bv-fim-texto">Você concluiu todas as atividades nesta unidade. Bom trabalho!</p>`
			: html`<h2 class="bv-fim-titulo">Quase lá!</h2><p class="bv-fim-texto">Você concluiu ${feitos} de ${total} atividades nesta unidade.</p>`}
		<d2l-button primary @click="${() => navegar(base())}">Concluído!</d2l-button>
	</div>`;
}

export function visualizador(rota) {
	const m = obterManifesto();
	const unidade = unidadePorId(rota.unidade) || m.unidades[0];
	const seq = sequencia(unidade);
	const pos = posicao(rota, unidade);
	const item = seq[pos];
	const aberta = barraAberta();
	const titulo = item.tipo === 'fim' ? 'Fim da unidade' : item.t.titulo;
	const ehHtml = item.tipo === 'topico' && item.t.tipo !== 'video';
	document.title = titulo;
	return html`
	<div class="sv ${aberta ? '' : 'sv-fechada'}" style="--dynamic-viewframe-height:${window.innerHeight}px">
		<div id="loadingscreen" class="${carregandoTela ? '' : 'finished'}"><d2l-loading-spinner size="75"></d2l-loading-spinner></div>
		<d2l-labs-navigation-band></d2l-labs-navigation-band>
		<header class="topbar">
			<div id="container">
				<div id="header-left">
					<div id="header-left-inner">
						<div class="back-to-module"><d2l-labs-navigation-link-back text="Voltar" href="${base()}"></d2l-labs-navigation-link-back></div>
						<div class="flyout-menu">
							<d2l-icon class="flyout-divider" icon="tier2:divider-big"></d2l-icon>
							<div class="d2l-flyout-menu">
								<d2l-labs-navigation-button-icon class="flyout-icon" icon="${aberta ? 'tier1:close-default' : 'tier1:menu-hamburger'}" text="${aberta ? 'Recolher barra lateral de navegação' : 'Expandir barra lateral de navegação'}" text-hidden @click="${alternarBarra}"></d2l-labs-navigation-button-icon>
							</div>
						</div>
					</div>
				</div>
				<div class="topic-name hidden-small"><h1>${titulo}</h1></div>
				<div id="header-right">
					<d2l-labs-navigation-button-icon class="iterator prev-button" icon="tier3:chevron-left-circle" text="Atividade anterior" text-hidden ?disabled="${pos === 0}" @click="${() => pos > 0 && navegar(hashDe(unidade, seq[pos - 1]))}"></d2l-labs-navigation-button-icon>
					<d2l-icon class="flyout-divider" icon="tier2:divider-big"></d2l-icon>
					<d2l-labs-navigation-button-icon class="iterator next-button" icon="tier3:chevron-right-circle" text="Próxima atividade" text-hidden ?disabled="${pos >= seq.length - 1}" @click="${() => pos < seq.length - 1 && navegar(hashDe(unidade, seq[pos + 1]))}"></d2l-labs-navigation-button-icon>
				</div>
			</div>
		</header>
		<div id="view-container">
			<div id="viewframe-fog-of-war" class="${aberta && movel() ? 'show' : ''}" @click="${alternarBarra}"></div>
			<div id="sidebar-container" class="${aberta ? '' : 'offscreen hide-overflow prevent-offscreen-interaction'}">${barraLateral(unidade, rota)}</div>
			<div id="viewframe">
				${item.tipo === 'fim'
					? telaFim(unidade)
					: html`
					${ehHtml ? html`<div class="bv-acoes-arquivo">
						<d2l-button-subtle icon="tier1:print" text="Imprimir" @click="${imprimir}"></d2l-button-subtle>
						<d2l-button-subtle icon="tier1:download" text="Baixar" @click="${() => baixar(item.t)}"></d2l-button-subtle>
					</div>` : nothing}
					<div class="d2l-sequences-content-container">
						<div id="loading-spinner-container" class="${carregandoTopico ? '' : 'd2l-sequences-hide'}"><d2l-loading-spinner size="75"></d2l-loading-spinner></div>
						<iframe id="bv-quadro-topico" title="${item.t.titulo}" style="${alturaQuadro ? `height:${alturaQuadro}px` : ''}"></iframe>
					</div>`}
			</div>
		</div>
	</div>`;
}

function imprimir() {
	const q = document.getElementById('bv-quadro-topico');
	try { q.contentWindow.focus(); q.contentWindow.print(); } catch (e) { window.print(); }
}

function baixar(t) {
	const a = document.createElement('a');
	a.href = urlConteudo(t.arquivo);
	a.download = t.arquivo.split('/').pop();
	document.body.appendChild(a); a.click(); a.remove();
}

function paginaEmProducao(t) {
	return `<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{margin:0;font-family:Lato,'Lucida Sans Unicode',sans-serif;color:#494c4e;padding:.4rem .75rem}
.c{max-width:560px;margin:48px auto;text-align:center;padding:32px 24px;border:1px dashed #cdd5dc;border-radius:12px;background:#f9fbff}
.ch{color:#ffcc33;font-weight:700;font-size:22px;letter-spacing:-3px}
h2{color:#202122;font-size:22px;margin:8px 0}p{margin:6px 0;font-size:15px;line-height:1.5}code{font-size:13px;background:#e3e9f1;border-radius:4px;padding:2px 6px}</style></head>
<body><div class="c"><div class="ch">››››</div><h2>Conteúdo em produção</h2><p>Este tópico ainda está sendo criado.</p><p><code>conteudo/${t.arquivo}</code></p></div></body></html>`;
}

function enviarConfig(quadro) {
	const e = obterEstado();
	try { quadro.contentWindow.postMessage({ bv: 'config', pendencias: !!e.pendencias, modalidade: e.modalidade }, '*'); } catch (err) { /* ignora */ }
}

function ajustarAltura(alt) {
	if (!alt || alt < 1 || alt > 10000) return;
	alturaQuadro = Math.ceil(alt);
	const q = document.getElementById('bv-quadro-topico');
	if (q) q.style.height = `${alturaQuadro}px`;
}

async function carregarTopico(unidade, t) {
	const q = document.getElementById('bv-quadro-topico');
	if (!q) return;
	carregandoTopico = true;
	alturaQuadro = 0;
	medindoDireto = false;
	q.style.height = '';
	if (observadorAltura) { observadorAltura.disconnect(); observadorAltura = null; }
	const inicio = performance.now();
	let existe = false;
	try { existe = (await fetch(urlConteudo(t.arquivo), { method: 'HEAD', cache: 'no-store' })).ok; } catch (e) { existe = false; }
	await new Promise((r) => setTimeout(r, Math.max(0, 420 - (performance.now() - inicio))));
	if (topicoMontado !== `${unidade.id}/${t.id}/${t.arquivo}`) return;
	q.onload = () => {
		enviarConfig(q);
		// Mesmo domínio no clone: mede a altura do conteúdo, como o AVA faz com o iframe do tópico.
		// Mede o fim real do conteúdo (último elemento + margens), nunca documentElement.scrollHeight:
		// este é sempre >= altura atual do iframe e por isso nunca diminui (deixava área branca rolável no fim).
		try {
			const doc = q.contentDocument;
			const janela = doc.defaultView;
			const medir = () => {
				const corpo = doc.body;
				if (!corpo) return;
				let fim = 0;
				for (const filho of corpo.children) {
					if (/^(SCRIPT|STYLE|TEMPLATE|LINK)$/.test(filho.tagName)) continue;
					const estilo = janela.getComputedStyle(filho);
					if (estilo.position === 'fixed' || estilo.display === 'none') continue;
					fim = Math.max(fim, filho.getBoundingClientRect().bottom + (parseFloat(estilo.marginBottom) || 0));
				}
				const ec = janela.getComputedStyle(corpo);
				fim += (parseFloat(ec.paddingBottom) || 0) + (parseFloat(ec.marginBottom) || 0) + (janela.scrollY || 0);
				ajustarAltura(Math.max(Math.ceil(fim), 120));
			};
			medindoDireto = true;
			medir();
			observadorAltura = new ResizeObserver(medir);
			if (doc.body) { observadorAltura.observe(doc.body); for (const filho of doc.body.children) observadorAltura.observe(filho); }
			janela.addEventListener('load', medir);
			setTimeout(medir, 400); setTimeout(medir, 1500);
		} catch (e) { medindoDireto = false; /* conteúdo de outro domínio: depende do lti.frameResize */ }
		setTimeout(() => { carregandoTopico = false; import('./main.js').then((m) => m.desenhar()); }, 120);
		marcarConcluido(t.id);
	};
	if (existe) { q.removeAttribute('srcdoc'); q.src = `${urlConteudo(t.arquivo)}`; }
	else { q.removeAttribute('src'); q.srcdoc = paginaEmProducao(t); }
}

export function montarVisualizador(rota, entrando) {
	const m = obterManifesto();
	const unidade = unidadePorId(rota.unidade) || m.unidades[0];
	if (!situacaoLiberacao(unidade).liberada) { navegar(base()); return; }
	if (rota.nome === 'topico' && !rota.topico) {
		const primeiro = topicosDaUnidade(unidade)[0];
		if (primeiro) { navegar(`${base()}/u/${unidade.id}/t/${primeiro.id}`); return; }
	}
	if (entrando) {
		carregandoTela = true;
		abrirGavetaAoEntrar = movel();
		setTimeout(() => { carregandoTela = false; import('./main.js').then((mm) => mm.desenhar()); }, 550);
		instalarOuvintes();
	}
	if (rota.nome === 'fim') { topicoMontado = `fim/${unidade.id}`; return; }
	const t = topicosDaUnidade(unidade).find((x) => x.id === rota.topico);
	if (!t) { navegar(base()); return; }
	const chave = `${unidade.id}/${t.id}/${t.arquivo}`;
	if (topicoMontado !== chave) {
		topicoMontado = chave;
		if (movel()) sessaoBarraMovel = abrirGavetaAoEntrar;
		abrirGavetaAoEntrar = false;
		requestAnimationFrame(() => carregarTopico(unidade, t));
	}
}

function instalarOuvintes() {
	if (ouvinteMensagens) return;
	ouvinteMensagens = (ev) => {
		let dados = ev.data;
		if (typeof dados === 'string') { try { dados = JSON.parse(dados); } catch (e) { return; } }
		if (!dados || typeof dados !== 'object') return;
		// Quando o clone mede o conteúdo direto (mesmo domínio), essa medida manda; o lti.frameResize fica para conteúdo externo.
		if (dados.subject === 'lti.frameResize') { if (!medindoDireto) ajustarAltura(Number(dados.height)); return; }
		if (dados.bv === 'proximo') {
			const m = obterManifesto();
			const hash = location.hash.replace(/^#\/?/, '').split('/').slice(2); // remove c/<modalidade>
			const unidadeAtual = unidadePorId(hash[1]) || m.unidades[0];
			if (dados.id) {
				const dono = m.unidades.find((u) => topicosDaUnidade(u).some((t) => t.id === dados.id));
				if (dono) { navegar(`${base()}/u/${dono.id}/t/${dados.id}`); return; }
			}
			const seq = sequencia(unidadeAtual);
			const pos = posicao({ nome: hash[2] === 'fim' ? 'fim' : 'topico', topico: hash[3] }, unidadeAtual);
			if (pos < seq.length - 1) navegar(hashDe(unidadeAtual, seq[pos + 1]));
		}
		if (dados.bv === 'pronto') {
			const q = document.getElementById('bv-quadro-topico');
			if (q) enviarConfig(q);
		}
	};
	window.addEventListener('message', ouvinteMensagens);
	ouvinteResize = () => import('./main.js').then((mm) => mm.desenhar());
	window.addEventListener('resize', ouvinteResize);
}

export function desmontarVisualizador() {
	topicoMontado = null;
	carregandoTela = true;
	carregandoTopico = true;
	if (observadorAltura) { observadorAltura.disconnect(); observadorAltura = null; }
	if (ouvinteMensagens) { window.removeEventListener('message', ouvinteMensagens); ouvinteMensagens = null; }
	if (ouvinteResize) { window.removeEventListener('resize', ouvinteResize); ouvinteResize = null; }
}

export function reenviarConfig() {
	const q = document.getElementById('bv-quadro-topico');
	if (q) enviarConfig(q);
}

export { pequeno };
