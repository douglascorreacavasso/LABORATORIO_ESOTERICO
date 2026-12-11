/* LABORATÓRIO ESOTÉRICO · Mesa de pêndulo e gráficos de radiestesia (Claude, 06/12/2026).
   Prática tradicional tratada como tradição. O "teste cego" tranca o alvo antes do palpite e compara o placar com o acaso exato (1 sobre o nº de posições).
   O alvo de uma tentativa nunca chega à tela antes de o palpite ser selado. */
'use strict';
const pnL=window.LabPendulumLocale, pnT=LabI18n.t;
const pnNome=g=>pnL.field(g,'nome');
const pnAviso=x=>pnT(x,pnL.warning);

const PNM = { sub: 'graficos', cat: null, sel: 'sim_nao', claro: false, sessao: null, t0: Date.now(), comp: null, formTeste: { grafico: 'sim_nao', instrumento: 'pendulo', tamanho: 20, hipotese: '' } };
const PN_SUBS = [['graficos', 'Gráficos'], ['montar', 'Montar o meu'], ['teste', 'Teste cego'], ['comparar', 'Qual é melhor?'], ['resultados', 'Resultados'], ['sobre', 'Sobre e fontes']];

async function renderPendulo() {
  const el = $('#aba-pendulo');
  PNM.cat = await api('pen_catalogo');
  el.innerHTML = `<div class="sub-abas" id="subPnm">${PN_SUBS.map(([k, n]) => `<button class="opc ${PNM.sub === k ? 'on' : ''}" data-s="${k}">${n}</button>`).join('')}</div>
    <p class="aviso">${esc(pnAviso(PNM.cat.aviso))}</p><div id="pnmCorpo"></div>`;
  $$('#subPnm .opc').forEach(b => b.onclick = () => { PNM.sub = b.dataset.s; renderPendulo(); });
  await ({ graficos: pnmGraficos, montar: pnmMontar, teste: pnmTeste, comparar: pnmComparar, resultados: pnmResultados, sobre: pnmSobre }[PNM.sub])($('#pnmCorpo'));
}
const pnTodos = () => PNM.cat.graficos.concat(PNM.cat.proprios || []);
const pnBaixar = (nome, svg) => { const a = document.createElement('a'); a.download = nome; a.href = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); document.body.appendChild(a); a.click(); a.remove(); };

