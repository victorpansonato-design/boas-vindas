import { html, nothing } from 'lit';
import { unsafeHTML } from 'lit/directives/unsafe-html.js';
import './imagem.js';
import { obterManifesto, topicosDaUnidade, progressoDaUnidade, situacaoLiberacao, urlConteudo, concluidos, base, modalidadeInfo } from './estado.js';

let carregandoModulos = true;
let avisosFechados = new Set();

export function prepararInicial() {
	// O widget de módulos do AVA mostra o spinner enquanto busca as unidades.
	carregandoModulos = true;
	setTimeout(() => { carregandoModulos = false; import('./main.js').then((m) => m.desenhar()); }, 650);
}

function iniciais(nome) {
	return nome.split(/\s+/).filter(Boolean).slice(0, 2).map((p) => p[0]).join('').toUpperCase();
}

// tituloCurso vazio = home da organização (sem nome de curso e sem o ícone de e-mail, como no AVA).
export function cabecalho(tituloCurso, { emCurso = true } = {}) {
	const aluno = 'Aluno(a) Demonstração';
	return html`
	<d2l-labs-navigation class="bv-nav">
		<d2l-labs-navigation-main-header>
			<div class="d2l-labs-navigation-header-left" slot="left">
				<div class="bv-nav-hamburguer">
					<d2l-labs-navigation-button-icon icon="tier3:menu-hamburger" text="Menu" text-hidden></d2l-labs-navigation-button-icon>
				</div>
				<div class="d2l-navigation-s-header-logo-area">
					<d2l-labs-navigation-link-icon class="d2l-navigation-s-home-icon" text="Meu local" href="#/" icon="tier1:home" text-hidden></d2l-labs-navigation-link-icon>
					<span class="bv-separador" aria-hidden="true"></span>
					<a class="d2l-navigation-s-logo" href="#/" aria-label="UniAnchieta"><img src="./ava/logo.png" alt=""></a>
					${tituloCurso ? html`<span class="bv-separador" aria-hidden="true"></span>
					<div class="d2l-navigation-s-title-container"><a class="d2l-navigation-s-link" href="${base()}" title="${tituloCurso}">${tituloCurso}</a></div>` : nothing}
				</div>
			</div>
			<div class="d2l-labs-navigation-header-right" slot="right">
				<div class="d2l-navigation-s-course-menu">
					<d2l-labs-navigation-button-icon icon="tier3:classes" text="Selecionar um curso..." text-hidden></d2l-labs-navigation-button-icon>
				</div>
				<span class="bv-separador bv-sep-curso" aria-hidden="true"></span>
				<div class="d2l-navigation-s-notifications">
					${emCurso ? html`<div class="bv-notificacao"><d2l-labs-navigation-button-icon icon="tier3:email" text="Alertas de Mensagem" text-hidden></d2l-labs-navigation-button-icon><span class="bv-ponto"></span></div>` : nothing}
					<div class="bv-notificacao"><d2l-labs-navigation-button-icon icon="tier3:discussions" text="Alertas de subscrições" text-hidden></d2l-labs-navigation-button-icon></div>
					<div class="bv-notificacao"><d2l-labs-navigation-button-icon icon="tier3:notification-bell" text="Alertas de Atualização" text-hidden></d2l-labs-navigation-button-icon><span class="bv-ponto"></span></div>
				</div>
				<span class="bv-separador" aria-hidden="true"></span>
				<button class="d2l-navigation-s-personal-menu" type="button" aria-label="${aluno}, avatar">
					<span class="bv-avatar" aria-hidden="true">${iniciais('Aluno Demonstracao')}</span>
					<span class="d2l-navigation-s-personal-menu-text">${aluno}</span>
				</button>
			</div>
		</d2l-labs-navigation-main-header>
	</d2l-labs-navigation>`;
}

const iconesBarra = {
	'Conquistas': './ava/conquistas.svg',
	'Grupos': './ava/grupos.png',
	'Notas': './ava/notas.png',
	'Pessoas': './ava/pessoas.png',
	'Progresso da Classe': './ava/progresso.png'
};

