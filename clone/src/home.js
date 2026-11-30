import { html, nothing } from 'lit';
import './imagem.js';
import { obterManifesto, urlConteudo, base, MODALIDADES } from './estado.js';
import { cabecalho, widgetAvisos } from './inicial.js';

// Home da organização no AVA ("Meu local", /d2l/home/6673), com o widget "Minhas Disciplinas"
// mostrando só os três cursos Boas-vindas (um por modalidade).

let carregandoCursos = true;
let maisLinks = false;

export function prepararHome() {
	// O d2l-my-courses busca as matrículas e mostra o spinner (100 px) antes dos cards.
	carregandoCursos = true;
	setTimeout(() => { carregandoCursos = false; redesenhar(); }, 700);
}

function redesenhar() { import('./main.js').then((m) => m.desenhar()); }

// Barra de links da organização (ícones reais do AVA). Os 8 primeiros cabem na linha; o 9º aparece em "Exibir mais links".
const LINKS_ORG = [
	{ nome: 'Atividade Complementar', icone: './ava/org-atividade-complementar.png' },
	{ nome: 'Bagagem', icone: './ava/org-bagagem.png' },
	{ nome: 'Calendário Acadêmico', icone: './ava/org-calendario.png', href: 'https://anchieta.br/calendarios-academico-unianchieta/' },
	{ nome: 'Dúvidas sobre o AVA', icone: './ava/org-duvidas-ava.png' },
	{ nome: 'Normas Laboratórios', icone: './ava/org-normas.svg' },
	{ nome: 'Minha Biblioteca', icone: './ava/org-biblioteca.svg' },
	{ nome: 'Ouvidoria', icone: './ava/org-ouvidoria.svg', href: 'https://anchieta.br/ouvidoria/' },
	{ nome: 'Prática Extensionista', icone: './ava/org-pratica.png' },
	{ nome: 'Secretaria Virtual', icone: './ava/org-secretaria.svg', href: 'https://app.anchieta.br/aluno-online/solicitacao-servicos' }
];

function barraOrganizacao() {
	return html`
	<nav class="d2l-navigation-s-main bv-nav-org ${maisLinks ? 'bv-mais-links' : ''}" aria-label="Barra de navegação da organização">
		<div class="d2l-navigation-s-centerer"><div class="d2l-navigation-s-gutters">
			<div class="d2l-navigation-main-ib-list">
				${LINKS_ORG.map((l) => html`
				<div class="d2l-navigation-ib-item">
					<a class="d2l-navigation-ib-item-link" href="${l.href || 'javascript:void(0)'}" target="${l.href ? '_blank' : nothing}" rel="${l.href ? 'noopener' : nothing}" title="${l.nome}">
						<img class="d2l-navigation-ib-item-icon" src="${l.icone}" alt="">
						<span class="d2l-navigation-ib-item-link-text">${l.nome}</span>
					</a>
				</div>`)}
			</div>
		</div></div>
		<div class="d2l-navigation-main-ib-bottom-cap"></div>
		<button class="bv-mais-links-botao" type="button" aria-expanded="${maisLinks}" aria-label="${maisLinks ? 'Exibir menos links' : 'Exibir mais links'}" title="${maisLinks ? 'Exibir menos links' : 'Exibir mais links'}" @click="${() => { maisLinks = !maisLinks; redesenhar(); }}">
			<d2l-icon icon="${maisLinks ? 'tier1:chevron-up' : 'tier1:chevron-down'}"></d2l-icon>
		</button>
	</nav>`;
}

function cardCurso(mod) {
	const href = base(mod.id);
	const id = `bv-curso-${mod.id}`;
	return html`
	<div class="bv-matricula" id="${id}">
		<d2l-card text="${mod.curso}, ${mod.codigo}" href="${href}">
			<div slot="header" aria-hidden="true">
				<div class="d2l-enrollment-card-image-container">
					<bv-imagem class="d2l-organization-image" variante="tile" src="${urlConteudo(mod.imagem)}" alvo="2400×960 (2,5:1)" rotulo="Capa do curso · ${mod.nome}" style="--bv-imagem-posicao: center"></bv-imagem>
				</div>
			</div>
			<div class="d2l-enrollment-card-content-flex" slot="content" aria-hidden="true">
				<div class="d2l-organization-name">${mod.curso}</div>
				<div class="d2l-body-small"><span class="d2l-organization-code">${mod.codigo}</span></div>
			</div>
			<d2l-dropdown-more slot="actions" translucent visible-on-ancestor text="Configurações do curso ${mod.curso}">
				<d2l-dropdown-menu>
					<d2l-menu label="Configurações do curso ${mod.curso}">
						<d2l-menu-item text="Fixar"></d2l-menu-item>
						<d2l-menu-item text="Alterar imagem"></d2l-menu-item>
					</d2l-menu>
				</d2l-dropdown-menu>
			</d2l-dropdown-more>
		</d2l-card>
	</div>`;
}

export function paginaHome() {
	const m = obterManifesto();
	const mods = (m.modalidades || []).filter((x) => MODALIDADES.includes(x.id));
	return html`
	<div class="bv-pagina bv-home">
		${cabecalho('', { emCurso: false })}
		${barraOrganizacao()}
		<main class="d2l-page-main" id="conteudo-principal">
			<div class="d2l-course-banner-container">
				<div class="bv-banner bv-banner-home">
					<img class="bv-banner-home-imagem" src="./ava/banner-home.svg" alt="">
				</div>
			</div>
			<div class="d2l-page-main-padding">
				<div class="homepage-container bv-home-container">
					<div class="homepage-col-8">
						<div class="d2l-widget d2l-custom-widget bv-widget-vazio" role="region" aria-label="Verificação Adimplencia"></div>
						<div class="d2l-widget d2l-tile" role="region" aria-labelledby="bv-titulo-disciplinas">
							<div class="d2l-widget-header"><div class="d2l-homepage-header-wrapper"><h2 class="d2l-heading vui-heading-4" id="bv-titulo-disciplinas">Minhas Disciplinas</h2></div></div>
							<div class="d2l-widget-content-padding bv-minhas-disciplinas">
								${carregandoCursos
									? html`<div class="d2l-spinner-container bv-spinner-cursos"><d2l-loading-spinner size="100"></d2l-loading-spinner></div>`
									: html`<div class="course-card-grid">${mods.map(cardCurso)}</div>
										<d2l-link class="bv-todos-cursos" href="javascript:void(0)">Exibir Todos os Cursos (${mods.length})</d2l-link>`}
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