/* ------------------------------------------------------------ Gráficos */
async function pnmGraficos(el) {
  const C = PNM.cat, grupos = C.grupos.concat((C.proprios || []).length ? ['Meus gráficos'] : []);
  el.innerHTML = `<div class="duas"><div class="vidro painel"><h2>${pnTodos().length} ${pnT('gráficos prontos','ready-made charts')}</h2>
    <p class="sub">Escolha um para ver, baixar ou imprimir. “Posições” é quantas respostas o gráfico admite; o acaso é a chance de acertar chutando.</p>
    ${grupos.map(g => `<h3>${esc(pnL.group(g))}</h3><div class="linha" style="flex-wrap:wrap">${pnTodos().filter(x => x.grupo === g).map(x => `<button class="opc ${x.id === PNM.sel ? 'on' : ''}" data-g="${esc(x.id)}" ${pnL.builtin(x)?'':'data-user-content'}>${esc(pnNome(x))}</button>`).join('')}</div>`).join('')}</div>
    <div class="vidro painel" id="pnmVer"><p class="vazio">carregando…</p></div></div>`;
  $$('[data-g]').forEach(b => b.onclick = () => { PNM.sel = b.dataset.g; pnmGraficos(el); });
  const r = await api('pen_grafico', { dados: { id: PNM.sel, largura: 520, claro: PNM.claro } });
  const g = r.grafico, i = r.info;
  $('#pnmVer').innerHTML = `<h2>${esc(pnNome(g))}</h2><div class="pn-desenho ${(i.regioes || i.aneis > 1) ? 'grande' : ''}">${pnL.svg(r.grafico,r.svg)}</div>
    <p><span class="chip ac">${i.posicoes} ${pnT('posições','positions')}</span><span class="chip ac">${pnT('acaso','chance')} ${pct(i.acaso)}</span><span class="chip ac">${num(i.bits, 2)} bits</span><span class="chip ac">${pnT('setor de','sector of')} ${i.abertura_graus==null?'—':num(i.abertura_graus, 0)}°</span><span class="chip ac">${pnT('leitura','readability')} ${esc(pnT(i.leitura,({'boa':'good','média':'medium','difícil de ler (setores estreitos)':'hard to read (narrow sectors)'})[i.leitura]||i.leitura))}</span></p>
    <p><b>${pnT("Para quê:","Purpose:")}</b> ${esc(pnL.field(g,'para_que'))}</p><p><b>${pnT("Como usar:","How to use:")}</b> ${esc(pnL.field(g,'como_usar'))}</p>${g.nota ? `<p class="sub">${esc(pnL.field(g,'nota'))}</p>` : ''}
    <p class="sub">${pnT("Para o placar mostrar o dobro do acaso no teste cego (80% de poder): cerca de","To detect twice the chance rate in a blind test (80% power): approximately")} <b>${i.tentativas_dobro || '—'}</b>${pnT(" tentativas. Para mostrar 10 pontos percentuais acima do acaso: cerca de"," attempts. To detect ten percentage points above chance: approximately")} <b>${i.tentativas_10_pontos || '—'}</b>.</p>
    <p class="sub">${pnT('Fonte:','Source:')} ${esc(pnL.field(g,'fonte'))} · ${pnT('confiança na fonte:','source confidence:')} <b>${esc(pnL.confidence(g.confianca))}</b>.</p>
    <div class="linha"><label class="caixinha"><input type="checkbox" id="pnmClaro" ${PNM.claro ? 'checked' : ''}> versão para imprimir (fundo claro)</label>
      <button class="btn s peq" id="pnmBaixa">Baixar SVG</button><button class="btn s peq" id="pnmImp">Imprimir</button><button class="btn s peq" id="pnmTestar">Testar este gráfico (cego)</button></div>`;
  $('#pnmClaro').onchange = e => { PNM.claro = e.target.checked; pnmGraficos(el); };
  $('#pnmBaixa').onclick = () => pnBaixar(g.id + (PNM.claro ? '_imprimir' : '') + '.svg', pnL.svg(g,r.svg));
  $('#pnmImp').onclick = tentar(async () => {
    const x = await api('pen_grafico', { dados: { id: g.id, largura: 900, claro: true } });
    const w = window.open('', '_blank'); if (!w) { toast('O navegador bloqueou a janela de impressão.', true); return; }
    w.document.write(`<title>${esc(pnNome(g))}</title><body style="margin:0;background:#fff">${pnL.svg(g,x.svg)}`); w.document.close(); setTimeout(()=>w.print(),300);
  });
  $('#pnmTestar').onclick = () => { PNM.formTeste.grafico = g.id; PNM.sub = 'teste'; renderPendulo(); };
}