function barraDeLinks(links) {
	return html`
	<nav class="d2l-navigation-s-main" aria-label="Barra de navegação do curso">
		<div class="d2l-navigation-s-centerer"><div class="d2l-navigation-s-gutters">
			<div class="d2l-navigation-main-ib-list">
				${links.map((nome) => html`
				<div class="d2l-navigation-ib-item">
					<a class="d2l-navigation-ib-item-link" href="javascript:void(0)" title="${nome}">
						<img class="d2l-navigation-ib-item-icon" src="${iconesBarra[nome] || './ava/tarefas.png'}" alt="">
						<span class="d2l-navigation-ib-item-link-text">${nome}</span>
					</a>
				</div>`)}
			</div>
		</div></div>
		<div class="d2l-navigation-main-ib-bottom-cap"></div>
	</nav>`;
}

function proximoTopico(unidade) {
	const topicos = topicosDaUnidade(unidade);
	return topicos.find((t) => !concluidos()[t.id]) || topicos[0];
}

function cardModulo(unidade) {
	const { feitos, total, completa } = progressoDaUnidade(unidade);
	const { liberada, rotulo } = situacaoLiberacao(unidade);
	const proximo = proximoTopico(unidade);
	const href = liberada && proximo ? `${base()}/u/${unidade.id}/t/${proximo.id}` : undefined;
	const idLink = `bv-proximo-${unidade.id}`;
	return html`
	<div class="bv-vtoc-celula ${liberada ? '' : 'bv-bloqueada'}">
		<d2l-card align-center class="d2l-vtoc-module-tile" href="${href ?? nothing}" text="${unidade.titulo}">
			<bv-imagem slot="header" class="d2l-vtoc-module-img" src="${urlConteudo(unidade.capa)}" alvo="2400×727" rotulo="Capa · Unidade ${unidade.numero}"></bv-imagem>
			<div slot="content">
				<div class="d2l-vtoc-module-title">${unidade.titulo}</div>
				${unidade.descricao ? html`<div class="bv-vtoc-description">${unidade.descricao}</div>` : nothing}
				<d2l-meter-linear max="${total}" value="${feitos}" text="Tópicos concluídos"></d2l-meter-linear>
				${!liberada && rotulo ? html`<div class="bv-vtoc-liberacao"><d2l-icon icon="tier1:lock-locked"></d2l-icon><span>${rotulo}</span></div>` : nothing}
				${liberada && rotulo && feitos === 0 ? html`<div class="bv-vtoc-liberacao bv-vtoc-liberacao-aberta"><d2l-icon icon="tier1:calendar"></d2l-icon><span>${rotulo}</span></div>` : nothing}
			</div>
			<div slot="footer">
				${!liberada
					? html`<d2l-icon class="bv-vtoc-rodape-icone" icon="tier1:lock-locked" aria-label="Bloqueada"></d2l-icon>`
					: completa
						? html`<d2l-icon class="d2l-vtoc-module-complete bv-vtoc-rodape-icone" icon="tier1:check" aria-label="Concluída"></d2l-icon>`
						: html`<d2l-card-footer-link id="${idLink}" icon="${proximo.tipo === 'video' ? 'tier1:file-video' : 'tier1:file-document'}" text="Próximo tópico: ${proximo.titulo}" href="${base()}/u/${unidade.id}/t/${proximo.id}"><d2l-tooltip slot="tooltip" for="${idLink}" position="top">Próximo tópico: ${proximo.titulo}</d2l-tooltip></d2l-card-footer-link>`}
			</div>
		</d2l-card>
	</div>`;
}

function formatarData(iso) {
	const d = new Date(iso);
	const meses = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'];
	const hh = d.toLocaleTimeString('pt-BR', { hour: 'numeric', minute: '2-digit', timeZone: 'America/Sao_Paulo' });
	return `${d.getDate()} de ${meses[d.getMonth()]} de ${d.getFullYear()} ${hh}`;
}

