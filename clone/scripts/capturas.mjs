// Gera as capturas de validação do clone (desktop 1300 px e celular 390 px) em clone/capturas/.
// Uso: com o servidor rodando (npm run dev), execute: npm run capturas
import puppeteer from 'puppeteer-core';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const saida = path.join(raiz, 'capturas');
const base = process.env.BV_URL || 'http://127.0.0.1:5180/';
const navegadores = [
	'C:/Program Files/Google/Chrome/Application/chrome.exe',
	'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
	'/usr/bin/google-chrome', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
];
const executavel = process.env.CHROME_PATH || navegadores.find((p) => fs.existsSync(p));
const espera = (ms) => new Promise((r) => setTimeout(r, ms));

const estadoDemo = ({ concluidos = { u1t1: true }, ...extra } = {}) => ({
	progresso: {
		presencial: { concluidos, conquistaVista: true },
		hibrido: { concluidos, conquistaVista: true },
		ead: { concluidos, conquistaVista: true }
	},
	modalidade: 'presencial', liberarTudo: false, pendencias: true, moldura: false, barraLateralAberta: null, ...extra
});

async function capturar(pagina, nome, rota, { estado, inteira = false, antes } = {}) {
	await pagina.goto('about:blank');
	await pagina.goto(`${base}?apresentacao=0${rota}`, { waitUntil: 'networkidle0' });
	await pagina.evaluate((e) => localStorage.setItem('bv-clone-v1', JSON.stringify(e)), estado || estadoDemo());
	await pagina.reload({ waitUntil: 'networkidle0' });
	await espera(1800);
	if (antes) { await antes(pagina); await espera(900); }
	await pagina.screenshot({ path: path.join(saida, `${nome}.png`), fullPage: inteira });
	console.log('ok', nome);
}

const navegador = await puppeteer.launch({ executablePath: executavel, headless: 'new', args: ['--hide-scrollbars'] });
fs.mkdirSync(saida, { recursive: true });

const desktop = await navegador.newPage();
await desktop.setViewport({ width: 1300, height: 931, deviceScaleFactor: 1 });
await capturar(desktop, 'desktop-0-home-ava', '#/', { inteira: true });
await capturar(desktop, 'desktop-1-inicial-presencial', '#/c/presencial', { inteira: true });
await capturar(desktop, 'desktop-1b-inicial-hibrido', '#/c/hibrido');
await capturar(desktop, 'desktop-1c-inicial-ead', '#/c/ead');
await capturar(desktop, 'desktop-2-visualizador', '#/c/presencial/u/u1/t/u1t1');
await capturar(desktop, 'desktop-2b-modalidade-hibrido', '#/c/hibrido/u/u1/t/u1t2');
await capturar(desktop, 'desktop-3-visualizador-html', '#/c/presencial/u/u2/t/u2t1');
await capturar(desktop, 'desktop-4-barra-fechada', '#/c/presencial/u/u2/t/u2t2', { estado: estadoDemo({ barraLateralAberta: false }) });
await capturar(desktop, 'desktop-4b-fim-do-conteudo', '#/c/presencial/u/u2/t/u2t2', { antes: async (p) => p.evaluate(() => { const v = document.getElementById('viewframe'); v.scrollTop = v.scrollHeight; }) });
await capturar(desktop, 'desktop-5-fim-da-unidade', '#/c/presencial/u/u1/fim', { estado: estadoDemo({ concluidos: { u1t1: true, u1t2: true } }) });

const celular = await navegador.newPage();
await celular.emulate({
	viewport: { width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
	userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
});
await capturar(celular, 'celular-0-home-ava', '#/', { inteira: true });
await capturar(celular, 'celular-1-inicial', '#/c/ead', { inteira: true });
await capturar(celular, 'celular-2-visualizador', '#/c/ead/u/u2/t/u2t1');
await capturar(celular, 'celular-2b-fim-do-conteudo', '#/c/ead/u/u2/t/u2t2', { antes: async (p) => p.evaluate(() => { const v = document.getElementById('viewframe'); v.scrollTop = v.scrollHeight; }) });
await capturar(celular, 'celular-3-barra-lateral', '#/c/ead/u/u2/t/u2t1', {
	antes: async (p) => p.evaluate(() => document.querySelector('.flyout-icon').shadowRoot.querySelector('button').click())
});
await capturar(celular, 'celular-4-fim-da-unidade', '#/c/ead/u/u1/fim', { estado: estadoDemo({ concluidos: { u1t1: true, u1t2: true } }) });

await navegador.close();
