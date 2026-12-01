import puppeteer from 'puppeteer-core';
const nav = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new' });
const p = await nav.newPage();
await p.emulate({ viewport: { width: 390, height: 844, deviceScaleFactor: 1, isMobile: true, hasTouch: true }, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' });
for (const a of process.argv.slice(2)) {
  const [arq, mod] = a.split('@');
  await p.goto(`http://127.0.0.1:5180/conteudo/${arq}?modalidade=${mod || 'presencial'}`, { waitUntil: 'networkidle0' });
  const r = await p.evaluate(() => {
    const W = document.documentElement.clientWidth; const out = [];
    document.querySelectorAll('body *').forEach((el) => { const b = el.getBoundingClientRect(); if (b.right > W + 1 && b.width > 0) { let anc = el.parentElement, clip = false; while (anc) { const s = getComputedStyle(anc); if (s.overflowX !== 'visible') { clip = true; break; } anc = anc.parentElement; } out.push((clip?'C ':'')+el.tagName + '.' + el.className + ' ' + Math.round(b.right)); } });
    return { sw: document.documentElement.scrollWidth, out: out.sort((a,b)=>parseInt(b.split(' ').pop())-parseInt(a.split(' ').pop())).slice(0, 6) };
  });
  console.log(arq, JSON.stringify(r));
}
await nav.close();
