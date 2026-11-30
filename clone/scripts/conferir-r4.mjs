// Rodada 4: linhas do tempo, tópicos só de vídeo e animação das expansões.
import puppeteer from 'puppeteer-core';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const saida = path.join(raiz, 'capturas', 'r4');
fs.mkdirSync(saida, { recursive: true });
const base = 'http://127.0.0.1:5180/';
const exe = ['C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'].find((p) => fs.existsSync(p));
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const estado = { progresso: { presencial: { concluidos: {}, conquistaVista: true } }, modalidade: 'presencial', liberarTudo: true, pendencias: false, moldura: false, barraLateralAberta: false };
const nav = await puppeteer.launch({ executablePath: exe, headless: 'new', args: ['--hide-scrollbars'] });
async function abrir(pg, rota) {
	await pg.goto('about:blank');
	await pg.goto(`${base}?apresentacao=0${rota}`, { waitUntil: 'networkidle0' });
	await pg.evaluate((e) => localStorage.setItem('bv-clone-v1', JSON.stringify(e)), estado);
	await pg.reload({ waitUntil: 'networkidle0' });
	await espera(2600);
}
async function quadro(pg) { const h = await pg.$('iframe'); return h.contentFrame(); }
const d = await nav.newPage();
await d.setViewport({ width: 1300, height: 931 });
for (const [n, r] of [['u1t1-video', '#/c/presencial/u/u1/t/u1t1'], ['u1t2-caminho', '#/c/presencial/u/u1/t/u1t2'], ['u2t2-meet', '#/c/presencial/u/u2/t/u2t2'], ['u3t5-veteranos', '#/c/presencial/u/u3/t/u3t5'], ['u6t4-extensao', '#/c/presencial/u/u6/t/u6t4']]) {
	await abrir(d, r);
	await d.screenshot({ path: path.join(saida, `desktop-${n}.png`) });
	const f = await quadro(d);
	const alt = await f.evaluate(() => document.querySelector('.bv-topico').getBoundingClientRect().height);
	await d.evaluate((y) => { const v = document.getElementById('viewframe'); if (v) v.scrollTop = y; }, 380);
	await espera(500);
	await d.screenshot({ path: path.join(saida, `desktop-${n}-b.png`) });
	console.log(n, 'altura do conteúdo', Math.round(alt));
}
// Teste da animação: abre a sanfona e mede a altura ao longo do tempo
await abrir(d, '#/c/presencial/u/u2/t/u2t2');
let f = await quadro(d);
const amostras = await f.evaluate(async () => {
	const det = document.querySelector('details.bv-sanfona');
	const out = [];
	det.querySelector('summary').click();
	const t0 = performance.now();
	await new Promise((ok) => { (function med() { out.push(Math.round(det.getBoundingClientRect().height)); if (performance.now() - t0 < 600) requestAnimationFrame(med); else ok(); })(); });
	return out;
});
console.log('sanfona (altura por quadro):', amostras.filter((v, i, a) => i === 0 || v !== a[i - 1]).join(' → '));
// Abas: troca e mede o grupo
const abas = await f.evaluate(async () => {
	const g = document.querySelector('[data-bv-abas]'); const out = [];
	g.querySelectorAll('[role=tab]')[1].click();
	const t0 = performance.now();
	await new Promise((ok) => { (function med() { out.push(Math.round(g.getBoundingClientRect().height)); if (performance.now() - t0 < 600) requestAnimationFrame(med); else ok(); })(); });
	return out;
});
console.log('abas (altura por quadro):', abas.filter((v, i, a) => i === 0 || v !== a[i - 1]).join(' → '));
const c = await nav.newPage();
await c.emulate({ viewport: { width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true }, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' });
for (const [n, r] of [['u1t2-caminho', '#/c/presencial/u/u1/t/u1t2'], ['u3t1-video', '#/c/presencial/u/u3/t/u3t1']]) {
	await abrir(c, r);
	await c.screenshot({ path: path.join(saida, `celular-${n}.png`) });
}
await nav.close();
