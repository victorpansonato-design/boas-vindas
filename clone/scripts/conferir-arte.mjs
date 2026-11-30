// Confere as artes instaladas no clone. Uso: node scripts/conferir-arte.mjs (servidor rodando).
import puppeteer from 'puppeteer-core';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const saida = path.join(raiz, 'capturas', 'arte');
const base = process.env.BV_URL || 'http://127.0.0.1:5180/';
const exe = ['C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'].find((p) => fs.existsSync(p));
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const estado = { progresso: { presencial: { concluidos: { u1t1: true }, conquistaVista: true } }, modalidade: 'presencial', liberarTudo: true, pendencias: false, moldura: false, barraLateralAberta: false };
fs.mkdirSync(saida, { recursive: true });
const nav = await puppeteer.launch({ executablePath: exe, headless: 'new', args: ['--hide-scrollbars'] });
const relatorio = [];
async function cap(pg, nome, rota, { inteira = false, rolar = 0 } = {}) {
	await pg.goto('about:blank');
	await pg.goto(`${base}?apresentacao=0${rota}`, { waitUntil: 'networkidle0' });
	await pg.evaluate((e) => localStorage.setItem('bv-clone-v1', JSON.stringify(e)), estado);
	await pg.reload({ waitUntil: 'networkidle0' });
	await espera(2200);
	if (rolar) { await pg.evaluate((y) => { const v = document.getElementById('viewframe'); if (v) v.scrollTop = y; else window.scrollTo(0, y); }, rolar); await espera(800); }
	// imagens quebradas na página e nos iframes de mesmo domínio
	const quebradas = await pg.evaluate(() => {
		const out = [];
		const ver = (doc) => doc.querySelectorAll('img').forEach((i) => { if (i.complete && i.naturalWidth === 0 && i.src) out.push(i.src.split('/').pop()); });
		const andar = (raizNo) => { ver(raizNo); raizNo.querySelectorAll('*').forEach((e) => { if (e.shadowRoot) andar(e.shadowRoot); if (e.tagName === 'IFRAME') { try { ver(e.contentDocument); } catch (x) {} } }); };
		andar(document);
		return out;
	});
	relatorio.push(`${nome}: ${quebradas.length ? 'QUEBRADAS ' + quebradas.join(', ') : 'ok'}`);
	await pg.screenshot({ path: path.join(saida, `${nome}.png`), fullPage: inteira });
}
const d = await nav.newPage();
await d.setViewport({ width: 1300, height: 931, deviceScaleFactor: 1 });
await cap(d, '01-home', '#/', { inteira: true });
await cap(d, '02-curso-presencial', '#/c/presencial', { inteira: true });
await cap(d, '03-heroi-u2', '#/c/presencial/u/u2/t/u2t1');
await cap(d, '04-poster-u3', '#/c/presencial/u/u3/t/u3t1', { rolar: 200 });
await cap(d, '05-heroi-u4', '#/c/presencial/u/u4/t/u4t1');
await cap(d, '06-heroi-u5', '#/c/presencial/u/u5/t/u5t1');
await cap(d, '07-heroi-u6', '#/c/presencial/u/u6/t/u6t1');
await cap(d, '08-cursos-ia', '#/c/presencial/u/u6/t/u6t3', { rolar: 260 });
await cap(d, '09-cursos-ia-2', '#/c/presencial/u/u6/t/u6t3', { rolar: 900 });
for (const n of [2, 3, 4]) await cap(d, `10-poster-corte${n}`, `#/c/presencial/u/u3/t/u3t${n}`, { rolar: 150 });
const c = await nav.newPage();
await c.emulate({ viewport: { width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true }, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' });
await cap(c, '11-celular-curso', '#/c/presencial', { inteira: true });
await cap(c, '12-celular-heroi-u2', '#/c/presencial/u/u2/t/u2t1');
await nav.close();
console.log(relatorio.join('\n'));
