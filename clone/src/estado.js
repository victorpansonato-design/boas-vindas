// Estado do clone: manifesto do curso + progresso do aluno (localStorage), como o AVA guarda a conclusão por tópico.
const CHAVE = 'bv-clone-v1';

export const MODALIDADES = ['presencial', 'hibrido', 'ead'];

const padrao = () => ({
	progresso: {},          // { presencial: { concluidos: {}, conquistaVista: false }, ... } — um curso por modalidade, como no AVA
	modalidade: 'presencial', // definida pela rota (#/c/<modalidade>)
	liberarTudo: false,
	pendencias: true,
	moldura: false,
	barraLateralAberta: null
});

// Migra o formato antigo (progresso único) para o progresso por modalidade.
function migrar(salvo) {
	const e = { ...padrao(), ...salvo };
	if (e.modalidade === 'semipresencial') e.modalidade = 'hibrido';
	if (salvo && salvo.concluidos && !salvo.progresso) {
		e.progresso = { [e.modalidade]: { concluidos: salvo.concluidos, conquistaVista: !!salvo.conquistaVista } };
	}
	delete e.concluidos; delete e.conquistaVista;
	return e;
}

let estado = padrao();
try {
	const salvo = JSON.parse(localStorage.getItem(CHAVE) || 'null');
	if (salvo) estado = migrar(salvo);
} catch (e) { /* localStorage indisponível */ }

const ouvintes = new Set();

export function obterEstado() { return estado; }

export function atualizarEstado(parcial) {
	estado = { ...estado, ...parcial };
	try { localStorage.setItem(CHAVE, JSON.stringify(estado)); } catch (e) { /* ignora */ }
	ouvintes.forEach((fn) => fn(estado));
}

// Progresso do curso da modalidade atual.
export function progressoAtual() {
	return estado.progresso[estado.modalidade] || { concluidos: {}, conquistaVista: false };
}
export function concluidos() { return progressoAtual().concluidos || {}; }
export function atualizarProgresso(parcial) {
	atualizarEstado({ progresso: { ...estado.progresso, [estado.modalidade]: { ...progressoAtual(), ...parcial } } });
}

export function definirModalidade(m) {
	if (!MODALIDADES.includes(m) || estado.modalidade === m) return;
	estado = { ...estado, modalidade: m };
	try { localStorage.setItem(CHAVE, JSON.stringify(estado)); } catch (e) { /* ignora */ }
}

export function zerarProgresso() {
	atualizarProgresso({ concluidos: {}, conquistaVista: false });
}

export function recarregarDoArmazenamento() {
	try {
		const salvo = JSON.parse(localStorage.getItem(CHAVE) || 'null');
		if (salvo) { estado = migrar(salvo); ouvintes.forEach((fn) => fn(estado)); }
	} catch (e) { /* ignora */ }
}

export function aoMudarEstado(fn) { ouvintes.add(fn); return () => ouvintes.delete(fn); }

let manifesto = null;
export async function carregarManifesto() {
	const resposta = await fetch(`./conteudo/curso.json?t=${Date.now()}`);
	manifesto = await resposta.json();
	return manifesto;
}
export function obterManifesto() { return manifesto; }

// Tópicos visíveis para a modalidade escolhida (vários arquivos podem compartilhar o mesmo id).
export function topicosDaUnidade(unidade) {
	const { modalidade } = estado;
	return unidade.topicos.filter((t) => !t.modalidade || t.modalidade === modalidade);
}

export function progressoDaUnidade(unidade) {
	const topicos = topicosDaUnidade(unidade);
	const feitos = topicos.filter((t) => concluidos()[t.id]).length;
	return { feitos, total: topicos.length, completa: topicos.length > 0 && feitos === topicos.length };
}

export function unidadePorId(id) { return manifesto.unidades.find((u) => u.id === id); }

// Liberação: imediata | conclusao (de outra unidade) | data (AAAA-MM-DD)
export function situacaoLiberacao(unidade) {
	const lib = unidade.liberacao || { tipo: 'imediata' };
	if (estado.liberarTudo || lib.tipo === 'imediata') return { liberada: true, rotulo: lib.rotulo || '' };
	if (lib.tipo === 'conclusao') {
		const req = unidadePorId(lib.unidade);
		const ok = req ? progressoDaUnidade(req).completa : true;
		return { liberada: ok, rotulo: lib.rotulo || `Liberada ao concluir a ${req ? `Unidade ${req.numero}` : 'unidade anterior'}` };
	}
	if (lib.tipo === 'data') {
		const ok = new Date() >= new Date(`${lib.data}T00:00:00-03:00`);
		const [a, m, d] = (lib.data || '').split('-');
		return { liberada: ok, rotulo: lib.rotulo || `Disponível em ${d}/${m}/${a}` };
	}
	return { liberada: true, rotulo: '' };
}

export function marcarConcluido(idTopico) {
	if (concluidos()[idTopico]) return;
	atualizarProgresso({ concluidos: { ...concluidos(), [idTopico]: true } });
}

export function cursoCompleto() {
	return manifesto.unidades.every((u) => progressoDaUnidade(u).completa);
}

export function urlConteudo(caminho) { return `./conteudo/${caminho}`; }

export function modalidadeInfo(id = estado.modalidade) {
	const lista = (manifesto && manifesto.modalidades) || [];
	return lista.find((m) => m.id === id) || { id, nome: id, curso: `Boas-vindas · ${id}`, codigo: '' };
}

// Prefixo de rota do curso da modalidade atual.
export function base(m = estado.modalidade) { return `#/c/${m}`; }
