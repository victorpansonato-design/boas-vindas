import puppeteer from 'puppeteer-core';
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const nav = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new' });
for (const [modo, vp] of [['d', { width: 1340, height: 900 }], ['m', { width: 390, height: 844, isMobile: true, hasTouch: true }]]) {
  const p = await nav.newPage(); await p.setViewport({ deviceScaleFactor: 2, ...vp });
  await p.goto('http://127.0.0.1:5180/conteudo/u1-bem-vindo/03-modalidade-presencial.html', { waitUntil: 'networkidle0' });
  const el = await p.$('.bv-cena'); await el.scrollIntoView();
  await p.click('[data-cena-alvo="noite"]'); await espera(1600);
  await el.screenshot({ path: `capturas/topicos/i-lua-${modo}.png` });
  await p.close();
}
await nav.close();
