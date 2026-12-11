/* LABORATÓRIO ESOTÉRICO · interface (Claude, 01/12/2026). Tudo local; nenhum dado sai do computador.
   Mesa estática (sem giro, sem pulso, sem brilho). Todo número vem ao lado do que o acaso daria. */
'use strict';
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const NS = 'http://www.w3.org/2000/svg';
const labText = value => window.LabDynamicLocale.text(value);
const dec = value => LabI18n.lang==='en'?value:value.replace('.', ',');
const pct = (x, d = 1) => dec((x * 100).toFixed(d)) + '%';
const num = (x, d = 2) => dec(Number(x).toFixed(d));

const S = { perfil: 'doug', inicio: null, bloco: null, simples: null, formato: 'grade', ordem: 'natural', mesa: null, marcadas: [], revelado: null,
  t0: Date.now(), pausaIni: null, pausas: 0, detalhe: null, precisao: null, aba: 'inicio', poder: null, simplesSel: null, tentSimples: null };

async function api(acao, extra = {}) {
  const perfilPedido = extra.perfil ?? S.perfil;
  const r = await fetch('/api/lab', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ acao, perfil: S.perfil, ...extra }) });
  const j = await r.json().catch(() => ({ erro: 'resposta inválida' }));
  if (r.status === 401) { location.assign('/entrar'); throw new Error('Sessão encerrada.'); }
  if (!r.ok) throw new Error(labText(j.erro || LabI18n.t('erro ','error ') + r.status));
  if (window.LabHistorico) window.LabHistorico.registrar(acao, perfilPedido, j);
  if (perfilPedido !== S.perfil) throw new Error('O perfil mudou durante a solicitação. Atualize a tela.');
  return j;
}
function toast(msg, mal = false) {
  const t = document.createElement('div'); t.className = 'toast' + (mal ? ' mal' : ''); t.textContent = labText(msg); document.body.appendChild(t);
  setTimeout(() => t.remove(), mal ? 5200 : 3000);
}
const tentar = fn => async (...a) => { try { return await fn(...a); } catch (e) { toast(e.message || String(e), true); } };

/* ------------------------------------------------------------------ navegação */
function irPara(aba) {
  S.aba = aba;
  $$('#abas .b').forEach(b => b.classList.toggle('on', b.dataset.aba === aba));
  $$('.aba').forEach(s => s.classList.toggle('on', s.id === 'aba-' + aba));
  const render = ({ inicio: () => renderInicio(), mesa: () => renderMesa(), simples: () => renderSimples(), precisao: () => renderPrecisao(), condicoes: () => renderCondicoes(), contas: () => renderContas(), simbolos: () => renderSimbolos(), sigilos: () => renderSigilosMesa(), pendulo: () => renderPendulo(), blocos: () => renderBlocos(), experimentos: () => window.LabExperimentos.mostrar(), aprendizado: () => renderAprendizado(), ajuda: () => renderAjuda(), 'historico-local': () => window.LabHistorico.mostrar() }[aba] || (() => { }));
  Promise.resolve().then(render).catch(e=>toast(e.message || String(e),true));
}
$('#abas').addEventListener('click', e => { const b = e.target.closest('.b'); if (b) irPara(b.dataset.aba); });
document.addEventListener('keydown', e => { if (e.key === 'F1') { e.preventDefault(); if(window.LabEducacao) window.LabEducacao.abrir('guia'); else irPara('ajuda'); } });
let letra = 0;
$('#bLetra').onclick = () => { letra = (letra + 1) % 3; document.body.classList.remove('letra-1', 'letra-2'); if (letra) document.body.classList.add('letra-' + letra); };

async function carregarInicio() {
  S.inicio = await api('inicio');
  if (S.inicio.perfil_autorizado) S.perfil = S.inicio.perfil_autorizado;
  const sel = $('#perfil');
  sel.innerHTML = S.inicio.perfis.map(p => `<option value="${esc(p.id)}">${esc(p.nome)}</option>`).join('');
  sel.value = S.perfil; sel.disabled = !!S.inicio.celular;
  $('#avisoAcaso').textContent = labText(S.inicio.aviso);
  const s = $('#selo'); s.textContent = S.inicio.aprende ? (S.inicio.motor_grafo || 'aprende em grafo') : 'grafo desligado'; s.classList.toggle('ok', S.inicio.aprende);
  S.bloco = S.inicio.bloco_aberto;
  S.simples = S.inicio.bloco_simples;
}
$('#perfil').onchange = tentar(async e => { S.perfil = e.target.value; S.revelado = null; M.marc = []; M.cliques = []; await carregarInicio(); irPara(S.aba); });