/* ------------------------------------------------------------ Montar o meu */
async function pnmMontar(el) {
  const P = PNM.cat.proprios || [];
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Montar o meu gráfico</h2>
    <p class="sub">De 2 a 120 palavras, sem repetir (até 24 letras cada). Leque é meia-lua; rosa é círculo inteiro. Acima de 32 palavras o desenho usa anéis. Para agrupar por regiões, escreva uma região por linha no formato <b>Região: item, item, item</b>.</p>
    <label class="rot" for="pmNome">Nome</label><input id="pmNome" maxlength="60" placeholder="ex.: Minhas prioridades">
    <label class="rot" for="pmForma">Forma</label><select id="pmForma"><option value="leque">Leque (meia-lua)</option><option value="rosa">Rosa (círculo inteiro)</option></select>
    <label class="caixinha"><input type="checkbox" id="pmFoto"> quadrado 3x4 no centro (foto do consulente)</label>
    <label class="rot" for="pmRot">Palavras (vírgula ou uma por linha) <span id="pmCont" class="sub"></span></label><textarea id="pmRot" rows="9" placeholder="ex.: casa, trabalho, estudo, descanso&#10;ou por regiões:&#10;Cabeça: enxaqueca, sinusite&#10;Tórax: coração, pulmão"></textarea>
    <div class="linha"><button class="btn s peq" id="pmExLista">Exemplo: lista longa</button><button class="btn s peq" id="pmExReg">Exemplo: por regiões</button></div>
    <button class="btn grande" id="pmPrev">Ver o desenho</button><button class="btn" id="pmSalvar">Guardar</button></div>
    <div class="vidro painel"><div id="pmDes"><p class="vazio">O desenho aparece aqui.</p></div>
      ${P.length ? '<h3>Meus gráficos</h3>' + P.map(g => `<div class="linha entre"><span data-user-content>${esc(pnNome(g))} · ${g.rotulos.length} ${pnT('posições','positions')}</span><button class="btn s peq" data-arq="${g.id}">Arquivar</button></div>`).join('') : ''}</div></div>`;
  const pedido = () => ({ nome: $('#pmNome').value, forma: $('#pmForma').value, rotulos: $('#pmRot').value, foto: $('#pmFoto').checked });
  const conta = () => { const t = $('#pmRot').value, reg = t.split('\n').filter(l => l.includes(':')).length >= 2; const n = (reg ? t.split('\n').map(l => l.includes(':') ? l.split(':')[1] : '').join(',') : t).split(/[,;\n]/).filter(x => x.trim()).length; $('#pmCont').textContent = n ? '· ' + n + ' palavras' + (reg ? ' em regiões' : '') : ''; };
  $('#pmRot').oninput = conta;
  $('#pmExLista').onclick = () => { $('#pmRot').value = Array.from({ length: 60 }, (_, i) => 'palavra ' + (i + 1)).join(', '); $('#pmNome').value = 'Lista longa'; conta(); };
  $('#pmExReg').onclick = () => { $('#pmRot').value = 'Cabeça: enxaqueca, sinusite, visão\nTórax: coração, pulmão\nAbdômen: estômago, fígado, intestino\nPernas: joelho, tornozelo, pé'; $('#pmNome').value = 'Corpo (exemplo)'; $('#pmFoto').checked = true; conta(); };
  $('#pmPrev').onclick = tentar(async () => {
    const r = await api('pen_previa', { dados: pedido() });
    $('#pmDes').innerHTML = r.svg;
  });
  $('#pmSalvar').onclick = tentar(async () => { await api('pen_proprio_salvar', { dados: pedido() }); toast('Gráfico guardado.'); renderPendulo(); });
  $$('[data-arq]').forEach(b => b.onclick = tentar(async () => { await api('pen_proprio_arquivar', { id: b.dataset.arq }); renderPendulo(); }));
}

/* ------------------------------------------------------------ Teste cego */
async function pnmTeste(el) {
  PNM.sessao = (await api('pen_ver')).sessao;
  const s = PNM.sessao;
  if (!s || s.estado !== 'aberta') return pnmTesteNovo(el, s);
  const a = s.atual;
  const r = await api('pen_grafico', { dados: { id: s.grafico.id, largura: 460, claro: false } });
  const ult = s.ultima ? `<p class="${s.ultima.acertou ? '' : 'sub'}">${pnT('Tentativa','Attempt')} ${s.ultima.n}: ${pnT('o alvo era','the target was')} <b>${esc(pnL.label(s.grafico,s.grafico.rotulos[s.ultima.alvo]))}</b>, ${pnT('você marcou','you selected')} <b>${esc(pnL.label(s.grafico,s.grafico.rotulos[s.ultima.palpite]))}</b> (${s.ultima.acertou ? pnT('acertou','hit') : pnT('errou','miss')}).</p>` : '';
  PNM.t0 = Date.now();
  el.innerHTML = `<div class="duas"><div class="vidro painel"><h2>${pnT('Tentativa','Attempt')} ${a.n} ${pnT('de','of')} ${s.tamanho}</h2>
    <p class="sub">${esc(pnNome(s.grafico))} · ${esc(labText(s.instrumento_nome))} · ${pnT("o programa já sorteou e trancou a posição certa. Selo desta tentativa:","the program has drawn and sealed the target position. Attempt seal:")} <b class="numero">${esc(a.impressao)}</b>${pnT(". Ela só é mostrada depois do seu palpite.",". It is revealed only after your guess.")}</p>
    <div class="pn-desenho ${(r.info.regioes || r.info.aneis > 1) ? 'grande' : ''}">${pnL.svg(r.grafico,r.svg)}</div></div>
    <div class="vidro painel form"><h2>Seu palpite</h2>
    <p class="sub">Use o instrumento sem nenhuma pista (o alvo não está em lugar nenhum da tela) e marque a posição que ele indicou.</p>
    <div class="pn-botoes">${s.grafico.rotulos.map((x, i) => `<button class="opc" data-p="${i}">${esc(pnL.label(s.grafico,x))}</button>`).join('')}</div>
    <label class="rot" for="pnConf">Confiança (1 a 5, opcional)</label><select id="pnConf"><option value="">não informar</option>${[1, 2, 3, 4, 5].map(n => `<option>${n}</option>`).join('')}</select>
    <button class="btn grande" id="pnSelar" disabled>Selar o palpite</button>
    ${ult}<p class="numero">${pnT("Até aqui:","So far:")} <b>${s.acertos}</b>${pnT(" acertos em "," hits in ")}${s.feitas}${pnT("; o acaso daria cerca de ","; chance would give approximately ")}<b>${num(s.esperado_ate_aqui)}</b>.</p>
    <button class="btn s peq" id="pnFechar">Parar e fechar como incompleto</button></div></div>`;
  let pal = null;
  $$('[data-p]').forEach(b => b.onclick = () => { pal = +b.dataset.p; $$('[data-p]').forEach(x => x.classList.toggle('on', x === b)); $('#pnSelar').disabled = false; });
  $('#pnSelar').onclick = tentar(async () => {
    const conf = $('#pnConf').value;
    const r2 = await api('pen_selar', { dados: { n: a.n, palpite: pal, confianca: conf ? +conf : null, tempo_s: (Date.now() - PNM.t0) / 1000 } });
    PNM.sessao = r2.sessao;
    if (r2.sessao.estado === 'completa') { PNM.fim = r2.tentativa; PNM.sub = 'resultados'; PNM.recemFechado = true; }
    renderPendulo();
  });
  $('#pnFechar').onclick = tentar(async () => { await api('pen_fechar'); toast('Teste fechado como incompleto.'); PNM.sub = 'resultados'; renderPendulo(); });
}
function pnmTesteNovo(el, ultimo) {
  const F = PNM.formTeste, C = PNM.cat;
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Teste cego</h2>
    <p class="sub">O programa sorteia uma posição do gráfico, tranca e mostra só um selo (impressão digital). Você usa o instrumento sem pista e escolhe uma posição. Só depois do palpite selado o alvo aparece. No fim, o placar é comparado com o que o acaso daria.</p>
    <label class="rot" for="ptGraf">Gráfico</label><select id="ptGraf">${pnTodos().map(g => `<option value="${esc(g.id)}" ${pnL.builtin(g)?'':'data-user-content'} ${g.id === F.grafico ? 'selected' : ''}>${esc(pnNome(g))} (${g.rotulos.length ? g.rotulos.length : '?'} ${pnT('posições','positions')})</option>`).join('')}</select>
    <label class="rot" for="ptInst">Instrumento</label><select id="ptInst">${Object.entries(C.instrumentos).map(([k, n]) => `<option value="${k}" ${k === F.instrumento ? 'selected' : ''}>${esc(labText(n))}</option>`).join('')}</select>
    <label class="rot" for="ptTam">Tentativas (5 a 100)</label><input id="ptTam" type="number" min="5" max="100" value="${F.tamanho}">
    <label class="rot" for="ptHip">Hipótese (opcional, escreva antes)</label><input id="ptHip" maxlength="300" value="${esc(F.hipotese)}">
    <button class="btn grande" id="ptIniciar">Começar o teste</button>
    <p class="aviso">Poucas tentativas não provam nada: com 20 tentativas num gráfico de 3 posições, o acaso sozinho vai de cerca de 3 a 11 acertos.</p></div>
    <div class="vidro painel" id="ptInfo"></div></div>`;
  const info = () => {
    const g = pnTodos().find(x => x.id === $('#ptGraf').value); if (!g) return;
    const i = g.info || {}; $('#ptInfo').innerHTML = `<h2>${esc(pnNome(g))}</h2><p class="numero">${pnT("Acaso:","Chance:")} <b>${i.acaso ? pct(i.acaso) : '—'}</b>${pnT(" por tentativa. Para o placar mostrar o dobro do acaso: cerca de "," per attempt. To detect twice chance: approximately ")}<b>${i.tentativas_dobro || '—'}</b>${pnT(' tentativas.',' attempts.')}</p><p class="sub">${esc(pnL.field(g,'como_usar'))}</p>`;
  };
  $('#ptGraf').onchange = e => { F.grafico = e.target.value; info(); }; info();
  $('#ptInst').onchange = e => F.instrumento = e.target.value;
  $('#ptTam').oninput = e => F.tamanho = +e.target.value; $('#ptHip').oninput = e => F.hipotese = e.target.value;
  $('#ptIniciar').onclick = tentar(async () => { await api('pen_iniciar', { dados: { grafico: F.grafico, instrumento: F.instrumento, tamanho: F.tamanho, hipotese: F.hipotese } }); renderPendulo(); });
}

