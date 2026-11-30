import { defineConfig } from 'vite';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const raiz = path.dirname(fileURLToPath(import.meta.url));
const pastaConteudo = path.resolve(raiz, '../conteudo');

const tipos = {
	'.html': 'text/html; charset=utf-8',
	'.css': 'text/css; charset=utf-8',
	'.js': 'text/javascript; charset=utf-8',
	'.json': 'application/json; charset=utf-8',
	'.svg': 'image/svg+xml',
	'.png': 'image/png',
	'.jpg': 'image/jpeg',
	'.jpeg': 'image/jpeg',
	'.webp': 'image/webp',
	'.avif': 'image/avif',
	'.gif': 'image/gif',
	'.ics': 'text/calendar; charset=utf-8',
	'.vcf': 'text/vcard; charset=utf-8',
	'.pdf': 'application/pdf',
	'.mp4': 'video/mp4',
	'.woff2': 'font/woff2'
};

// Serve ../conteudo em /conteudo/ no dev e copia a pasta para dist/conteudo no build,
// para que o clone abra exatamente os mesmos arquivos que vão para o AVA.
function conteudoPlugin() {
	return {
		name: 'bv-conteudo',
		configureServer(server) {
			server.watcher.add(pastaConteudo);
			server.watcher.on('change', (arquivo) => {
				if (arquivo.startsWith(pastaConteudo)) server.ws.send({ type: 'custom', event: 'bv:conteudo-mudou', data: { arquivo } });
			});
			server.middlewares.use('/conteudo', (req, res) => {
				const caminho = decodeURIComponent((req.url || '/').split('?')[0]);
				const alvo = path.normalize(path.join(pastaConteudo, caminho));
				if (!alvo.startsWith(pastaConteudo)) { res.statusCode = 403; res.end(); return; }
				fs.stat(alvo, (erro, info) => {
					if (erro || !info.isFile()) { res.statusCode = 404; res.end('Não encontrado'); return; }
					res.setHeader('Content-Type', tipos[path.extname(alvo).toLowerCase()] || 'application/octet-stream');
					res.setHeader('Cache-Control', 'no-store');
					fs.createReadStream(alvo).pipe(res);
				});
			});
		},
		closeBundle() {
			const destino = path.resolve(raiz, 'dist/conteudo');
			if (fs.existsSync(pastaConteudo)) fs.cpSync(pastaConteudo, destino, { recursive: true });
		}
	};
}


// No build, o Rollup não resolve `import(`../lang/${lang}.js`)` dentro de node_modules.
// Troca por um mapa explícito com os idiomas que interessam (pt e en), mantendo o carregamento sob demanda.
function idiomasBrightspacePlugin() {
	const padrao = /import\(`(\.{1,2}\/[\w/.-]*?)\$\{(\w+)\}\.js`\)/g;
	return {
		name: 'bv-idiomas-brightspace',
		apply: 'build',
		transform(codigo, id) {
			if (!id.includes('@brightspace-ui') || !padrao.test(codigo)) return null;
			padrao.lastIndex = 0;
			return codigo.replace(padrao, (trecho, prefixo, variavel) => {
				const pasta = path.resolve(path.dirname(id), prefixo);
				if (!fs.existsSync(pasta)) return trecho;
				const arquivos = fs.readdirSync(pasta).filter((a) => /^(pt|en)([-_][\w-]+)?\.js$/i.test(a));
				if (!arquivos.length) return trecho;
				const entradas = arquivos.map((a) => `'${a.replace(/\.js$/, '')}': () => import('${prefixo}${a}')`).join(', ');
				const reserva = arquivos.includes('en.js') ? `() => import('${prefixo}en.js')` : `() => Promise.reject(new Error('idioma'))`;
				return `(({ ${entradas} })[${variavel}] || (${reserva}))()`;
			});
		}
	};
}

export default defineConfig({
	base: './',
	plugins: [conteudoPlugin(), idiomasBrightspacePlugin()],
	resolve: { dedupe: ['lit', 'lit-html', 'lit-element', '@lit/reactive-element'] },
	server: { fs: { allow: [raiz, pastaConteudo] } },
	// O localize do Brightspace carrega o idioma com import dinâmico (`../lang/${lang}.js`), que o pré-empacotamento quebra.
	optimizeDeps: { exclude: ['@brightspace-ui/core', '@brightspace-ui/labs', 'lit', 'lit-html', 'lit-element', '@lit/reactive-element'] }
});
