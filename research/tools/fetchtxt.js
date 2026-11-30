(async () => { const r = await fetch(window.__URL,{credentials:'include'}); return await r.text(); })()
