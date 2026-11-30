import { html, render } from 'lit';
import { obterEstado, atualizarEstado, zerarProgresso, aoMudarEstado } from './estado.js';
import { reenviarConfig } from './visualizador.js';

// Painel de apresentação: não faz parte do AVA. Serve para demonstrar o card à diretoria e às equipes.
let aberto = false;

function moldura(ativa) {
	const existente = document.getElementById('bv-moldura');
	document.documentElement.classList.toggle('bv-com-moldura', ativa);
	if (!ativa) { if (existente) existente.remove(); return; }
	if (existente) return;
	const caixa = document.createElement('div');
	caixa.id = 'bv-moldura';
	const url = new URL(location.href);
	url.searchParams.set('embed', '1');
	caixa.innerHTML = `<div class="bv-celular"><div class="bv-celular-entalhe"></div><div class="bv-celular-tela"><div class="bv-celular-status"><span>9:41</span><i>5G ▮▮▮</i></div><iframe title="Visualização no celular" src="${url.toString()}"></iframe></div></div>`;
	document.body.appendChild(caixa);
	window.addEventListener('hashchange', () => {
		const f = caixa.querySelector('iframe');
		if (f && f.contentWindow && f.contentWindow.location.hash !== location.hash) f.contentWindow.location.hash = location.hash;
	});
}

function desenharPainel() {
	const e = obterEstado();
	const raiz = document.getElementById('painel-raiz');
	render(html`
	<div class="bv-painel ${aberto ? 'aberto' : ''}" role="region" aria-label="Painel de apresentação">
		<button class="bv-painel-pilula" type="button" aria-expanded="${aberto}" @click="${() => { aberto = !aberto; desenharPainel(); }}">
			<span class="bv-painel-ponto"></span>${aberto ? 'Fechar' : 'Apresentação'}
		</button>
		${aberto ? html`
		<div class="bv-painel-corpo">
			<p class="bv-painel-aviso">Controles do protótipo. Não fazem parte do AVA.</p>
			<p class="bv-painel-aviso">A modalidade vem do card escolhido na página inicial do AVA.</p>
			<label class="bv-chave"><input type="checkbox" .checked="${e.liberarTudo}" @change="${(ev) => atualizarEstado({ liberarTudo: ev.target.checked })}"> Liberar todas as unidades</label>
			<label class="bv-chave"><input type="checkbox" .checked="${e.pendencias}" @change="${(ev) => { atualizarEstado({ pendencias: ev.target.checked }); reenviarConfig(); }}"> Destacar pendências</label>
			<label class="bv-chave"><input type="checkbox" .checked="${e.moldura}" @change="${(ev) => { atualizarEstado({ moldura: ev.target.checked }); moldura(ev.target.checked); }}"> Moldura de celular (390×844)</label>
			<button class="bv-painel-botao" type="button" @click="${() => { zerarProgresso(); }}">Zerar progresso</button>
		</div>` : ''}
	</div>`, raiz);
}

export function montarPainel() {
	desenharPainel();
	aoMudarEstado(desenharPainel);
	if (obterEstado().moldura) moldura(true);
}
