JSON.stringify([...new Set([...document.querySelectorAll('svg[class]')].map(s=>s.getAttribute('class')))].slice(0,15))
