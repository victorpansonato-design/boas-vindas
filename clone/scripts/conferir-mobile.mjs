import puppeteer from 'puppeteer-core';
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const saida = path.join(raiz, 'capturas', 'mobile'); fs.mkdirSync(saida, { recursive: true });
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const nav = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--hide-scrollbars'] });
const c = await nav.newPage();
await c.emulate({ viewport: { width: 440, height: 956, deviceScaleFactor: 2, isMobile: true, hasTouch: true }, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' });
const estado = { progresso: { presencial: { concluidos: {}, conquistaVista: true } }, modalidade: 'presencial', liberarTudo: true, pendencias: false, moldura: false };
const rotas = (process.argv[2] || 'home=#/,curso=#/c/presencial,unidade=#/c/presencial/u/u1/t/u1t1').split(',');
for (const r of rotas) {
	const [nome, rota] = r.split('=');
	await c.goto('about:blank'); await c.goto(`http://127.0.0.1:5180/?apresentacao=0${rota}`, { waitUntil: 'networkidle0' });
	await c.evaluate((e) => localStorage.setItem('bv-clone-v1', JSON.stringify(e)), estado);
	await c.reload({ waitUntil: 'networkidle0' }); await espera(2500);
	await c.screenshot({ path: path.join(saida, nome + '.png') });
}
await nav.close(); console.log('ok');