/* ------------------------------------------------------------ Comparativo */
async function pnmComparar(el) {
  el.innerHTML = '<div class="vidro painel"><p class="vazio">medindo…</p></div>';
  if (!PNM.comp) PNM.comp = await api('pen_comparar');
  const C = PNM.comp, nome = id => pnNome(pnTodos().find(x => x.id === id) || { nome: id });
  el.innerHTML = `<div class="vidro painel"><h2>Qual gráfico é melhor?</h2><p class="sub">${esc(pnT(C.leitura,'Each chart is compared by number of positions, chance probability (1/N), information in bits, sector width, and two sample-size estimates with 80% power: twice chance or ten percentage points above chance. These measures rank charts differently. Choose the reference effect before testing; there is no universally best chart.'))}</p>
    <p><span class="chip ac">mais informação por resposta: <b>${C.mais_bits.map(nome).map(esc).join(', ')}</b></span><span class="chip ac">detecta efeito com menos tentativas: <b>${C.menos_tentativas.map(nome).map(esc).join(', ')}</b></span></p>
    <div class="rolagem"><table class="tabela"><thead><tr><th>Gráfico</th><th>Forma</th><th>Posições</th><th>Acaso</th><th>Bits</th><th>Setor</th><th>Leitura</th><th>Tentativas p/ o dobro do acaso</th><th>Tentativas p/ +10 pontos</th><th>Confiança da fonte</th></tr></thead><tbody>
    ${C.graficos.map(x => `<tr><td>${esc(pnNome(x))}</td><td>${esc(labText(x.forma))}</td><td class="numero">${x.posicoes}</td><td class="numero">${pct(x.acaso)}</td><td class="numero">${num(x.bits, 2)}</td><td class="numero">${num(x.abertura_graus, 0)}°</td><td>${esc(pnT(x.leitura,({'boa':'good','média':'medium','difícil de ler (setores estreitos)':'hard to read (narrow sectors)'})[x.leitura]||labText(x.leitura)))}</td><td class="numero">${x.tentativas_dobro || '—'}</td><td class="numero">${x.tentativas_10_pontos || '—'}</td><td>${esc(pnL.confidence(x.confianca))}</td></tr>`).join('')}</tbody></table></div>
    <p class="sub">Isto compara o que se pode contar: quantas respostas, quanta informação, quão largos são os setores, quantas tentativas um teste honesto precisaria. Não compara “qual funciona”, porque nenhum teste controlado mostrou efeito do pêndulo além do acaso.</p></div>`;
}