export function widgetAvisos(avisos) {
	const visiveis = avisos.filter((a) => !avisosFechados.has(a.id));
	return html`
	<div class="d2l-widget d2l-tile" role="region" aria-labelledby="bv-titulo-avisos">
		<div class="d2l-widget-header">
			<div class="d2l-homepage-header-wrapper"><h2 class="d2l-heading vui-heading-4" id="bv-titulo-avisos">Fique Atento!</h2></div>
			<d2l-button-icon class="bv-widget-menu" icon="tier1:chevron-down" text="Ações para Fique Atento!"></d2l-button-icon>
		</div>
		<div class="d2l-widget-content-padding">
			${visiveis.length === 0 ? html`<div class="bv-sem-avisos">Não há nenhum aviso a ser exibido.</div>` : visiveis.map((a) => html`
			<article class="bv-aviso">
				<div class="bv-aviso-topo">
					<h3 class="bv-aviso-titulo"><a href="javascript:void(0)">${a.titulo}</a></h3>
					<d2l-button-icon icon="tier1:close-default" text="Ignorar este aviso" @click="${() => { avisosFechados.add(a.id); import('./main.js').then((m) => m.desenhar()); }}"></d2l-button-icon>
				</div>
				<div class="bv-aviso-data">Postado ${formatarData(a.data)}</div>
				<div class="bv-aviso-corpo">${unsafeHTML(a.html || '')}</div>
				${a.imagem ? html`<bv-imagem class="bv-aviso-imagem" variante="aviso" src="${urlConteudo(a.imagem)}" alvo="livre (ex.: 1080×1080)" rotulo="Imagem do aviso"></bv-imagem>` : nothing}
			</article>`)}
		</div>
	</div>`;
}

export function paginaInicial() {
	const m = obterManifesto();
	const { curso } = m;
	const mod = modalidadeInfo();
	return html`
	<div class="bv-pagina" data-modalidade="${mod.id}">
		${cabecalho(mod.curso)}
		${barraDeLinks(curso.navbar || [])}
		<main class="d2l-page-main" id="conteudo-principal">
			<div class="d2l-course-banner-container">
				<div class="bv-banner">
					<bv-imagem class="bv-banner-imagem" variante="banner" src="${urlConteudo(mod.banner || mod.imagem || curso.banner)}" alvo="2400×960" rotulo="Banner do curso" style="--bv-imagem-posicao: center"></bv-imagem>
					<div class="d2l-image-banner-course-name"><h1 class="bv-banner-titulo">${mod.curso}</h1></div>
				</div>
			</div>
			<div class="d2l-page-main-padding">
				<div class="bv-titulo-pagina">
					<div class="d2l-page-title">${mod.codigo}</div>
				</div>
				<div class="homepage-container">
					<div class="homepage-col-8">
						<div class="d2l-widget d2l-tile" role="region" aria-labelledby="bv-titulo-modulos">
							<div class="d2l-widget-header"><div class="d2l-homepage-header-wrapper"><h2 class="d2l-heading vui-heading-4" id="bv-titulo-modulos">${curso.widgetModulos || 'Módulos'}</h2></div></div>
							<div class="d2l-widget-content-padding">
								${carregandoModulos
									? html`<div class="d2l-spinner-container"><d2l-loading-spinner size="50"></d2l-loading-spinner></div>`
									: html`<div class="d2l-vtoc-container">${m.unidades.map(cardModulo)}</div>
										<d2l-button-subtle class="d2l-vtoc-see-all-modules-btn" text="Exibir tudo"></d2l-button-subtle>`}
							</div>
						</div>
					</div>
					<div class="homepage-col-4">${widgetAvisos(m.avisos || [])}</div>
				</div>
			</div>
		</main>
		<footer class="d2l-footer">
			<div class="bv-rodape-texto">Desenvolvido pela</div>
			<div class="bv-rodape-marca" aria-label="D2L Brightspace"><span>D2L</span> BRIGHTSP<span class="bv-a">A</span>CE</div>
		</footer>
	</div>`;
}
