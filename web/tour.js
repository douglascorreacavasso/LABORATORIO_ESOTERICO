// TOUR GUIADO · padrão dos programas do doug (Claude, 01/12/2026).
// Pedido do doug: em todos os programas, um passo a passo com balões que apontam certinho para cada controle ("primeiro você faz assim, depois assim"),
// além de um manualzinho em documento. Este arquivo é a peça COMUM: cada programa copia tour.js para a sua pasta web e registra os seus passos.
//
//   Tour.registrar({ nome: 'principal', titulo: 'Passo a passo', passos: [
//       { alvo: '#botao', titulo: 'Primeiro, escolha quem usa', texto: 'Clique aqui e …', antes: () => abrirAba('inicio') },   // antes (opcional) prepara a tela
//       { alvo: '#campo', titulo: '…', texto: '…', semAlvo: 'Esta parte aparece depois que você …' },                              // semAlvo (opcional) se o alvo não existir
//   ]});
//   Tour.iniciar('principal');          // botão «Passo a passo» chama isto
//   Tour.verificar('principal');        // devolve os passos cujo alvo não foi achado (para teste)
//
// Regras visuais (conforto do doug): cores suaves, nada de piscar ou pulsar; só um esmaecer curto. Esc sai, setas e Enter andam.
'use strict';
(() => {
  if (window.Tour) return;
  const registro = {};
  const tr=(pt,en)=>window.LabI18n?.t(pt,en)||pt;
  let ativo = null;                       // {nome, i, el:{capa, foco, bal, seta}, sessao}
  const css = [
    '.tour-capa{position:fixed;inset:0;z-index:9000;background:transparent}',
    '.tour-foco{position:fixed;z-index:9001;border-radius:12px;pointer-events:none;box-shadow:0 0 0 9999px rgba(10,8,24,.60),0 0 0 3px var(--tour-acc,#e8c872);transition:all .25s ease}',
    '.tour-foco.sem{box-shadow:0 0 0 9999px rgba(10,8,24,.60);border-radius:0}',
    ".tour-bal{position:fixed;z-index:9002;width:340px;max-width:calc(100vw - 24px);max-height:calc(100dvh - 24px);overflow:auto;padding:14px 16px 12px;border-radius:14px;background:var(--tour-bg,#f4ead2);color:var(--tour-fg,#2b2135);box-shadow:0 10px 30px rgba(0,0,0,.5);font:15px/1.45 'Segoe UI',system-ui,sans-serif}",
    ".tour-bal h3{margin:0 0 6px;font:600 17px/1.3 'Segoe UI',system-ui,sans-serif;color:var(--tour-fg,#2b2135)}",
    '.tour-bal p{margin:0 0 10px}',
    '.tour-bal .tour-meta{font-size:12.5px;opacity:.75;margin-bottom:6px}',
    '.tour-bal .tour-nota{font-size:13px;opacity:.85;border-left:3px solid var(--tour-acc,#c9a24b);padding-left:8px;margin:0 0 10px}',
    '.tour-bal .tour-bts{display:flex;gap:8px;justify-content:space-between;align-items:center}',
    '.tour-bal button{font:inherit;font-size:14px;padding:7px 14px;border-radius:9px;border:1px solid rgba(43,33,53,.35);background:rgba(43,33,53,.06);color:inherit;cursor:pointer}',
    '.tour-bal button.principal{background:var(--tour-fg,#2b2135);color:var(--tour-bg,#f4ead2);border-color:transparent}',
    '.tour-bal button:hover{filter:brightness(1.08)}',
    '.tour-bal button:disabled{opacity:.4;cursor:default}',
    '.tour-seta{position:fixed;z-index:9002;width:16px;height:16px;background:var(--tour-bg,#f4ead2);transform:rotate(45deg)}',
    '@media (max-height:620px){.tour-bal{width:300px;padding:9px 12px 8px;font-size:14px}.tour-bal h3{font-size:15px;margin-bottom:4px}.tour-bal p{margin-bottom:6px}.tour-bal .tour-meta{margin-bottom:3px}}',
    '@media (max-height:620px){body.tour-aberto{padding-bottom:70vh}}',
    '@media (pointer:coarse){.tour-bal button{min-height:40px;padding:8px 16px}}',
    '@media (prefers-reduced-motion:reduce){.tour-foco{transition:none}}',
  ].join('\n');
  function injetarCss() { if (document.getElementById('tour-css')) return; const s = document.createElement('style'); s.id = 'tour-css'; s.textContent = css; document.head.appendChild(s); }
  const espera = ms => new Promise(r => setTimeout(r, ms));
  function achar(alvo) { try { return typeof alvo === 'function' ? alvo() : document.querySelector(alvo); } catch (e) { return null; } }
  function visivel(el) { if (!el) return false; const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; }
  async function esperarAlvo(alvo, ms) {
    const fim = Date.now() + (ms || 2500);
    while (Date.now() < fim) { const el = achar(alvo); if (visivel(el)) return el; await espera(120); }
    return null;
  }

  function sobra(a, r) {                  // área do balão a que fica sobre o alvo r
    const w = Math.max(0, Math.min(a.x + a.w, r.right) - Math.max(a.x, r.left)), h = Math.max(0, Math.min(a.y + a.h, r.bottom) - Math.max(a.y, r.top));
    return w * h;
  }
  // 06/12/2026 (celular deitado): além dos quatro lados do alvo, o balão pode ficar "ancorado" num canto da janela; escolhe a posição que menos cobre o alvo.
  function posicionar(bal, seta, rect) {
    const W = window.innerWidth, H = window.innerHeight, m = 12;
    const bw = bal.offsetWidth, bh = bal.offsetHeight;
    seta.style.display = 'none';
    if (!rect) { bal.style.left = Math.max(m, (W - bw) / 2) + 'px'; bal.style.top = Math.max(m, (H - bh) / 2) + 'px'; return; }
    const clampX = x => Math.min(Math.max(m, x), W - bw - m), clampY = y => Math.min(Math.max(m, y), H - bh - m);
    const esp = { baixo: H - rect.bottom - 18, cima: rect.top - 18, direita: W - rect.right - 18, esquerda: rect.left - 18 };
    const cabe = { baixo: esp.baixo >= bh, cima: esp.cima >= bh, direita: esp.direita >= bw, esquerda: esp.esquerda >= bw };
    const lado = ['baixo', 'cima', 'direita', 'esquerda'].find(l => cabe[l]);
    let x, y, ancorado = false;
    if (lado === 'baixo') { x = rect.left + rect.width / 2 - bw / 2; y = rect.bottom + 16; }
    else if (lado === 'cima') { x = rect.left + rect.width / 2 - bw / 2; y = rect.top - bh - 16; }
    else if (lado === 'direita') { x = rect.right + 16; y = rect.top + rect.height / 2 - bh / 2; }
    else if (lado === 'esquerda') { x = rect.left - bw - 16; y = rect.top + rect.height / 2 - bh / 2; }
    else {                                                  // nenhum lado cabe: tenta os cantos e as laterais da janela e fica com o que menos cobre o alvo
      ancorado = true;
      const cand = [[W - bw - m, H - bh - m], [m, H - bh - m], [W - bw - m, m], [m, m], [(W - bw) / 2, H - bh - m], [(W - bw) / 2, m], [m, (H - bh) / 2], [W - bw - m, (H - bh) / 2], [rect.left + rect.width - bw, H - bh - m], [rect.left, H - bh - m]];
      let melhor = null;
      for (const [cx_, cy_] of cand) { const o = sobra({ x: cx_, y: cy_, w: bw, h: bh }, rect); if (!melhor || o < melhor.o) melhor = { x: cx_, y: cy_, o }; }
      x = melhor.x; y = melhor.y;
    }
    x = clampX(x); y = clampY(y);
    bal.style.left = x + 'px'; bal.style.top = y + 'px';
    // seta: aponta para o centro do alvo, presa à borda do balão
    const cx = Math.min(Math.max(x + 22, rect.left + rect.width / 2), x + bw - 22), cy = Math.min(Math.max(y + 22, rect.top + rect.height / 2), y + bh - 22);
    seta.style.display = 'block';
    let face = lado;
    if (ancorado) {                                         // a seta sai da face do balão que olha para o alvo
      const dx = (rect.left + rect.width / 2) - (x + bw / 2), dy = (rect.top + rect.height / 2) - (y + bh / 2);
      face = Math.abs(dx) / Math.max(1, bw) > Math.abs(dy) / Math.max(1, bh) ? (dx > 0 ? 'direita' : 'esquerda') : (dy > 0 ? 'baixo' : 'cima');
    }
    if (face === 'baixo') { seta.style.left = (cx - 8) + 'px'; seta.style.top = ancorado ? (y + bh - 8) + 'px' : (y - 8) + 'px'; }
    else if (face === 'cima') { seta.style.left = (cx - 8) + 'px'; seta.style.top = ancorado ? (y - 8) + 'px' : (y + bh - 8) + 'px'; }
    else if (face === 'direita') { seta.style.left = ancorado ? (x + bw - 8) + 'px' : (x - 8) + 'px'; seta.style.top = (cy - 8) + 'px'; }
    else { seta.style.left = ancorado ? (x - 8) + 'px' : (x + bw - 8) + 'px'; seta.style.top = (cy - 8) + 'px'; }
  }

  async function mostrar(i) {
    const T = ativo; if (!T) return;
    const def = registro[T.nome], p = def.passos[i];
    T.i = i;
    const sessao = T.sessao = (T.sessao || 0) + 1;
    if (p.antes) { try { await p.antes(); } catch (e) { /* segue mesmo assim */ } }
    const el = await esperarAlvo(p.alvo, p.antes ? 3000 : 1500);
    if (ativo !== T || T.sessao !== sessao) return;            // o usuário andou ou saiu enquanto esperava
    if (el) {
      el.scrollIntoView({ block: 'center', inline: 'nearest' });
      if (window.innerHeight < 620) {        // tela baixa (celular deitado): o alvo sobe para logo abaixo do cabeçalho, para sobrar espaço embaixo para o balão
        const alto = el.getBoundingClientRect().height, topo = (document.querySelector('header') || { offsetHeight: 0 }).offsetHeight + 8;
        if (alto < window.innerHeight * 0.4) { el.scrollIntoView({ block: 'start', inline: 'nearest' }); window.scrollBy(0, -topo); }
      }
      await espera(80);
    }
    if (ativo !== T || T.sessao !== sessao) return;
    const r = el ? el.getBoundingClientRect() : null;
    const pad = 6;
    const foco = T.el.foco, bal = T.el.bal, seta = T.el.seta;
    if (r) { foco.className = 'tour-foco'; foco.style.cssText = 'left:' + (r.left - pad) + 'px;top:' + (r.top - pad) + 'px;width:' + (r.width + 2 * pad) + 'px;height:' + (r.height + 2 * pad) + 'px'; }
    else { foco.className = 'tour-foco sem'; foco.style.cssText = 'left:0;top:0;width:0;height:0'; }
    bal.innerHTML = '';
    const meta = document.createElement('div'); meta.className = 'tour-meta'; meta.textContent = (def.titulo || tr('Passo a passo','Step by step')) + tr(' · passo ',' · step ') + (i + 1) + tr(' de ',' of ') + def.passos.length;
    const h = document.createElement('h3'); h.textContent = p.titulo || '';
    const t = document.createElement('p'); t.textContent = p.texto || '';
    bal.append(meta, h, t);
    if (!el && p.semAlvo) { const n = document.createElement('p'); n.className = 'tour-nota'; n.textContent = p.semAlvo; bal.appendChild(n); }
    const bts = document.createElement('div'); bts.className = 'tour-bts';
    const sair = document.createElement('button'); sair.textContent = tr('Sair','Exit'); sair.onclick = () => Tour.sair();
    const dir = document.createElement('div'); dir.style.cssText = 'display:flex;gap:8px';
    const volta = document.createElement('button'); volta.textContent = tr('Voltar','Back'); volta.disabled = i === 0; volta.onclick = () => mostrar(i - 1);
    const prox = document.createElement('button'); prox.className = 'principal'; prox.textContent = i === def.passos.length - 1 ? tr('Terminar','Finish') : tr('Próximo','Next');
    prox.onclick = () => (i === def.passos.length - 1 ? Tour.sair(true) : mostrar(i + 1));
    dir.append(volta, prox); bts.append(sair, dir); bal.appendChild(bts);
    posicionar(bal, seta, r);
    prox.focus();
  }

  const Tour = {
    registrar(def) { registro[def.nome] = def; },
    lista() { return Object.keys(registro); },
    ativo() { return !!ativo; },
    async iniciar(nome, desde) {
      if (!registro[nome]) throw new Error(tr('tour desconhecido: ','unknown tour: ') + nome);
      Tour.sair();
      injetarCss();
      document.body.classList.add('tour-aberto');
      const capa = document.createElement('div'); capa.className = 'tour-capa'; capa.setAttribute('role', 'dialog'); capa.setAttribute('aria-label', tr('Passo a passo','Step by step'));
      const foco = document.createElement('div'); foco.className = 'tour-foco';
      const seta = document.createElement('div'); seta.className = 'tour-seta';
      const bal = document.createElement('div'); bal.className = 'tour-bal';
      document.body.append(capa, foco, seta, bal);
      ativo = { nome, i: desde || 0, el: { capa, foco, bal, seta }, sessao: 0 };
      document.addEventListener('keydown', teclas, true); window.addEventListener('resize', reposicionar);
      await mostrar(desde || 0);
    },
    sair(terminou) {
      if (!ativo) return;
      Object.values(ativo.el).forEach(e => e.remove());
      document.body.classList.remove('tour-aberto');
      const nome = ativo.nome; ativo = null;
      document.removeEventListener('keydown', teclas, true); window.removeEventListener('resize', reposicionar);
      try { if (terminou) localStorage.setItem('tour_visto_' + nome, '1'); } catch (e) { /* sem armazenamento */ }
    },
    visto(nome) { try { return localStorage.getItem('tour_visto_' + nome) === '1'; } catch (e) { return false; } },
    // para teste: percorre os passos (sem mostrar) e devolve os que não acharam o alvo
    async verificar(nome) {
      const def = registro[nome]; const faltam = [];
      for (let i = 0; i < def.passos.length; i++) {
        const p = def.passos[i];
        if (p.antes) { try { await p.antes(); } catch (e) { faltam.push({ i: i + 1, titulo: p.titulo, erro: 'antes falhou: ' + e.message }); continue; } }
        const el = await esperarAlvo(p.alvo, 3000);
        if (!el) faltam.push({ i: i + 1, titulo: p.titulo, alvo: String(p.alvo), semAlvo: !!p.semAlvo });
      }
      return faltam;
    },
  };
  function reposicionar() { if (!ativo) return; const p=registro[ativo.nome].passos[ativo.i], el=achar(p.alvo), r=visivel(el)?el.getBoundingClientRect():null; const {foco,bal,seta}=ativo.el; if(r){foco.className="tour-foco";foco.style.cssText=`left:${r.left-6}px;top:${r.top-6}px;width:${r.width+12}px;height:${r.height+12}px`;} else {foco.className="tour-foco sem";foco.style.cssText="left:0;top:0;width:0;height:0";} posicionar(bal,seta,r); }
  function teclas(ev) {
    if (!ativo) return;
    const def = registro[ativo.nome];
    if (ev.key === 'Escape') { ev.preventDefault(); ev.stopPropagation(); Tour.sair(); }
    else if (ev.key === 'ArrowRight' || ev.key === 'Enter') { ev.preventDefault(); ev.stopPropagation(); if (ativo.i < def.passos.length - 1) mostrar(ativo.i + 1); else Tour.sair(true); }
    else if (ev.key === 'ArrowLeft') { ev.preventDefault(); ev.stopPropagation(); if (ativo.i > 0) mostrar(ativo.i - 1); }
  }
  window.Tour = Tour;
})();
