import puppeteer from 'puppeteer-core';
import path from 'node:path'; import { fileURLToPath } from 'node:url';
const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const saida = path.join(raiz, 'capturas', 'topicos');
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const nav = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new' });
const cel = { viewport: { width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true }, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' };
const base = 'http://127.0.0.1:5180/conteudo/';
async function abrir(p, arq) { await p.goto(base + arq + '?modalidade=presencial', { waitUntil: 'networkidle0' }); await espera(500); }
async function foto(p, sel, nome) { const el = await p.$(sel); await el.scrollIntoView(); await espera(900); await el.screenshot({ path: path.join(saida, 'i-' + nome + '.png') }); }
async function arrastar(p, sel, dx) { const el = await p.$(sel); const b = await el.boundingBox(); const x = b.x + b.width / 2, y = b.y + b.height / 2; await p.touchscreen.touchStart(x, y); for (let k = 1; k <= 8; k++) { await p.touchscreen.touchMove(x + dx * k / 8, y + 2); await espera(16); } await p.touchscreen.touchEnd(); }
const p = await nav.newPage(); await p.emulate(cel);
// app: tocar no ponto 2
await abrir(p, 'u2-ajuda-e-financeiro/02-app-grupo-anchieta.html');
await (await p.$$('.bv-ponto-app'))[1].tap(); await foto(p, '.bv-app__celular', 'app-ponto2');
// baralho: arrastar
await abrir(p, 'u4-quem-ja-passou/05-o-que-os-veteranos-ensinam.html');
await arrastar(p, '.bv-baralho__pilha', -180); await espera(600); await foto(p, '.bv-baralho', 'baralho-arrastado');
console.log('conta', await p.$eval('[data-conta]', (e) => e.textContent));
// quiz: responder 2
await abrir(p, 'u5-beneficios/02-cursos-e-horas.html');
await (await p.$$('[data-voto="mito"]'))[0].tap(); await espera(300); await foto(p, '.bv-quiz', 'quiz-1');
console.log('placar', await p.$eval('[data-acertos]', (e) => e.textContent));
// stories: deslizar
await abrir(p, 'u2-ajuda-e-financeiro/03-financeiro-em-1-minuto.html');
await arrastar(p, '.bv-stories__tela', -160); await espera(500);
console.log('story', await p.$eval('.bv-story:not([hidden]) small', (e) => e.textContent));
// cena: deslizar
await abrir(p, 'u1-bem-vindo/03-modalidade-presencial.html');
await arrastar(p, '.bv-cena', -160); await espera(900); await foto(p, '.bv-cena', 'cena-noite');
// prática: horas no computador
const d = await nav.newPage(); await d.setViewport({ width: 1340, height: 900 });
await abrir(d, 'u5-beneficios/04-pratica-extensionista.html');
for (const v of ['40', '60', '80', '40']) { await d.click(`[data-mais="${v}"]`); await espera(150); }
await espera(600); await foto(d, '.bv-horas', 'horas-torre');
await nav.close(); console.log('ok');