/* ------------------------------------------------------------------ início */
async function renderInicio() {
  const I = S.inicio, el = $('#aba-inicio');
  const aberto = S.bloco, simp = S.simples;
  const cartaoAberto = aberto ? `<div class="vidro painel"><h2>Bloco aberto</h2>
      <p>${esc(labText(aberto.modo_nome))} · ${aberto.m} dezenas por jogo · feitos <b class="numero">${aberto.feitas}</b> de ${aberto.tamanho}.</p>
      <p class="sub">Até aqui: <b class="numero">${aberto.acertos_total}</b> acertos; o acaso daria cerca de <b class="numero">${num(aberto.esperado_ate_aqui)}</b>.</p>
      <button class="btn" id="bContinuar">Continuar na mesa</button></div>` : '';
  const cartaoSimples = simp ? `<div class="vidro painel"><h2>Bloco de ${esc(labText(simp.tipo_nome))} aberto</h2><p>Feitas ${simp.feitas} de ${simp.tamanho}.</p><button class="btn" id="bContinuarS">Continuar</button></div>` : '';
  const semana = (I.semana || []).map(s => `<tr><td>${esc(s.nome)}</td><td class="numero">${s.n}</td><td class="numero">${s.acertos}</td><td class="numero">${num(s.esperado)}</td><td class="numero">${s.faixa95[0]} a ${s.faixa95[1]}</td><td>${esc(labText(s.leitura))}</td></tr>`).join('');
  el.innerHTML = `<div class="duas">
    <div class="vidro painel form"><h2>Novo bloco de dezenas</h2>
      <p class="sub">Você marca <b>m</b> dezenas de 60 e o programa mede quantas coincidem com um jogo de 6 que ele tranca antes.</p>
      <label>Tipo de sorteio</label><select id="fModo">${Object.entries(I.modos).map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join('')}</select>
      <div class="linha"><div style="flex:1"><label>Dezenas por jogo (m)</label><input id="fM" type="number" min="1" max="30" value="10"></div>
      <div style="flex:1"><label>Jogos no bloco</label><input id="fTam" type="number" min="5" max="100" value="20"></div></div>
      <div class="linha"><div style="flex:1"><label>Como você está</label><select id="fCans">${I.cansaco.map(c => `<option value="${esc(c)}" ${c === 'normal' ? 'selected' : ''}>${esc(labText(c))}</option>`).join('')}</select></div>
      <div style="flex:1"><label>Estresse (1 a 5, opcional)</label><select id="fEst"><option value="0">não informar</option>${[1, 2, 3, 4, 5].map(n => `<option>${n}</option>`).join('')}</select></div></div>
      <label>Hipótese (escreva antes de começar, se tiver)</label><input id="fHip" maxlength="300" placeholder="ex.: marco melhor na colmeia pela manhã">
      <button class="btn grande" id="bIniciar" ${aberto || simp ? 'disabled' : ''}>Começar o bloco</button>
      <p class="aviso">O número de dezenas fica travado no começo do bloco. Blocos com m diferente nunca são somados.</p>
    </div>
    <div>${cartaoAberto}${cartaoSimples}
      <div class="vidro painel" id="boxPoder"><h2>O que o acaso diz</h2><p class="vazio">calculando…</p></div>
      <div class="vidro painel"><h2>Séries até agora (cada uma contra o seu acaso)</h2>
        ${semana ? `<table class="tabela"><tr><th>Série</th><th>Jogos</th><th>Acertos</th><th>Acaso daria</th><th>Faixa de 95%</th><th>Leitura</th></tr>${semana}</table>` : '<p class="vazio">Ainda não há blocos fechados.</p>'}</div>
      <div class="vidro painel"><h3>Dados da Mega</h3><p class="sub">${I.dados.concursos} concursos (até o ${I.dados.ultimo}), cópia própria do Lab (sha256 ${esc(I.dados.sha256)}…), copiada em ${esc(I.dados.copiado_em)}.</p></div>
    </div></div>`;
  $('#bIniciar').onclick = tentar(async () => {
    await api('iniciar', { dados: { modo: $('#fModo').value, m: +$('#fM').value, tamanho: +$('#fTam').value, cansaco: $('#fCans').value, estresse: +$('#fEst').value, hipotese: $('#fHip').value } });
    await carregarInicio(); S.revelado = null; M.marc = []; M.cliques = []; M.ladoEscolhido = false; marcarTempo(); irPara('mesa');
  });
  if ($('#bContinuar')) $('#bContinuar').onclick = () => irPara('mesa');
  if ($('#bContinuarS')) $('#bContinuarS').onclick = () => irPara('simples');
  const atualizaPoder = tentar(async () => {
    const m = Math.max(1, Math.min(30, +$('#fM').value || 10)); const p = await api('poder', { m });
    $('#boxPoder').innerHTML = `<h2>O que o acaso diz</h2>
      <p>Marcando <b>${m}</b> de 60, o acaso dá <b class="numero">${num(p.esperado_por_jogo)}</b> acerto por jogo. Chance de acertar só por sorte, em um jogo:</p>
      <p><span class="chip ac">ao menos 1: ${pct(p.chance_ao_menos_1)}</span><span class="chip ac">ao menos 2: ${pct(p.chance_ao_menos_2)}</span><span class="chip ac">ao menos 3: ${pct(p.chance_ao_menos_3)}</span></p>
      <p class="sub">Para enxergar de verdade um ganho de +0,1 acerto por jogo são necessários cerca de <b>${p.sorteios_para_ver['0.1']}</b> jogos; para +0,2, cerca de <b>${p.sorteios_para_ver['0.2']}</b>; para +0,3, cerca de <b>${p.sorteios_para_ver['0.3']}</b>.
      Zener de 20% para 25%: cerca de ${p.zener_20_para_25} tentativas. Dado de 16,7% para 20%: cerca de ${p.dado_16_para_20}.</p>
      <p class="aviso">Olhar muitos recortes (formato, ordem, horário…) engana: com 14 recortes, a chance de ao menos um parecer "especial" só por sorte é ${pct(p.recortes['14'])}; com 154, ${pct(p.recortes['154'], 2)}.</p>`;
  });
  $('#fM').oninput = atualizaPoder; atualizaPoder();
}

