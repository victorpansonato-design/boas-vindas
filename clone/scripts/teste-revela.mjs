import puppeteer from 'puppeteer-core';
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const nav = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new' });
const c = await nav.newPage();
await c.emulate({ viewport: { width: 400, height: 860, deviceScaleFactor: 1, isMobile: true, hasTouch: true }, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 Safari/604.1' });
const estado = { progresso: { presencial: { concluidos: {}, conquistaVista: true } }, modalidade: 'presencial', liberarTudo: true, pendencias: false, moldura: false };
await c.goto('http://127.0.0.1:5180/?apresentacao=0#/', { waitUntil: 'networkidle0' });
await c.evaluate((e) => localStorage.setItem('bv-clone-v1', JSON.stringify(e)), estado);
await c.goto('http://127.0.0.1:5180/?apresentacao=0#/c/presencial/u/u5/t/u5t2', { waitUntil: 'networkidle0' }); await c.reload({ waitUntil: 'networkidle0' }); await espera(2500);
// fecha a gaveta do celular se estiver aberta
await c.evaluate(() => { const b = [...document.querySelectorAll('button, d2l-button-icon')].find((x) => /fechar|close/i.test(x.getAttribute('aria-label') || x.getAttribute('text') || '')); if (b) b.click(); }); await espera(800);
console.log(c.frames().map((x) => x.url())); const f = c.frames().find((x) => x.url().includes('conteudo')) || c.frames()[1];
const ler = () => f.evaluate(() => [...document.querySelectorAll('.bv-topico > *')].map((e) => (e.className.split(' ')[0] || e.tagName) + ':' + (e.classList.contains('bv-cel-revela') ? (e.classList.contains('bv-visto') ? 'V' : 'H') : '-')).join(' '));
console.log('inicio', await ler());
// rola a página de fora até o fim
await c.evaluate(async () => { const alvos = [document.scrollingElement, ...document.querySelectorAll('*')].filter((e) => e.scrollHeight > e.clientHeight + 50 && getComputedStyle(e).overflowY !== 'visible'); for (const a of alvos) for (let y = 0; y < a.scrollHeight; y += 250) { a.scrollTop = y; await new Promise((r) => setTimeout(r, 80)); } });
await espera(800);
console.log('depois', await ler());
await nav.close();
