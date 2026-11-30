(async () => { const urls={
 'org-atividade-complementar':'/d2l/lp/navbars/6606/customlinks/icon/link/5080/249456',
 'org-bagagem':'/d2l/lp/navbars/systemlinkicons/viewicon?iconFileId=55514&componentKey=D2L.LE.Discovery.Integrations.NavbarLinks.DiscoveryNavbarLink',
 'org-calendario':'/d2l/lp/navbars/6673/customlinks/icon/link/5050/55485',
 'org-duvidas-ava':'/d2l/lp/navbars/systemlinkicons/viewicon?iconFileId=78594&componentKey=D2L.LE.Faq.NavBarLinks.Faq',
 'org-normas':'/d2l/lp/navbars/systemlinkicons/viewicon?iconFileId=617780&componentKey=D2L.LE.Links.NavBarLinks.Links',
 'org-biblioteca':'/d2l/lp/navbars/6606/customlinks/icon/link/5058/129617',
 'org-ouvidoria':'/d2l/lp/navbars/6673/customlinks/icon/link/5109/528659',
 'org-pratica':'/d2l/lp/navbars/6606/customlinks/icon/link/5077/249455',
 'org-secretaria':'/d2l/lp/navbars/6673/customlinks/icon/link/5115/561828',
 'banner-home':'/d2l/api/lp/1.9/courses/6673/image?height=300&width=1200&versionNumber=ebe45760-4d41-4b44-af15-6c9c5d4482bf'}; const out={}; for(const [k,u] of Object.entries(urls)){ const r=await fetch(u,{credentials:'include'}); const b=await r.blob(); const buf=new Uint8Array(await b.arrayBuffer()); let s=''; for(let i=0;i<buf.length;i+=8192) s+=String.fromCharCode.apply(null, buf.subarray(i,i+8192)); out[k]={type:b.type,data:btoa(s)}; } return JSON.stringify(out); })()
