import puppeteer from 'puppeteer-core';
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const saida = path.join(raiz, 'capturas', 'topicos'); fs.mkdirSync(saida, { recursive: true });
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const nav = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--hide-scrollbars'] });
const arquivos = process.argv.slice(2);
const modos = (process.env.MODOS || 'd,m').split(',');
for (const modo of modos) {
	const p = await nav.newPage();
	if (modo === 'd') await p.setViewport({ width: 1340, height: 900 });
	else await p.emulate({ viewport: { width: 390, height: 844, deviceScaleFactor: 1, isMobile: true, hasTouch: true }, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' });
	for (const a of arquivos) {
		const [arq, mod] = a.split('@');
		await p.goto(`http://127.0.0.1:5180/conteudo/${arq}?modalidade=${mod || 'presencial'}`, { waitUntil: 'networkidle0' });
		await p.evaluate(async () => { const h = document.documentElement.scrollHeight; for (let y = 0; y < h; y += 300) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 60)); } await new Promise((r) => setTimeout(r, 700)); window.scrollTo(0, 0); });
		await espera(Number(process.env.ESPERA || 2600));
		const nome = modo + '-' + arq.replace(/\//g, '_').replace('.html', '') + (mod ? '-' + mod : '');
		await p.screenshot({ path: path.join(saida, nome + '.png'), fullPage: true });
	}
	await p.close();
}
await nav.close(); console.log('ok');
