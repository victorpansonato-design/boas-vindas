(() => { const out={}; let e=document.elementFromPoint(600,350); const chain=[]; while(e && chain.length<12){ chain.push(e.tagName+'.'+(e.className&&e.className.baseVal===undefined?e.className:'')+'#'+e.id); e=e.parentElement; } out.chain=chain;
 const im=[...document.querySelectorAll('img')].filter(i=>i.getBoundingClientRect().width>800).map(i=>({src:i.src,w:i.getBoundingClientRect().width,h:i.getBoundingClientRect().height,nat:[i.naturalWidth,i.naturalHeight],y:i.getBoundingClientRect().y}));
 out.imgs=im; const ifr=[...document.querySelectorAll('iframe')].map(f=>({src:f.src,h:f.getBoundingClientRect().height,y:f.getBoundingClientRect().y})); out.ifr=ifr;
 const more=[...document.querySelectorAll('*')].filter(x=>/Exibir mais links/i.test(x.getAttribute&&(x.getAttribute('text')||x.getAttribute('aria-label')||''))).map(x=>x.tagName+' '+JSON.stringify(x.getBoundingClientRect())); out.more=more;
 const verif=document.querySelector('.d2l-widget'); out.firstWidget=verif && verif.outerHTML.slice(0,800);
 return JSON.stringify(out,null,1); })()
