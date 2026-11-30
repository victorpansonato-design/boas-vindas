import { css, html, LitElement } from 'lit';

// Imagem do manifesto com espaço reservado elegante enquanto a arte (Codex) não existe.
class BvImagem extends LitElement {
	static properties = {
		src: { type: String },
		alt: { type: String },
		alvo: { type: String },
		rotulo: { type: String },
		variante: { type: String, reflect: true },
		_falhou: { state: true }
	};

	static styles = css`
		:host { display: block; position: relative; overflow: hidden; }
		img { display: block; width: 100%; height: 100%; object-fit: var(--bv-imagem-fit, cover); object-position: var(--bv-imagem-posicao, left top); }
		.reserva {
			position: absolute; inset: 0;
			display: flex; flex-direction: column; justify-content: center; gap: 2px;
			padding: 0 6%;
			background:
				radial-gradient(circle at 1px 1px, rgba(255,255,255,.35) 1px, transparent 1.6px) 0 0 / 9px 9px,
				linear-gradient(115deg, #004f9e 0%, #015290 52%, #0a3f78 52.2%, #0a3f78 100%);
			color: #fff; font-family: Lato, sans-serif; text-align: left;
		}
		.reserva::after {
			content: ''; position: absolute; right: -6%; top: -30%; width: 46%; height: 160%;
			border-left: 10px solid #ffcc33; border-radius: 50% 0 0 50%; opacity: .9;
		}
		.chevrons { color: #ffcc33; font-weight: 700; letter-spacing: -2px; font-size: 14px; }
		.nome { font-size: 13px; font-weight: 700; line-height: 1.2; max-width: 60%; }
		.dim { font-size: 11px; opacity: .85; max-width: 60%; }
		:host([variante="banner"]) .nome { font-size: 18px; }
		:host([variante="banner"]) .dim { font-size: 13px; }
		:host([variante="banner"]) .reserva { justify-content: flex-start; padding-top: 22px; align-items: flex-end; text-align: right; }
		:host([variante="banner"]) .reserva::after { left: -8%; right: auto; border-left: 0; border-right: 12px solid #ffcc33; border-radius: 0 50% 50% 0; }
		:host([variante="tile"]) { height: 100%; }
		:host([variante="tile"]) .reserva { padding: 0 8%; }
		:host([variante="tile"]) .nome { font-size: 14px; }
		:host([variante="aviso"]) .reserva { position: relative; min-height: 150px; border-radius: 6px; }
	`;

	render() {
		if (this._falhou || !this.src) {
			const nome = (this.src || '').split('/').pop();
			return html`<div class="reserva" role="img" aria-label="${this.alt || 'Imagem em produção'}">
				<span class="chevrons">››››</span>
				<span class="nome">${this.rotulo || 'Arte em produção'}</span>
				<span class="dim">${nome}${this.alvo ? html` · ${this.alvo}` : ''}</span>
			</div>`;
		}
		return html`<img src="${this.src}" alt="${this.alt || ''}" @error="${() => { this._falhou = true; }}">`;
	}

	updated(mudou) {
		if (mudou.has('src') && mudou.get('src') !== undefined) this._falhou = false;
	}
}
customElements.define('bv-imagem', BvImagem);
