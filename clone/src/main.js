import '@brightspace-ui/core/components/typography/typography.js';
import '@brightspace-ui/core/components/colors/colors.js';
import '@brightspace-ui/core/components/icons/icon.js';
import '@brightspace-ui/core/components/card/card.js';
import '@brightspace-ui/core/components/card/card-footer-link.js';
import '@brightspace-ui/core/components/meter/meter-linear.js';
import '@brightspace-ui/core/components/meter/meter-circle.js';
import '@brightspace-ui/core/components/button/button.js';
import '@brightspace-ui/core/components/button/button-icon.js';
import '@brightspace-ui/core/components/button/button-subtle.js';
import '@brightspace-ui/core/components/loading-spinner/loading-spinner.js';
import '@brightspace-ui/core/components/tooltip/tooltip.js';
import '@brightspace-ui/core/components/alert/alert-toast.js';
import '@brightspace-ui/core/components/link/link.js';
import '@brightspace-ui/labs/components/navigation/navigation.js';
import '@brightspace-ui/labs/components/navigation/navigation-band.js';
import '@brightspace-ui/labs/components/navigation/navigation-main-header.js';
import '@brightspace-ui/labs/components/navigation/navigation-link-icon.js';
import '@brightspace-ui/labs/components/navigation/navigation-link-back.js';
import '@brightspace-ui/labs/components/navigation/navigation-button-icon.js';
import '@brightspace-ui/labs/components/navigation/navigation-notification-icon.js';

import { render } from 'lit';
import '@brightspace-ui/core/components/dropdown/dropdown-more.js';
import '@brightspace-ui/core/components/dropdown/dropdown-menu.js';
import '@brightspace-ui/core/components/menu/menu.js';
import '@brightspace-ui/core/components/menu/menu-item.js';
import { carregarManifesto, obterManifesto, aoMudarEstado, cursoCompleto, recarregarDoArmazenamento, definirModalidade, progressoAtual, atualizarProgresso, modalidadeInfo, MODALIDADES } from './estado.js';
import { paginaInicial, prepararInicial } from './inicial.js';
import { paginaHome, prepararHome } from './home.js';
import { visualizador, montarVisualizador, desmontarVisualizador } from './visualizador.js';
import { montarPainel } from './painel.js';

const parametros = new URLSearchParams(location.search);
export const embutido = parametros.get('embed') === '1';
const semPainel = parametros.get('apresentacao') === '0' || embutido;

document.documentElement.lang = 'pt-BR';
document.documentElement.setAttribute('data-lang-default', 'pt-br');

const app = document.getElementById('app');

// Rotas:
//   #/                          home do AVA ("Meu local") com os 3 cursos Boas-vindas
//   #/c/<modalidade>            página inicial do curso daquela modalidade
//   #/c/<modalidade>/u/<u>/t/<t>  tópico no visualizador
//   #/c/<modalidade>/u/<u>/fim  fim da unidade
export function rotaAtual() {
	const h = location.hash.replace(/^#\/?/, '');
	const partes = h.split('/').filter(Boolean);
	if (partes[0] === 'u') return { nome: 'legado', resto: partes.join('/') };
	if (partes[0] !== 'c' || !MODALIDADES.includes(partes[1])) return { nome: 'home' };
	const modalidade = partes[1];
	const p = partes.slice(2);
	if (p[0] === 'u' && p[1]) {
		if (p[2] === 'fim') return { nome: 'fim', modalidade, unidade: p[1] };
		if (p[2] === 't' && p[3]) return { nome: 'topico', modalidade, unidade: p[1], topico: p[3] };
		return { nome: 'topico', modalidade, unidade: p[1] };
	}
	return { nome: 'inicial', modalidade };
}

function tela(rota) { return rota.nome === 'fim' || rota.nome === 'topico' ? 'visualizador' : rota.nome; }

let rotaAnterior = null;
export function desenhar() {
	const rota = rotaAtual();
	if (rota.nome === 'legado') { location.replace(`#/c/presencial/${rota.resto}`); return; }
	if (rota.modalidade) definirModalidade(rota.modalidade);
	const mudouTela = !rotaAnterior || tela(rotaAnterior) !== tela(rota) || rotaAnterior.modalidade !== rota.modalidade;
	if (rota.nome === 'home') {
		if (mudouTela) desmontarVisualizador();
		document.title = 'Página Inicial - UniAnchieta';
		document.body.classList.remove('bv-modo-visualizador');
		render(paginaHome(), app);
		if (mudouTela) prepararHome();
	} else if (rota.nome === 'inicial') {
		if (mudouTela) desmontarVisualizador();
		document.title = `Página Inicial - ${modalidadeInfo().curso}`;
		document.body.classList.remove('bv-modo-visualizador');
		render(paginaInicial(), app);
		if (mudouTela) prepararInicial();
	} else {
		document.body.classList.add('bv-modo-visualizador');
		render(visualizador(rota), app);
		montarVisualizador(rota, mudouTela);
	}
	rotaAnterior = rota;
}

function verificarConquista() {
	if (!rotaAtual().modalidade) return;
	if (!progressoAtual().conquistaVista && cursoCompleto()) {
		atualizarProgresso({ conquistaVista: true });
		const toast = document.getElementById('bv-toast-conquista');
		if (toast) toast.open = true;
	}
}

async function iniciar() {
	if (embutido) document.documentElement.classList.add('bv-embutido');
	await carregarManifesto();
	window.addEventListener('hashchange', () => { desenhar(); window.scrollTo(0, 0); });
	aoMudarEstado(() => { desenhar(); verificarConquista(); });
	window.addEventListener('storage', (e) => {
		if (e.key === 'bv-clone-v1') recarregarDoArmazenamento();
	});
	const toast = document.createElement('d2l-alert-toast');
	toast.id = 'bv-toast-conquista';
	toast.type = 'success';
	toast.setAttribute('no-auto-close', '');
	const m = obterManifesto();
	toast.textContent = `Conquista desbloqueada: ${m.conquista?.titulo || 'Calouro(a) pronto(a)'}. ${m.conquista?.descricao || ''}`;
	document.body.appendChild(toast);
	desenhar();
	if (!semPainel) montarPainel();
	if (import.meta.hot) {
		import.meta.hot.on('bv:conteudo-mudou', async ({ arquivo }) => {
			if (/curso\.json$/.test(arquivo)) { await carregarManifesto(); desenhar(); return; }
			const quadro = document.querySelector('#bv-quadro-topico');
			if (quadro && quadro.contentWindow) quadro.contentWindow.location.reload();
		});
	}
}

iniciar();