/* ------------------------------------------------------------ Resultados */
async function pnmResultados(el) {
  const [H, P] = await Promise.all([api('pen_historico'), api('pen_precisao')]);
  const ult = PNM.recemFechado && H.sessoes[0] ? H.sessoes[0] : null; PNM.recemFechado = false;
  el.innerHTML = `${ult ? `<div class="vidro painel"><h2>Teste terminado</h2><p>${esc(pnNome(ult.grafico))}: <b>${esc(labText(ult.frase))}</b></p><p class="sub">${pnT("Acaso daria cerca de ","Expected by chance: approximately ")}${num(ult.esperado)}${pnT("; faixa de quem só chuta, 95%: ","; 95% chance range: ")}${ult.faixa95[0]} a ${ult.faixa95[1]}${pnT(". Chance de acertar ao menos isso só por sorte: ",". Probability of at least this many hits by chance: ")}${pct(ult.p_valor, 1)}.</p></div>` : ''}
    <div class="vidro painel"><h2>Acumulado por gráfico e instrumento</h2>${P.series.length ? `<div class="rolagem"><table class="tabela"><thead><tr><th>Gráfico</th><th>Instrumento</th><th>Blocos</th><th>Tentativas</th><th>Acertos</th><th>Acaso daria</th><th>Faixa de 95%</th><th>Leitura</th></tr></thead><tbody>
      ${P.series.map(x => `<tr><td>${esc(pnNome({id:x.grafico_id,nome:x.grafico}))}</td><td>${esc(labText(x.instrumento))}</td><td class="numero">${x.blocos}</td><td class="numero">${x.n}</td><td class="numero">${x.acertos}</td><td class="numero">${num(x.esperado)}</td><td class="numero">${x.faixa95[0]} a ${x.faixa95[1]}</td><td>${esc(pnT(x.leitura,({'boa':'good','média':'medium','difícil de ler (setores estreitos)':'hard to read (narrow sectors)'})[x.leitura]||labText(x.leitura)))}</td></tr>`).join('')}</tbody></table></div>` : '<p class="vazio">Ainda não há testes fechados.</p>'}</div>
    <div class="vidro painel"><h2>Testes feitos</h2>${H.sessoes.length ? `<table class="tabela"><thead><tr><th>Data</th><th>Gráfico</th><th>Instrumento</th><th>Placar</th><th>Leitura</th></tr></thead><tbody>
      ${H.sessoes.map(x => `<tr><td>${esc(x.criado.slice(0, 16).replace('T', ' '))}</td><td>${esc(pnNome(x.grafico))}</td><td>${esc(labText(x.instrumento_nome))}</td><td class="numero">${x.acertos}/${x.feitas}${x.estado === 'incompleta' ? pnT(' (incompleto)',' (incomplete)') : ''}</td><td>${esc(labText(x.frase))}</td></tr>`).join('')}</tbody></table>` : '<p class="vazio">Nenhum teste ainda.</p>'}</div>`;
}

