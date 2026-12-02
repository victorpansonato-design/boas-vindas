import puppeteer from 'puppeteer-core';
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const nav = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new' });
for (const [modo, vp] of [['m', { width: 390, height: 844, isMobile: true, hasTouch: true }], ['d', { width: 1340, height: 900 }]]) {
  const p = await nav.newPage(); await p.setViewport({ deviceScaleFactor: 1, ...vp });
  await p.goto('http://127.0.0.1:5180/conteudo/u2-ajuda-e-financeiro/03-financeiro-em-1-minuto.html', { waitUntil: 'networkidle0' });
  const tela = await p.$('.bv-stories__tela'); await tela.scrollIntoView(); await espera(400);
  const bolhas = await p.$$('.bv-stories__bolhas button');
  for (let k = 0; k < 4; k++) { await bolhas[k].click(); await espera(1500); await tela.screenshot({ path: `capturas/topicos/i-story-${modo}-${k}.png` }); }
  await p.close();
}
await nav.close();
