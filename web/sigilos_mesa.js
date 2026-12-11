/* LABORATÓRIO ESOTÉRICO · Mesa de sigilos e pontos riscados (Claude, 06/12/2026).
   Tradição tratada como tradição: o desenho é estudo de composição; o programa não mede nem promete efeito no mundo.
   Todo desenho vem do servidor local (determinístico: a mesma frase + a mesma variação dão sempre o mesmo desenho). */
'use strict';
const SGM = { sub: 'criar', cat: null, form: { finalidade: 'calma', frase: '', metodo: 'letras', tirar_vogais: true, semente: 1, planeta: 'lua', linha: 'basico', elementos: [] }, res: null, comp: null, gal: null };
const SG_SUBS = [['criar', 'Criar (motor 2.0)'], ['prontos', 'Padrões prontos'], ['comparar', 'Qual é melhor?'], ['biblioteca', 'Minha biblioteca'], ['fontes', 'De onde vem'], ['v1', 'Versão antiga']];

async function renderSigilosMesa() {
  const el = $('#aba-sigilos');
  if (!SGM.cat) SGM.cat = await api('sig_catalogo');
  if (!SGM.form.frase) SGM.form.frase = SGM.cat.finalidades.find(f => f.id === SGM.form.finalidade).frase;
  el.innerHTML = `<div class="sub-abas" id="subSgm">${SG_SUBS.map(([k, n]) => `<button class="opc ${SGM.sub === k ? 'on' : ''}" data-s="${k}">${n}</button>`).join('')}</div>
    <p class="aviso" id="sgmAviso">${esc(window.LabSigilLocale.translate(SGM.cat.aviso_sigilo))}</p><div id="sgmCorpo"></div>`;
  $$('#subSgm .opc').forEach(b => b.onclick = () => { SGM.sub = b.dataset.s; renderSigilosMesa(); });
  await ({ criar: sgmCriarV2, v1: sgmCriar, prontos: sgmProntosV2, comparar: sgmComparar, biblioteca: sgmBiblioteca, fontes: sgmFontes }[SGM.sub])($('#sgmCorpo'));
}