/* ------------------------------------------------------------------ Zener e dado */
const ZENER = {
  /* 06/12: as cinco cartas têm o desenho na MESMA caixa de 44x44 (de 10 a 54), com o mesmo traço */
  circulo: '<circle cx="32" cy="32" r="22"/>', cruz: '<path d="M32 10V54M10 32H54"/>', ondas: '<path d="M10 21q5.5-7 11 0t11 0t11 0M10 32q5.5-7 11 0t11 0t11 0M10 43q5.5-7 11 0t11 0t11 0"/>',
  quadrado: '<rect x="10" y="10" width="44" height="44"/>', estrela: '<path d="M32.0 8.2L46.2 52.0L9.0 24.9L55.0 24.9L17.8 52.0Z"/>'
};
const NOME_ZENER = { circulo: 'círculo', cruz: 'cruz', ondas: 'ondas', quadrado: 'quadrado', estrela: 'estrela' };
async function renderSimples() {
  const el = $('#aba-simples'), I = S.inicio;
  if (!I.zener_dado) { el.innerHTML = `<div class="vidro painel"><h2>Zener e dado indisponíveis</h2><p>O motor de treino do Tarô não carregou ou mudou de contrato:</p><ul>${(I.problemas_taro || []).map(p => `<li>${esc(p)}</li>`).join('')}</ul><p class="sub">O treino de dezenas segue funcionando.</p></div>`; return; }
  const B = S.simples;
  if (!B) {
    el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Novo bloco</h2>
      <p class="sub">Cartas de Zener (25 cartas, 5 símbolos, cada um 5 vezes: acaso de 1 em 5) ou dado virtual (acaso de 1 em 6). O alvo é trancado antes do seu palpite.</p>
      <label>Tipo</label><select id="zTipo"><option value="zener">Cartas de Zener (25)</option><option value="dado">Número do dado (30)</option></select>
      <label>Como você está</label><select id="zCans">${I.cansaco.map(c => `<option value="${esc(c)}" ${c === 'normal' ? 'selected' : ''}>${esc(labText(c))}</option>`).join('')}</select>
      <label>Hipótese (opcional)</label><input id="zHip" maxlength="300">
      <button class="btn grande" id="zIniciar" ${S.bloco ? 'disabled' : ''}>Começar</button></div>
      <div class="vidro painel"><h2>Régua do acaso</h2><p>Zener: acaso de <b>20%</b>, esperado 5 acertos em 25. O dado: <b>16,7%</b>, esperado 5 em 30. A faixa de 95% de quem só chuta aparece no resultado, calculada pela conta exata.</p>
      <p class="aviso">O motor usa o Tarô quando disponível ou o motor local compatível. O Lab mostra a faixa binomial de referência.</p></div></div>`;
    $('#zIniciar').onclick = tentar(async () => { const t = $('#zTipo').value; await api('iniciar_simples', { dados: { tipo: t, tamanho: t === 'zener' ? 25 : 30, cansaco: $('#zCans').value, hipotese: $('#zHip').value } }); await carregarInicio(); S.simplesSel = null; S.tentSimples = null; marcarTempo(); renderSimples(); });
    return;
  }
  const prox = B.proxima, rev = S.tentSimples;
  const opcoes = B.tipo === 'zener'
    ? `<div class="zcartas">${B.opcoes.map(o => `<button type="button" class="zcarta ${S.simplesSel === o ? 'on' : ''}" data-v="${o}" aria-label="${NOME_ZENER[o]}"><svg viewBox="0 0 64 64" aria-hidden="true">${ZENER[o]}</svg><span class="sub">${NOME_ZENER[o]}</span></button>`).join('')}</div>`
    : `<div class="numdado">${B.opcoes.map(o => `<div class="dd ${S.simplesSel === o ? 'on' : ''}" data-v="${o}">${o}</div>`).join('')}</div>`;
  const ac = B.acertos || 0;
  el.innerHTML = `<div class="zlayout"><div class="vidro painel form"><div class="linha entre"><h2>${esc(labText(B.tipo_nome))} · tentativa ${rev ? rev.n : (prox || B.tamanho)} de ${B.tamanho}</h2><span class="sub">Placar: <b class="numero">${ac}</b> em ${B.feitas} (acaso: ${num(B.feitas * B.acaso)})</span></div>
    ${prox && !rev ? `<p class="sub">Alvo trancado. Impressão: <span class="impressao">${esc(B.tentativas.find(t => t.n === prox).impressao)}</span></p>${opcoes}
      <div class="linha zbaixo"><div><label>Confiança (1 a 5)</label><select id="zConf">${[1, 2, 3, 4, 5].map(n => `<option ${n === 3 ? 'selected' : ''}>${n}</option>`).join('')}</select></div>
      <button class="btn grande" id="zSelar" ${S.simplesSel ? '' : 'disabled'}>Selar e revelar</button></div>` : ''}
    ${rev ? `<div class="revelado ${rev.t.acertou ? '' : 'mal'}"><b>${rev.t.acertou ? 'Acertou' : 'Errou'}</b>: você escolheu ${esc(rev.t.palpite)}, saiu ${esc(rev.t.alvo)}. O acaso daria ${pct(B.acaso)} de acerto por tentativa.
      ${B.tipo === 'zener' && ZENER[rev.t.palpite] && ZENER[rev.t.alvo] ? `<div class="zcartas zduas"><div class="zcarta"><svg viewBox="0 0 64 64">${ZENER[rev.t.palpite]}</svg><span class="sub">você</span></div><div class="zcarta ${rev.t.acertou ? 'on' : ''}"><svg viewBox="0 0 64 64">${ZENER[rev.t.alvo]}</svg><span class="sub">saiu</span></div></div>` : ''}</div><button class="btn grande" id="zProx">${B.proxima ? 'Próxima' : 'Continuar'}</button>` : ''}
    ${!prox && !rev ? `<h3>Bloco completo</h3><label>Como você está agora</label><select id="zCansFim">${I.cansaco.map(c => `<option value="${esc(c)}">${esc(labText(c))}</option>`).join('')}</select><button class="btn grande" id="zFechar">Fechar e ver o resultado</button>` : ''}
    <details><summary>Fechar agora, incompleto</summary><select id="zCansFim2">${I.cansaco.map(c => `<option value="${esc(c)}">${esc(labText(c))}</option>`).join('')}</select><button class="btn s" id="zFecharInc">Fechar como incompleto</button></details></div>
    <p class="aviso">Um bloco curto não prova nada. A faixa exata de 95% e a conta do acaso aparecem no resultado.</p></div>`;
  $$('#aba-simples [data-v]').forEach(x => x.onclick = () => { S.simplesSel = x.dataset.v; renderSimples(); });
  if ($('#zSelar')) $('#zSelar').onclick = tentar(async () => { const r = await api('selar_simples', { dados: { n: prox, palpite: S.simplesSel, confianca: +$('#zConf').value, tempo_s: (Date.now() - S.t0) / 1000, pausas_s: 0 } }); S.tentSimples = { n: prox, t: r.tentativa }; S.simples = r.bloco; S.simplesSel = null; renderSimples(); });
  if ($('#zProx')) $('#zProx').onclick = () => { S.tentSimples = null; marcarTempo(); renderSimples(); };
  const fechar = tentar(async c => { const r = await api('fechar_simples', { cansaco: c }); await carregarInicio(); S.tentSimples = null; irPara('blocos'); mostrarDetalhe(r); });
  if ($('#zFechar')) $('#zFechar').onclick = () => fechar($('#zCansFim').value);
  if ($('#zFecharInc')) $('#zFecharInc').onclick = () => fechar($('#zCansFim2').value);
}

/* ------------------------------------------------------------------ precisão (gráfico com a linha do acaso e a faixa de 95%) */
function grafico(s) {
  const W = 640, H = 220, L = 46, R = 12, T = 12, Bt = 28;
  const c = s.curva || [];
  if (c.length < 2) return '<p class="sub">Poucos pontos para desenhar a curva.</p>';
  const esp = s.esperado_por_jogo;
  const ys = c.flatMap(p => [p.media, p.lo ?? p.media, p.hi ?? p.media]).concat([esp]);
  let ymin = Math.min(...ys), ymax = Math.max(...ys); const pad = (ymax - ymin) * .1 || .05; ymin -= pad; ymax += pad;
  const x = n => L + (n - c[0].n) / (c[c.length - 1].n - c[0].n || 1) * (W - L - R), y = v => T + (1 - (v - ymin) / (ymax - ymin)) * (H - T - Bt);
  const faixa = c.some(p => p.lo !== undefined) ? `<path class="faixa" d="M${c.map(p => x(p.n) + ' ' + y(p.hi)).join('L')}L${[...c].reverse().map(p => x(p.n) + ' ' + y(p.lo)).join('L')}Z"/>` : '';
  const ticks = [ymin + pad, esp, ymax - pad].map(v => `<text x="${L - 6}" y="${y(v) + 4}" text-anchor="end">${num(v, 2)}</text>`).join('');
  return `<svg class="graf" viewBox="0 0 ${W} ${H}" role="img" aria-label="Curva de acertos contra o acaso">
    <line class="eixo" x1="${L}" y1="${T}" x2="${L}" y2="${H - Bt}"/><line class="eixo" x1="${L}" y1="${H - Bt}" x2="${W - R}" y2="${H - Bt}"/>${faixa}
    <line class="lacaso" x1="${L}" y1="${y(esp)}" x2="${W - R}" y2="${y(esp)}"/>
    <path class="linhaserie" d="M${c.map(p => x(p.n) + ' ' + y(p.media)).join('L')}"/>${ticks}
    <text x="${L}" y="${H - 8}">${c[0].n}</text><text x="${W - R}" y="${H - 8}" text-anchor="end">${c[c.length - 1].n} jogos</text>
    <text x="${W - R}" y="${y(esp) - 6}" text-anchor="end" fill="#d6cbe8">linha do acaso</text></svg>`;
}
async function renderPrecisao() {
  const el = $('#aba-precisao'); const r = await api('precisao'); S.precisao = r.series;
  if (!r.series.length) { el.innerHTML = '<div class="vidro painel"><p class="vazio">Ainda não há blocos fechados. A precisão aparece aqui, uma série por tipo e por m, cada uma contra o seu acaso.</p></div>'; return; }
  el.innerHTML = r.series.map(s => `<div class="vidro serie"><h3>${esc(labText(s.nome))}</h3>
    <p><span class="chip">${s.n} ${s.tipo === 'dezenas' ? LabI18n.t('jogos','draws') : LabI18n.t('tentativas','attempts')}</span><span class="chip">${s.blocos} ${s.blocos===1?LabI18n.t('bloco','block'):LabI18n.t('blocos','blocks')}</span>
    <span class="chip">${LabI18n.t("acertos: ","hits: ")}<b class="numero">${s.acertos}</b></span><span class="chip ac">${LabI18n.t("o acaso daria ","expected by chance ")}${num(s.esperado)}</span><span class="chip ac">${LabI18n.t("faixa de 95%: ","95% range: ")}${s.faixa95[0]} a ${s.faixa95[1]}</span>
    <span class="chip ac">${LabI18n.t("p (acaso, cauda superior): ","p (chance, upper tail): ")}${num(s.p_valor, 3)}</span></p>
    <p>${esc(labText(s.leitura))}</p>${s.tipo === 'dezenas' ? `<p class="sub">${LabI18n.t("Média ","Mean ")}${num(s.media_por_jogo ?? 0, 3)}${LabI18n.t(" acerto por jogo; "," hit per draw; ")}${LabI18n.t("o acaso daria ","expected by chance ")}${num(s.esperado_por_jogo, 2)}${LabI18n.t(". Para ver +0,1 por jogo de verdade: cerca de ",". To detect +0.1 per draw: about ")}${s.sorteios_para_ver_mais_0_1} jogos.</p>` : ''}${grafico(s)}</div>`).join('');
}

/* ------------------------------------------------------------------ condições: cansaço, horário, formato… com recortes corrigidos */
const NOME_DIM = { formato: 'Formato da mesa', ordem: 'Ordem das dezenas', cansaco: 'Como você estava', hora: 'Horário', estresse: 'Estresse (1 a 5)', posicao: 'Posição no bloco' };
async function renderCondicoes() {
  const el = $('#aba-condicoes'); const r = await api('condicoes');
  if (!r.series.length) { el.innerHTML = '<div class="vidro painel"><p class="vazio">Ainda não há jogos fechados. Quando houver, esta tela mostra em que condições você acerta mais ou menos que o acaso, com o número de jogos de cada recorte e a correção por olhar muitos recortes.</p></div>' + cuidadosHtml(r); acrescentaVista(el); return; }
  el.innerHTML = cuidadosHtml(r) + `<div class="vidro painel"><h2>Treinos por semana</h2><table class="tabela"><tr><th>Semana</th><th>Blocos</th><th>Jogos</th><th>Minutos</th></tr>${r.semana.map(s => `<tr><td>${esc(s.semana)}</td><td>${s.blocos}</td><td>${s.jogos}</td><td>${num(s.minutos, 1)}</td></tr>`).join('')}</table>
    <h3>Quanto demora para cansar</h3><p>${esc(labText(r.tempo.leitura))}</p>${r.tempo.faixas.length ? `<table class="tabela"><tr><th>Posição no bloco</th><th>Jogos</th><th>Tempo médio por jogo</th></tr>${r.tempo.faixas.map(f => `<tr><td>${esc(f.faixa)}</td><td>${f.n}</td><td>${num(f.tempo_medio_s, 1)} s</td></tr>`).join('')}</table>` : ''}</div>` +
    r.series.map(s => {
      const dims = {}; s.celulas.forEach(c => (dims[c.dim] = dims[c.dim] || []).push(c));
      return `<div class="vidro painel"><h2>${esc(nomeSerie(s.serie))}</h2>
      <p><span class="chip">${s.n} jogos</span><span class="chip">${s.recortes_olhados}${LabI18n.t(" recortes olhados"," subsets examined")}</span><span class="chip ac">${LabI18n.t("o acaso daria ","expected by chance ")}${num(s.esperado_por_jogo, 2)} por jogo</span></p>
      ${s.sugestoes.length ? `<div class="revelado"><b>Sugestões que passaram na correção e se confirmaram em dados novos:</b><ul>${s.sugestoes.map(g => `<li>${esc(labText(NOME_DIM[g.dim]))}: <b>${esc(labText(g.valor))}</b> ficou ${g.direcao} do acaso (${g.n_antigo} jogos antes, ${g.n_novo} depois; excesso ${num(g.excesso_antigo, 2)} e ${num(g.excesso_novo, 2)} por jogo).</li>`).join('')}</ul></div>` : `<div class="revelado mal"><b>Nenhuma sugestão.</b> ${esc(labText(s.motivo_sem_sugestao))}</div>`}
      ${Object.entries(dims).map(([d, cs]) => `<h3>${esc(labText(NOME_DIM[d] || d))}</h3><table class="tabela"><tr><th>Recorte</th><th>Jogos</th><th>Média por jogo</th><th>Acaso daria</th><th>p (ajustado)</th><th></th></tr>${cs.map(c => `<tr style="${c.descritivo ? 'opacity:.6' : ''}"><td>${esc(labText(c.valor))}</td><td>${c.n}</td><td>${num(c.media_por_jogo, 2)}</td><td>${num(s.esperado_por_jogo, 2)}</td><td>${num(c.p_ajustado, 3)}</td><td>${c.descritivo ? '<span class="chip">'+LabI18n.t('cedo para dizer (menos de 30)','too early to tell (fewer than 30)')+'</span>' : c.p_ajustado <= 0.05 ? `<span class="chip ac">${esc(labText(c.direcao))} do acaso, a confirmar</span>` : '<span class="chip">'+esc(labText('igual ao acaso'))+'</span>'}</td></tr>`).join('')}</table>`).join('')}</div>`;
    }).join('');
  acrescentaVista(el);
}
function cuidadosHtml(r) { return `<div class="vidro painel"><h3>Cuidados</h3><ul>${r.cuidados.map(c => `<li>${esc(c)}</li>`).join('')}</ul><p class="sub">Regras: recorte com menos de ${r.regras.minimo_por_recorte} jogos é só descrição; correção ${esc(r.regras.correcao)}.</p></div>`; }
const nomeSerie = k => { const [t, modo, m] = k.split('|'); return LabI18n.t(`Dezenas, ${m.slice(1)} por jogo, ${modo === 'sistema' ? 'sorteio do programa' : modo === 'passado' ? 'passado às cegas' : 'concurso futuro (selado antes)'}`,`Numbers, ${m.slice(1)} per draw, ${modo === 'sistema' ? 'program draw' : modo === 'passado' ? 'blind historical draw' : 'future draw (sealed beforehand)'}`); };

/* ------------------------------------------------------------------ banco de contas numéricas */
async function renderContas() {
  const el = $('#aba-contas'), L = await api('contas_lista');
  const meus = Object.keys(L.cifras_do_doug || {});
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Calculadora de contas</h2>
    <p class="sub">Mostra o que cada conta dá. É tradição simbólica, calculada assim: <b>não indica dezena nem aposta</b>.</p>
    <label class="rot">Texto (nome, palavra)</label><input id="cTexto" maxlength="200" placeholder="ex.: Maria">
    <label class="rot">Cifra</label><select id="cCifra">${Object.entries(L.cifras).map(([k, v]) => `<option value="${k}">${esc(LabContasLocale.text(v))}</option>`).join('')}${meus.map(n => `<option data-user-content value="meu:${esc(n)}">${LabI18n.t('Minha cifra:','My cipher:')} ${esc(n)}</option>`).join('')}</select>
    <div class="linha"><div style="flex:1"><label class="rot">Data</label><input id="cData" type="date"></div><div style="flex:1"><label class="rot">Concurso (opcional)</label><input id="cConc" type="number" min="1"></div></div>
    <button class="btn" id="bCalc">Calcular</button>
    <details><summary>Criar minha cifra (letra = número)</summary><label class="rot">Nome da cifra</label><input id="mcNome" maxlength="60"><label class="rot">Letras (ex.: A=1, B=2, C=3)</label><textarea id="mcMapa" rows="3" placeholder="A=1, B=2, C=3, …"></textarea>
    <button class="btn s" id="bSalvaCifra">Salvar cifra</button></details></div>
    <div><div class="vidro painel" id="resCalc"><p class="vazio">Escreva um texto ou escolha uma data e calcule.</p></div></div></div>
  <div class="vidro painel"><h2>${LabI18n.t("Medir as ","Evaluate ")}técnicas contra o acaso</h2>
    <p class="sub">${LabI18n.t("Cada técnica (conta + mapeamento para dezenas) é aplicada a","Each technique (calculation + number mapping) is applied to")} <b>${LabI18n.t("todos","all")}</b> os concursos passados e medida contra o acaso exato. Como são ${L.tecnicas.length}${LabI18n.t(" técnicas, olhar todas infla o achado: a correção de Benjamini–Hochberg entra sobre o conjunto inteiro."," techniques, examining all of them inflates findings: Benjamini–Hochberg adjustment covers the entire set.")}</p>
    <button class="btn" id="bMedir">${LabI18n.t("Medir as ","Evaluate ")}${L.tecnicas.length}${LabI18n.t(" técnicas"," techniques")}</button><div id="resMedir"></div></div>
  <div class="vidro painel" id="boxMinha"></div>
  <div class="vidro painel" id="boxNum"></div>
  <div class="vidro painel" id="boxMCR"></div>`;
  painelMinhaTecnica($('#boxMinha'));
  painelNumerologia($('#boxNum'));
  painelMCR($('#boxMCR'));
  $('#bCalc').onclick = tentar(async () => {
    const c = $('#cCifra').value, proprio = c.startsWith('meu:') ? L.cifras_do_doug[c.slice(4)] : null;
    const r = await api('contas_calcular', { dados: { texto: $('#cTexto').value, data: $('#cData').value, concurso: $('#cConc').value, cifra: proprio ? 'pitagorica' : c, mapa_proprio: proprio } });
    const t = r.texto, o = r.texto_na_outra_cifra;
    $('#resCalc').innerHTML = `<h3>Resultado</h3><p class="aviso">${esc(LabContasLocale.text(r.aviso))}</p>
      ${t ? `<p>${LabI18n.t("Texto: soma ","Text: sum ")}<b>${t.soma}</b>${LabI18n.t(", reduzida ",", reduced ")}<b>${t.reduzido}</b>${LabI18n.t(", com números mestres ",", with master numbers ")}<b>${t.mestre}</b> (${t.letras}${LabI18n.t(" letras)."," letters).")}${o ? `${LabI18n.t(" Na outra cifra: soma "," In the other cipher: sum ")}${o.soma}${LabI18n.t(", reduzida ",", reduced ")}${o.reduzido}.` : ''}</p>` : ''}
      ${r.data ? `<p>${LabI18n.t("Data: soma dos algarismos ","Date: sum of digits ")}<b>${r.data.soma_algarismos}</b>${LabI18n.t(", raiz ",", root ")}<b>${r.data.raiz}</b>${LabI18n.t(", mestre ",", master ")}${r.data.mestre}${LabI18n.t(", dia da semana ",", day of week ")}${r.data.dia_da_semana}.</p>` : ''}
      ${r.concurso ? `<p>${LabI18n.t("Concurso: raiz ","Draw: root ")}<b>${r.concurso.raiz}</b>.</p>` : ''}
      ${r.tecnicas ? `<h3>O que cada técnica "aponta" (descrição, não recomendação)</h3><table class="tabela"><tr><th>Técnica</th><th>Dezenas</th></tr>${r.tecnicas.map(x => `<tr><td>${esc(LabContasLocale.text(x.nome))}</td><td class="numero">${x.dezenas.map(pad2).join(' ')}</td></tr>`).join('')}</table>` : ''}`;
  });
  $('#bSalvaCifra').onclick = tentar(async () => {
    const mapa = {}; for (const p of $('#mcMapa').value.split(/[,;\n]+/)) { const m = p.trim().match(/^([A-Za-zÀ-ÿ])\s*=\s*(\d{1,2})$/); if (m) mapa[m[1].toUpperCase()] = +m[2]; }
    await api('cifra_salvar', { dados: { nome: $('#mcNome').value, mapa } }); toast('Cifra salva.'); renderContas();
  });
  $('#bMedir').onclick = tentar(async () => {
    $('#bMedir').disabled = true; $('#resMedir').innerHTML = '<p class="sub">medindo…</p>';
    const r = await api('contas_medir', { dados: {} }); $('#bMedir').disabled = false;
    $('#resMedir').innerHTML = `<div class="revelado ${r.com_diferenca ? '' : 'mal'}"><p><b>${r.com_diferenca}</b> ${LabI18n.t('de','of')} ${r.tecnicas_medidas}${LabI18n.t(" técnicas passaram na correção. "," techniques passed the adjustment. ")}${r.com_diferenca ? LabI18n.t('Confirme em dados novos antes de acreditar.','Confirm with new data.') : LabI18n.t('Nenhuma se destaca do acaso: igual ao acaso é um resultado válido.','None differs detectably from chance: compatibility with chance is a valid result.')}</p>
      <p class="sub">${LabI18n.t("Olhando ","Examining ")}${r.recortes_olhados}${LabI18n.t(" técnicas, a chance de ao menos uma parecer \"especial\" só por sorte seria "," techniques, the chance of at least one appearing unusual by chance would be ")}${pct(r.chance_de_ao_menos_uma_parecer_especial_so_por_sorte)}${LabI18n.t(" sem a correção. Concursos medidos: "," without adjustment. Draws evaluated: ")}${r.linhas[0] ? r.linhas[0].n : 0}${LabI18n.t(" (datas de "," (dates available: ")}${r.datas_conhecidas}).</p>
      ${r.avisos_de_dados.length ? `<p class="aviso">${LabI18n.t("Dado suspeito na fonte das datas: concursos ","Potential issue in date source: draws ")}${r.avisos_de_dados.map(a => a.concurso_a + LabI18n.t(' e ',' and ') + a.concurso_b + LabI18n.t(' com a mesma data (',' with the same date (') + a.data_a + ')').join('; ')}${LabI18n.t(". O Lab não corrige a fonte.",". The Lab does not correct the source.")}</p>` : ''}</div>
      <table class="tabela"><tr><th>Técnica</th><th>Jogos</th><th>Acertos</th><th>Acaso daria</th><th>p</th><th>p ajustado</th><th>Leitura</th></tr>${r.linhas.map(l => `<tr><td>${esc(LabContasLocale.text(l.nome))}</td><td>${l.n}</td><td>${l.acertos}</td><td>${num(l.esperado, 1)}</td><td>${num(l.p, 3)}</td><td>${num(l.p_ajustado, 3)}</td><td>${l.veredito === 'igual ao acaso' ? '<span class="chip">'+esc(LabContasLocale.text('igual ao acaso'))+'</span>' : '<span class="chip ac">' + esc(labText(l.veredito)) + '</span>'}</td></tr>`).join('')}</table>`;
  });
}

/* ------------------------------------------------------------------ blocos feitos */
async function renderBlocos() {
  const el = $('#aba-blocos'); const r = await api('blocos');
  el.innerHTML = `<div class="duas"><div class="vidro painel"><h2>Blocos feitos</h2>${r.blocos.length ? `<table class="tabela"><tr><th>Quando</th><th>Tipo</th><th>Placar</th></tr>${r.blocos.map(b => `<tr class="lin" data-id="${esc(b.id)}" style="cursor:pointer"><td>${esc((b.criado || '').slice(0, 16))}</td><td>${esc(labText(b.tipo_nome))}</td><td class="numero">${b.acertos} (acaso ${num(b.esperado)})</td></tr>`).join('')}</table>` : '<p class="vazio">Nenhum bloco fechado ainda.</p>'}</div>
    <div class="vidro painel" id="detalhe"><p class="vazio">Escolha um bloco à esquerda.</p></div></div>`;
  $$('#aba-blocos .lin').forEach(tr => tr.onclick = tentar(async () => mostrarDetalhe(await api('resultado', { id: tr.dataset.id }))));
  if (S.detalhe) { mostrarDetalhe(S.detalhe); S.detalhe = null; }
}
function mostrarDetalhe(r) {
  const el = $('#detalhe'); if (!el) return;
  const dist = r.distribuicao ? `<h3>Quantos acertos por jogo</h3><table class="tabela"><tr><th>Acertos</th><th>Seus jogos</th><th>O acaso daria</th></tr>${r.distribuicao.map(d => `<tr><td>${d.k}</td><td>${d.feitos}</td><td>${num(d.esperados)}</td></tr>`).join('')}</table>` : '';
  const tent = r.tentativas.map(t => `<tr><td>${t.n}</td><td>${Array.isArray(t.alvo) ? t.alvo.map(x => String(x).padStart(2, '0')).join(' ') : esc(t.alvo)}${t.concurso ? ` <span class="sub">(conc. ${t.concurso})</span>` : ''}</td><td>${Array.isArray(t.palpite) ? t.palpite.map(x => String(x).padStart(2, '0')).join(' ') : esc(t.palpite)}</td><td class="numero">${t.acertos ?? (t.acertou ? 'sim' : 'não')}</td></tr>`).join('');
  el.innerHTML = `<h2>${esc(labText(r.tipo_nome))}</h2><p><span class="chip">${esc(labText(r.estado))}</span>${r.modo_nome ? `<span class="chip">${esc(labText(r.modo_nome))}</span>` : ''}<span class="chip">${r.feitas} de ${r.tamanho}</span><span class="chip">antes: ${esc(labText(r.cansaco_antes))}</span><span class="chip">depois: ${esc(labText(r.cansaco_fim || '—'))}</span></p>
    <div class="revelado ${r.acertos > r.faixa95[1] ? '' : 'mal'}"><p><b class="numero">${r.acertos}</b> acertos. O acaso daria <b class="numero">${num(r.esperado)}</b>, e 95% de quem só chuta fica entre <b class="numero">${r.faixa95[0]}</b> e <b class="numero">${r.faixa95[1]}</b>.</p>
    <p>${esc(labText(r.frase))}</p><p class="sub">Probabilidade de obter esse placar ou maior sob o modelo de acaso: ${pct(r.p_valor, 1)}.${r.chance_ao_menos_1_por_jogo ? ` Acertar ao menos 1 num jogo, só por sorte: ${pct(r.chance_ao_menos_1_por_jogo)}.` : ''}</p></div>
    ${r.hipotese ? `<p class="sub">Hipótese anotada antes: ${esc(r.hipotese)}</p>` : ''}${dist}
    ${r.lentidao !== null && r.lentidao !== undefined ? `<p class="sub">Tempo por jogo: ${r.lentidao > 0.2 ? 'foi ficando mais lento' : r.lentidao < -0.2 ? 'foi ficando mais rápido' : 'estável'} (${num(r.lentidao * 100, 0)}% do começo ao fim).</p>` : ''}
    <h3>Jogo a jogo</h3><table class="tabela"><tr><th>#</th><th>Saiu</th><th>Você marcou</th><th>Acertos</th></tr>${tent}</table>`;
}

/* ------------------------------------------------------------------ aprendizado e ajuda */
async function renderAprendizado() {
  const r = await api('aprendizado');
  $('#aba-aprendizado').innerHTML = `<div class="vidro painel"><h2>Aprendizado em grafo</h2>
    <p>O grafo guarda o que o <b>seu uso</b> mostra: quais formatos, ordens e condições (cansaço, horário) ficaram acima ou abaixo do acaso. O peso de uma ligação só muda pela <b>diferença ao acaso</b>.</p>
    <p class="aviso">O código e as telas são infraestrutura do Claude. O grafo não aprende "a prever": aprende o que o doug fez e como foi contra o acaso. Nada vai para o cérebro do Nerael sem passar pelo portão, por ordem do doug.</p>
    <table class="tabela"><tr><th>Grafo</th><th>Nós</th><th>Arestas</th><th>Episódios</th></tr>${r.grafos.map(g => g.erro ? `<tr><td>${esc(g.nome)}</td><td colspan="3">${esc(g.erro)}</td></tr>` : `<tr><td>${esc(g.nome)}</td><td>${g.nos}</td><td>${g.arestas}</td><td>${g.episodios}</td></tr>`).join('')}</table></div><div class="vidro painel" id="boxLig"></div>`;
  painelLigacoes($('#boxLig'));
}
function renderAjuda() {
  $('#aba-ajuda').innerHTML = `<div class="vidro painel ajuda"><h2>Instrução</h2>
    <p class="aviso"><b>Antes de tudo:</b> ${esc(labText(S.inicio.aviso))}</p>
    <h3>O que este programa é</h3><p>Um treino de percepção de números. Você marca dezenas, o programa tranca um jogo antes e compara. Ao lado de cada placar sempre está o que o acaso daria.</p>
    <h3>Como treinar</h3><ol><li>No <b>Início</b>, escolha o tipo, o número de dezenas por jogo (padrão 10) e quantos jogos (padrão 20), diga como está e comece.</li>
    <li>Na <b>Mesa de marcação</b>, escolha o formato e a ordem das dezenas. Clique nas dezenas ou arraste por cima de várias.</li>
    <li>Quando marcar exatamente m dezenas, <b>Selar e revelar</b>. Depois de selado não troca.</li><li>No fim do bloco diga como está e veja o resultado contra a faixa do acaso.</li></ol>
    <h3>Dois jeitos de treinar</h3><ul><li><b>Sorteio do programa:</b> o programa sorteia 6 de 60 e tranca antes (a impressão aparece). Instantâneo, dá volume.</li>
    <li><b>Passado às cegas:</b> um concurso real antigo fica escondido; você vê só os 10 jogos anteriores a ele.</li></ul>
    <h3>Por que a régua do acaso</h3><p>Marcando 10 de 60, o esperado é 1,0 acerto por jogo, e acertar ao menos 1 só por sorte acontece em 68,3% dos jogos. Para enxergar um ganho real de +0,1 por jogo são precisos cerca de 600 jogos. Por isso o programa não comemora blocos curtos.</p>
    <h3>Olhar muitos recortes engana</h3><p>Se você olha 14 formatos, 11 ordens, horários e estados, algum vai parecer especial só por sorte. O programa mostra o número de jogos de cada recorte e só trata como diferença o que passa na correção.</p>
    <h3>Atalhos</h3><p><kbd>F1</kbd> abre esta instrução. <b>A+</b> aumenta a letra. No passo a passo: <kbd>Esc</kbd> sai, setas e <kbd>Enter</kbd> andam.</p>
    <h3>Passo a passo e manual</h3><p>O passo a passo mostra balões apontando cada controle, na ordem de uso. O manual é um documento curto com prints.</p>
    <div class="linha"><button class="btn" id="ajTour1">Passo a passo: primeiros passos</button><button class="btn s" id="ajTour2">Passo a passo: a Mesa</button><button class="btn s" id="ajTour3">Passo a passo: Condições e Banco de contas</button><button class="btn s" id="ajTour4">Passo a passo: Símbolos</button><button class="btn s" id="ajTour5">Passo a passo: Sigilos e pontos</button><button class="btn s" id="ajTour6">Passo a passo: Pêndulo</button><button class="btn s" id="ajManual">Abrir o manual</button></div></div>`;
  [['#ajTour1', 'principal'], ['#ajTour2', 'mesa'], ['#ajTour3', 'contas'], ['#ajTour4', 'simbolos'], ['#ajTour5', 'sigilos_mesa'], ['#ajTour6', 'pendulo']].forEach(([s, n]) => $(s).onclick = () => Tour.iniciar(n));
  $('#ajManual').onclick = tentar(async () => { const r = await api('abrir_manual'); toast('Manual aberto: ' + String(r.arquivo).split(/[\x5c/]/).pop()); });
}

(async () => { try { await carregarInicio(); irPara('inicio'); } catch (e) { document.body.insertAdjacentHTML('beforeend', `<div class="toast mal">Não consegui iniciar: ${esc(e.message)}</div>`); } })();