/* ------------------------------------------------------------ Sobre */
function pnmSobre(el) {
  const C = PNM.cat;
  el.innerHTML = `<div class="vidro painel"><h2>Sobre o pêndulo e a honestidade do teste</h2>
    <p>${esc(pnAviso(C.aviso))}</p>
    <p class="sub">Movimentos pequenos e inconscientes da mão (efeito ideomotor) movem o pêndulo na direção do que a pessoa espera ou pensa; isso já foi mostrado em experimentos, e em testes controlados de radiestesia o resultado ficou no nível do acaso. Por isso o “teste cego” da mesa tranca o alvo antes e compara o placar com o acaso exato: se for acaso, o programa diz que é acaso.</p>
    <h3>Como um gráfico é construído (a lógica)</h3>
    <ol class="sub"><li><b>Escolhe-se o conjunto de respostas</b> que a pergunta admite (sim/não, números, letras, horas…), na ordem natural do conjunto.</li>
    <li><b>Divide-se o semicírculo (leque) ou o círculo (rosa) em partes iguais</b>: cada posição ocupa 180°/N (leque) ou 360°/N (rosa). Com 26 letras num leque cada setor tem cerca de 7°; abaixo de uns 10° fica difícil de apontar, e é por isso que o programa avisa “setores estreitos”.</li>
    <li><b>Põe-se o ponto de partida no centro</b> (onde o pêndulo fica pendurado, na base do leque) e os rótulos na borda, legíveis do lado de quem consulta.</li>
    <li><b>Cores</b>: nos gráficos tradicionais as cores marcam grupos (arco-íris, elementos, chakras). Aqui elas são só pastel, para não cansar a vista.</li></ol>
    <p class="sub">Praticantes também citam regras como tamanho mínimo (15 × 15 cm) e alinhamento norte-sul. São alegações da prática, sem teste independente que as sustente; ficam registradas como tradição. Não se achou fonte detalhada sobre a construção original dos gráficos de Chaumery e Bélizal, por isso o programa só reproduz a divisão em setores iguais e diz de onde veio cada rótulo.</p>
    <h3>Os gráficos e suas fontes</h3><ul class="sub">${pnTodos().map(g => `<li><b>${esc(pnNome(g))}</b> (${esc(pnL.group(g.grupo))}): ${esc(pnL.field(g,'fonte'))}. ${pnT('Confiança:','Confidence:')} ${esc(pnL.confidence(g.confianca))}.</li>`).join('')}</ul>
    <p class="sub">Os gráficos de Bovis trazem números tomados de divulgação sem verificação independente; ficam marcados com confiança baixa.</p></div>`;
}