/* ------------------------------------------------------------ Criar */
function sgmPedido() {
  const F = SGM.form;
  const p = { metodo: F.metodo, frase: F.frase, semente: F.semente, tirar_vogais: F.tirar_vogais, planeta: F.planeta, linha: F.linha };
  if (F.metodo === 'ponto' && F.elementos.length) p.elementos = F.elementos;
  return p;
}
async function sgmCriar(el) {
  const C = SGM.cat, F = SGM.form;
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Criar um sigilo ou ponto riscado</h2>
    <p class="sub">Escolha a intenção, ajuste a frase e o método. A mesma frase com a mesma variação dá sempre o mesmo desenho; mude a variação para ver outros.</p>
    <label class="rot" for="sgmFin">Intenção (16 prontas)</label>
    <select id="sgmFin">${C.finalidades.map(f => `<option value="${f.id}" ${f.id === F.finalidade ? 'selected' : ''}>${esc(window.LabSigilLocale.translate(f.nome))}</option>`).join('')}</select>
    <label class="rot" for="sgmFrase">Frase de intenção</label><input id="sgmFrase" maxlength="200" value="${esc(F.frase)}">
    <label class="rot" for="sgmMet">Método</label>
    <select id="sgmMet">${Object.entries(C.metodos).map(([k, m]) => `<option value="${k}" ${k === F.metodo ? 'selected' : ''}>${esc(window.LabSigilLocale.translate(m.nome))}</option>`).join('')}</select>
    <p class="sub" id="sgmMetTxt"></p>
    <div id="sgmOpcoes"></div>
    <div class="linha" id="sgmVar"><div style="flex:1"><label class="rot" for="sgmSem">Variação (0 a 9999)</label><input id="sgmSem" type="number" min="0" max="9999" value="${F.semente}"></div>
      <button class="btn s" id="sgmOutra" type="button">Outra variação</button></div>
    <p class="sub" id="sgmSemTxt"></p>
    <button class="btn grande" id="sgmGerar">Desenhar</button></div>
    <div class="vidro painel" id="sgmRes"><p class="vazio">Escolha e desenhe.</p></div></div>`;
  const opcoes = () => {
    const m = $('#sgmMet').value; F.metodo = m;
    $('#sgmMetTxt').textContent = `${window.LabSigilLocale.translate(C.metodos[m].resumo)}. ${LabI18n.t('Vaza para quem vê?','Phrase exposure:')} ${window.LabSigilLocale.translate(C.metodos[m].vaza)}. ${LabI18n.t('Refazer à mão:','Reproduce by hand:')} ${window.LabSigilLocale.translate(C.metodos[m].refazer)}.`;
    let h = '';
    if (m === 'letras' || m === 'roda') h = `<label class="caixinha rot"><input type="checkbox" id="sgmVog" ${F.tirar_vogais ? 'checked' : ''}> tirar as vogais</label>`;
    if (m === 'kamea') h = `<label class="rot" for="sgmPla">Quadrado planetário (Agrippa)</label><select id="sgmPla">${C.planetas.map(p => `<option value="${p.id}" ${p.id === F.planeta ? 'selected' : ''}>${esc(window.LabSigilLocale.translate(p.nome))} · ${p.ordem}×${p.ordem} · soma ${p.constante} · ${esc(window.LabSigilLocale.translate(p.para))}</option>`).join('')}</select>`;
    if (m === 'ponto') h = `<label class="rot" for="sgmLin">Linha do ponto</label><select id="sgmLin">${C.linhas.map(l => `<option value="${l.id}" ${l.id === F.linha ? 'selected' : ''}>${esc(window.LabSigilLocale.translate(l.nome || l.id))}</option>`).join('')}</select>
      <details><summary class="sub">Escolher os elementos à mão</summary><div class="linha" style="flex-wrap:wrap">${Object.entries(C.elementos).map(([k, e]) => `<label class="caixinha"><input type="checkbox" class="sgmEl" value="${k}" ${F.elementos.includes(k) ? 'checked' : ''}> ${esc(window.LabSigilLocale.translate(e.nome))}</label>`).join('')}</div></details>`;
    $('#sgmOpcoes').innerHTML = h;
    const usa = m === 'letras' || m === 'ponto';
    $('#sgmVar').style.display = usa ? '' : 'none';
    $('#sgmSemTxt').textContent = usa ? '' : 'Neste método o desenho só depende da frase: mesma frase, mesmo desenho.';
    if ($('#sgmVog')) $('#sgmVog').onchange = e => F.tirar_vogais = e.target.checked;
    if ($('#sgmPla')) $('#sgmPla').onchange = e => F.planeta = e.target.value;
    if ($('#sgmLin')) $('#sgmLin').onchange = e => F.linha = e.target.value;
    $$('.sgmEl').forEach(c => c.onchange = () => F.elementos = $$('.sgmEl').filter(x => x.checked).map(x => x.value));
  };
  $('#sgmMet').onchange = opcoes; opcoes();
  $('#sgmFin').onchange = e => {
    const f = C.finalidades.find(x => x.id === e.target.value); F.finalidade = f.id; F.frase = f.frase; $('#sgmFrase').value = f.frase;
    F.planeta = f.planeta; F.linha = f.linha; opcoes();
  };
  $('#sgmFrase').oninput = e => F.frase = e.target.value;
  $('#sgmSem').oninput = e => F.semente = Math.max(0, Math.min(9999, parseInt(e.target.value) || 0));
  $('#sgmOutra').onclick = () => { F.semente = Math.floor(Math.random() * 10000); $('#sgmSem').value = F.semente; $('#sgmGerar').click(); };
  $('#sgmGerar').onclick = tentar(async () => {
    const r = await api('sig_gerar', { dados: Object.assign(sgmPedido(), { tam: 420 }) });
    SGM.res = r; sgmMostrar();
  });
  if (SGM.res) sgmMostrar();
}
function sgmMostrar() {
  const r = SGM.res, box = $('#sgmRes'); if (!box) return;
  const leit = r.leituras && r.leituras.length ? `<details open><summary class="sub">O que cada símbolo costuma significar na tradição</summary><ul class="sub">${r.leituras.map(x => `<li>${esc(typeof x === 'string' ? x : (x.nome ? window.LabSigilLocale.translate(x.nome) + ': ' + window.LabSigilLocale.translate(x.leitura) : JSON.stringify(x)))}</li>`).join('')}</ul></details>` : '';
  box.innerHTML = `<h2>${esc(window.LabSigilLocale.translate(r.metodo_nome))}</h2><div class="sg-desenho">${LabSigilLocale.svg(r.svg)}</div>
    <p class="sub">Assinatura do desenho: <b class="numero">${esc(r.assinatura)}</b> · variação ${r.semente}${r.letras_que_ficam && r.letras_que_ficam.length ? ' · letras: <b>' + r.letras_que_ficam.join(' ') + '</b>' : ''}${r.numeros ? ' · números: <b>' + r.numeros.join(' ') + '</b>' : ''}</p>
    <details><summary class="sub">Passo a passo</summary><ol class="sub">${(r.passos || []).map(p => `<li>${esc(window.LabSigilLocale.translate(p))}</li>`).join('')}</ol></details>${leit}
    ${r.oculto ? `<p class="sub">Este item tem a frase escondida: para refazer, digite a frase de novo.</p><a class="btn s peq" download="sigilo.svg" href="data:image/svg+xml;charset=utf-8,${encodeURIComponent(LabSigilLocale.svg(r.svg))}">Baixar SVG</a>` : `
    <div class="linha" style="margin-top:.6rem"><input id="sgmNome" maxlength="60" placeholder="nome (opcional)" style="flex:1"><label class="caixinha"><input type="checkbox" id="sgmEsc"> esconder a frase na biblioteca</label>
      <button class="btn" id="sgmSalvar">Guardar na biblioteca</button></div>
    <div class="linha" style="margin-top:.5rem"><button class="btn s peq" id="sgmBaixaE">Baixar SVG (fundo escuro)</button><button class="btn s peq" id="sgmBaixaC">Baixar SVG para imprimir (fundo claro)</button></div>`}
    <p class="aviso">${esc(window.LabSigilLocale.translate(r.aviso))}</p>`;
  if (r.oculto) return;
  $('#sgmSalvar').onclick = tentar(async () => {
    await api('sig_salvar', { dados: Object.assign(sgmPedido(), { nome: $('#sgmNome').value, esconder_frase: $('#sgmEsc').checked }) });
    toast('Guardado na biblioteca.');
  });
  const baixa = (claro, nome) => tentar(async () => {
    const x = await api('sig_gerar', { dados: Object.assign(sgmPedido(), { claro, tam: 800 }) });
    const a = document.createElement('a'); a.download = nome; a.href = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(LabSigilLocale.svg(x.svg)); document.body.appendChild(a); a.click(); a.remove();
  });
  $('#sgmBaixaE').onclick = baixa(false, 'sigilo_escuro.svg'); $('#sgmBaixaC').onclick = baixa(true, 'sigilo_para_imprimir.svg');
}

/* ------------------------------------------------------------ Padrões prontos */
async function sgmProntos(el) {
  el.innerHTML = '<div class="vidro painel"><p class="vazio">montando os 64 desenhos…</p></div>';
  if (!SGM.gal) SGM.gal = (await api('sig_galeria')).itens;
  const nomes = SGM.cat.metodos;
  el.innerHTML = `<div class="vidro painel"><h2>Padrões prontos: ${SGM.gal.length} intenções × 4 métodos</h2>
    <p class="sub">Cada cartão é uma frase pronta desenhada pelos quatro métodos. Clique num desenho para levá-lo à mesa de criação e mexer à vontade.</p></div>
    ${SGM.gal.map(f => `<div class="vidro painel"><h3>${esc(window.LabSigilLocale.translate(f.nome))}</h3><p class="sub">“${esc(f.frase)}” · Quadrado: ${esc(f.planeta)} · linha: ${esc(f.linha)}</p>
      <div class="sg-grade">${Object.keys(nomes).map(m => `<button class="sg-cartao" data-f="${f.id}" data-m="${m}" title="Abrir na mesa de criação"><span>${LabSigilLocale.svg(f.desenhos[m]) || ''}</span><small>${esc(nomes[m].nome.split(' (')[0])}</small></button>`).join('')}</div></div>`).join('')}`;
  $$('.sg-cartao').forEach(b => b.onclick = () => {
    const f = SGM.cat.finalidades.find(x => x.id === b.dataset.f);
    Object.assign(SGM.form, { finalidade: f.id, frase: f.frase, metodo: b.dataset.m, planeta: f.planeta, linha: f.linha, semente: 1, elementos: [] });
    SGM.res = null; SGM.sub = 'criar'; renderSigilosMesa().then(() => $('#sgmGerar').click());
  });
}

/* ------------------------------------------------------------ Comparativo */
async function sgmComparar(el) {
  el.innerHTML = '<div class="vidro painel"><p class="vazio">medindo os métodos nas 16 frases prontas…</p></div>';
  if (!SGM.comp) SGM.comp = await api('sig_comparar');
  const C = SGM.comp, m = C.melhor_em;
  const rot = { unicidade: 'mais único (frases diferentes dão desenhos diferentes)', sensibilidade: 'mais sensível (trocar uma letra muda o desenho)', simplicidade: 'mais simples de refazer à mão' };
  el.innerHTML = `<div class="vidro painel"><h2>Qual método é melhor?</h2><p class="sub">${esc(LabI18n.t(C.leitura,'The ritual drawing study is excluded because the phrase only selects the line. The 16 presets are compared by uniqueness, sensitivity to a one-letter change, simplicity and phrase exposure. There is no universally best method; the Laboratory measures drawings, never effects in the world.'))}</p>
    <p>${Object.entries(rot).map(([k, t]) => `<span class="chip ac">${esc(t)}: <b>${esc(window.LabSigilLocale.translate((SGM.cat.metodos[m[k]] || {}).nome || m[k]))}</b></span>`).join('')}</p>
    <div class="rolagem"><table class="tabela"><thead><tr><th>Método</th><th>Unicidade</th><th>Sensibilidade a 1 letra</th><th>Segmentos</th><th>Cruzamentos</th><th>Comprimento</th><th>Vaza a frase?</th><th>Refazer à mão</th></tr></thead><tbody>
    ${C.metodos.map(x => `<tr><td>${esc(window.LabSigilLocale.translate(x.nome))}</td><td class="numero">${pct(x.unicidade, 0)}</td><td class="numero">${pct(x.sensibilidade, 0)}</td><td class="numero">${num(x.segmentos, 1)}</td><td class="numero">${num(x.cruzamentos, 1)}</td><td class="numero">${num(x.comprimento, 1)}</td><td>${esc(window.LabSigilLocale.translate(x.vaza))}</td><td>${esc(window.LabSigilLocale.translate(x.refazer))}</td></tr>`).join('')}</tbody></table></div>
    <p class="sub">Nada aqui mede se um sigilo “funciona”: isso não é mensurável pelo programa. Medem-se só propriedades do desenho. “Melhor” depende do que você quer: ser único, ser fácil de refazer, ou não revelar a frase a quem olha.</p></div>`;
}

/* ------------------------------------------------------------ Biblioteca */
async function sgmBiblioteca(el) {
  const L = (await api('sig_lista')).itens;
  el.innerHTML = `<div class="vidro painel"><h2>Minha biblioteca</h2>${L.length ? '' : '<p class="vazio">Nada guardado ainda. Desenhe um sigilo e use “Guardar na biblioteca”.</p>'}
    <div class="sg-grade">${L.map(i => `<div class="sg-cartao" style="cursor:default"><span id="bib_${i.id}"></span><small data-user-content>${esc(i.nome)}</small>
      <small class="sub">${esc(i.criado.slice(0, 10))} · ${esc(i.assinatura)}</small>
      <div class="linha"><button class="btn s peq" data-ver="${i.id}">Abrir</button><button class="btn s peq" data-arq="${i.id}">Arquivar</button></div></div>`).join('')}</div></div>`;
  for (const i of L) { api('sig_ver', { id: i.id }).then(v => { const e = $('#bib_' + i.id); if (e) e.innerHTML = LabSigilLocale.svg(v.svg) || ''; }).catch(() => { }); }
  $$('[data-ver]').forEach(b => b.onclick = tentar(async () => {
    const v = await api('sig_ver', { id: b.dataset.ver }); const p = v.item.pedido || {};
    SGM.res = v; SGM.sub = 'criar';
    if (v.pedido_escondido) { v.oculto = true; }
    else Object.assign(SGM.form, { frase: p.frase || '', metodo: p.metodo || 'letras', tirar_vogais: p.tirar_vogais !== false, semente: p.semente ?? 1, planeta: p.planeta || 'lua', linha: p.linha || 'basico', elementos: p.elementos || [] });
    await renderSigilosMesa();
  }));
  $$('[data-arq]').forEach(b => b.onclick = tentar(async () => { await api('sig_arquivar', { id: b.dataset.arq }); renderSigilosMesa(); }));
}

/* ------------------------------------------------------------ Fontes */
function sgmFontes(el) {
  const C = SGM.cat;
  el.innerHTML = `<div class="vidro painel"><h2>De onde vem cada coisa</h2>
    <p class="aviso">${esc(window.LabSigilLocale.translate(C.aviso_ponto))}</p>
    <h3>Métodos de sigilo</h3><ul class="sub">${Object.values(C.metodos).map(m => `<li><b>${esc(window.LabSigilLocale.translate(m.nome))}</b>: ${esc(window.LabSigilLocale.translate(m.resumo))}.</li>`).join('')}</ul>
    <h3>Quadrados planetários (Agrippa, <i>De occulta philosophia</i>, 1533)</h3><ul class="sub">${C.planetas.map(p => `<li><b>${esc(window.LabSigilLocale.translate(p.nome))}</b>: ${p.ordem}×${p.ordem}, soma de cada linha, coluna e diagonal = ${p.constante}. Associado a ${esc(window.LabSigilLocale.translate(p.para))}. Verificado por conta nos testes do programa.</li>`).join('')}</ul>
    <h3>Linhas de pontos riscados</h3><ul class="sub">${C.linhas.map(l => `<li><b>${esc(window.LabSigilLocale.translate(l.nome || l.id))}</b>: ${esc(window.LabSigilLocale.translate(l.origem))}</li>`).join('')}</ul>
    <h3>Os 18 elementos</h3><ul class="sub">${Object.values(C.elementos).map(e => `<li><b>${esc(window.LabSigilLocale.translate(e.nome))}</b>: ${esc(window.LabSigilLocale.translate(e.leitura))}</li>`).join('')}</ul>
    <p class="sub">Quando uma fonte tem pouca base, o próprio texto diz. Não foi incluído nenhum símbolo de que não se achou fonte.</p></div>`;
}
