(() => {
 function deep(sel, root=document){ const r=root.querySelector(sel); if(r) return r; for(const e of root.querySelectorAll('*')){ if(e.shadowRoot){ const x=deep(sel,e.shadowRoot); if(x) return x; } } return null; }
 function cs(e, props){ if(!e) return null; const c=getComputedStyle(e); const b=e.getBoundingClientRect(); const o={x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height)}; props.forEach(p=>o[p]=c.getPropertyValue(p)); return o; }
 const P=['font-family','font-size','font-weight','line-height','color','background-color','padding','margin','border','border-radius','box-shadow','gap','grid-template-columns'];
 const grid=deep('.course-card-grid'); const card=deep('d2l-my-courses-enrollment-card'); const dcard=card&&card.shadowRoot.querySelector('d2l-card');
 const cont=dcard&&dcard.shadowRoot.querySelector('.d2l-card-container');
 const img=card&&card.shadowRoot.querySelector('img'); const name=card&&card.shadowRoot.querySelector('.d2l-organization-name'); const code=card&&card.shadowRoot.querySelector('.d2l-organization-code');
 const flex=card&&card.shadowRoot.querySelector('.d2l-enrollment-card-content-flex'); const cardcontent=dcard&&dcard.shadowRoot.querySelector('.d2l-card-content');
 const ver=deep('d2l-my-courses-content-v2'); const verLink=ver&&ver.shadowRoot && [...ver.shadowRoot.querySelectorAll('d2l-link, a, button')].map(x=>x.tagName+':'+x.textContent.trim().slice(0,40));
 const widgets=[...document.querySelectorAll('.d2l-widget')].map(w=>cs(w,['padding','border-radius','background-color','box-shadow']));
 const headers=[...document.querySelectorAll('.d2l-widget-header h2')].map(h=>h.textContent.trim()+'|'+getComputedStyle(h).fontSize+'|'+getComputedStyle(h).fontWeight);
 const banner=document.querySelector('.d2l-homepage img, .homepage-row img, iframe'); 
 const cols=[...document.querySelectorAll('.homepage-col-8,.homepage-col-4,[class*=homepage-col]')].map(c=>c.className+':'+JSON.stringify(cs(c,['padding'])));
 const ibItems=[...document.querySelectorAll('.d2l-navigation-ib-item')].length;
 return JSON.stringify({grid:cs(grid,P),card:cs(card,P),cont:cs(cont,P),img:cs(img,['object-fit','object-position']),imgnat:img&&[img.naturalWidth,img.naturalHeight],cardcontent:cs(cardcontent,P),flex:cs(flex,P),name:cs(name,P),code:cs(code,P),verLink,widgets,headers,cols,ibItems},null,1);
})()
