import puppeteer from 'puppeteer-core';
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const saida = path.join(raiz, 'capturas', 'home'); fs.mkdirSync(saida, { recursive: true });
const exe = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const nav = await puppeteer.launch({ executablePath: exe, headless: 'new', args: ['--hide-scrollbars'] });
const d = await nav.newPage(); await d.setViewport({ width: 1309, height: 700, deviceScaleFactor: 0.8 });
for (const m of ['presencial', 'hibrido', 'ead']) {
	const estado = { progresso: { [m]: { concluidos: {}, conquistaVista: true } }, modalidade: m, liberarTudo: true, pendencias: false, moldura: false, barraLateralAberta: false };
	await d.goto('about:blank'); await d.goto(`http://127.0.0.1:5180/?apresentacao=0#/c/${m}`, { waitUntil: 'networkidle0' });
	await d.evaluate((e) => localStorage.setItem('bv-clone-v1', JSON.stringify(e)), estado);
	await d.reload({ waitUntil: 'networkidle0' }); await espera(2500);
	await d.screenshot({ path: path.join(saida, `banner-${m}.png`), clip: { x: 0, y: 180, width: 1309, height: 320 } });
}
const c = await nav.newPage();
await c.emulate({ viewport: { width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true }, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' });
for (const m of ['presencial', 'hibrido', 'ead']) {
	const estado = { progresso: { [m]: { concluidos: {}, conquistaVista: true } }, modalidade: m, liberarTudo: true, pendencias: false, moldura: false, barraLateralAberta: false };
	await c.goto('about:blank'); await c.goto(`http://127.0.0.1:5180/?apresentacao=0#/c/${m}`, { waitUntil: 'networkidle0' });
	await c.evaluate((e) => localStorage.setItem('bv-clone-v1', JSON.stringify(e)), estado);
	await c.reload({ waitUntil: 'networkidle0' }); await espera(2500);
	await c.screenshot({ path: path.join(saida, `banner-m-${m}.png`), clip: { x: 0, y: 60, width: 390, height: 280 } });
}
await nav.close(); console.log('ok');
