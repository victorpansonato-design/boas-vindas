import puppeteer from 'puppeteer-core';
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const saida = path.join(raiz, 'capturas', 'r5'); fs.mkdirSync(saida, { recursive: true });
const exe = ['C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'].find((p) => fs.existsSync(p));
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const estado = { progresso: { presencial: { concluidos: {}, conquistaVista: true } }, modalidade: 'presencial', liberarTudo: true, pendencias: false, moldura: false, barraLateralAberta: false };
const nav = await puppeteer.launch({ executablePath: exe, headless: 'new', args: ['--hide-scrollbars'] });
async function cap(pg, nome, rota, rolar = 0) {
	await pg.goto('about:blank'); await pg.goto(`http://127.0.0.1:5180/?apresentacao=0${rota}`, { waitUntil: 'networkidle0' });
	await pg.evaluate((e) => localStorage.setItem('bv-clone-v1', JSON.stringify(e)), estado);
	await pg.reload({ waitUntil: 'networkidle0' }); await espera(2600);
	if (rolar) { await pg.evaluate((y) => { const v = document.getElementById('viewframe'); if (v) v.scrollTop = y; }, rolar); await espera(600); }
	await pg.screenshot({ path: path.join(saida, nome + '.png') });
}
const d = await nav.newPage(); await d.setViewport({ width: 1300, height: 931 });
await cap(d, 'd-modalidade', '#/c/presencial/u/u1/t/u1t4', 330);
await cap(d, 'd-modalidade-aval', '#/c/presencial/u/u1/t/u1t4', 820);
await cap(d, 'd-pe-video', '#/c/presencial/u/u6/t/u6t4');
await cap(d, 'd-pe', '#/c/presencial/u/u6/t/u6t5');
await cap(d, 'd-pe-2', '#/c/presencial/u/u6/t/u6t5', 1150);
const c = await nav.newPage();
await c.emulate({ viewport: { width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true }, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' });
await cap(c, 'm-modalidade', '#/c/presencial/u/u1/t/u1t4', 420);
await cap(c, 'm-pe', '#/c/presencial/u/u6/t/u6t5');
await nav.close(); console.log('ok');
