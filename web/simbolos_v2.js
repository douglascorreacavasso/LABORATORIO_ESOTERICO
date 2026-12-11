/* LABORATÓRIO ESOTÉRICO · aba Símbolos, versão 2 (07/12/2026, Claude, pelo retorno do doug).
   Substitui as telas de I Ching, Runas, Cabala, Sigilos e Geometria da versão 1 (simbolos.js continua carregado; as funções de lá
   que não mudaram seguem em uso). Nada aqui indica dezena nem promete efeito. */
'use strict';
const SUBS_SIM2 = [['intencao', 'Desenhar a intenção'], ['sigilos', 'Sigilo de palavras'], ['cabala', 'Cabala'], ['runas', 'Runas'], ['iching', 'I Ching'], ['geometria', 'Formas sagradas']];
if (!SUBS_SIM2.some(([k]) => k === SIM.sub)) SIM.sub = 'intencao';
const baixarSvg = (nome, svg, rot = 'Baixar SVG') => `<a class="btn s peq" download="${nome}" href="data:image/svg+xml;charset=utf-8,${encodeURIComponent(svg)}">${rot}</a>`;

async function renderSimbolos() {
  const el = $('#aba-simbolos');
  if (!SUBS_SIM2.some(([k]) => k === SIM.sub)) SIM.sub = 'intencao';
  el.innerHTML = `<div class="sub-abas" id="subSim">${SUBS_SIM2.map(([k, n]) => `<button class="opc ${SIM.sub === k ? 'on' : ''}" data-s="${k}">${n}</button>`).join('')}</div>
    <p class="aviso">${AVISO_SIM}</p><div id="simCorpo"></div>`;
  $$('#subSim .opc').forEach(b => b.onclick = () => { SIM.sub = b.dataset.s; renderSimbolos(); });
  await ({ intencao: simIntencao, sigilos: simSigilos2, cabala: simCabala2, runas: simRunas2, iching: simIChing2, geometria: simGeometria }[SIM.sub])($('#simCorpo'));
}

/* ---------------------------------------------------------------- escrever a intenção → geometria sagrada pela frequência */
async function simIntencao(el) {
  let cat = { intencoes: [] };
  try { cat = await api('sig2_catalogo'); } catch (e) { }
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Desenhar a intenção pela frequência</h2>
    <p class="sub">Escreva o que você quer. As letras viram um número (a frequência simbólica da frase); esse número escolhe a forma da geometria sagrada, quantas ondas o contorno tem e onde cada palavra entra. No centro fica uma letra que representa a frase inteira.</p>
    <label class="rot">O que você quer</label><input id="miFrase" maxlength="200" value="Eu tenho calma">
    <label class="rot">Intenção (ajuda a achar a palavra principal)</label><select id="miInt"><option value="">descobrir pela frase</option>${cat.intencoes.map(i => `<option value="${i.id}">${esc(i.nome)}</option>`).join('')}</select>
    <label class="rot">Contorno</label><select id="miCont"><option value="onda">onda suave pela frequência</option><option value="circulo">círculo perfeito</option></select>
    <button class="btn grande" id="miBtn">Desenhar</button>
    <p class="aviso">A frequência é um número tirado das letras (A = 1 … Z = 26), não frequência física. A forma de cada número segue a tradição pitagórica da geometria sagrada.</p></div>
    <div class="vidro painel" id="miRes"><p class="vazio">Escreva e desenhe.</p></div></div>`;
  const ger = tentar(async () => {
    const r = await api('sig2_mandala', { dados: { frase: $('#miFrase').value, intencao: $('#miInt').value || null, amplitude: $('#miCont').value === 'circulo' ? 0 : null, tam: 440 } });
    $('#miRes').innerHTML = `<div style="text-align:center">${r.svg}</div>
      <p><b>Forma:</b> ${esc(r.forma)} (${esc(labText(r.sentido))}) · <b>letra do centro:</b> ${esc(r.letra)} · <b>intenção:</b> ${esc(r.intencao)}</p>
      <ol class="sub">${r.explicacao.map(t => `<li>${esc(t)}</li>`).join('')}</ol>
      <table class="tabela"><tr><th>Palavra (anel)</th><th>Soma das letras</th><th>Raiz</th><th>Ondas do anel</th></tr>${r.aneis.map(a => `<tr><td>${esc(a.palavra)}</td><td>${a.soma}</td><td>${a.raiz}</td><td>${a.ondas}</td></tr>`).join('')}</table>
      <div class="linha">${baixarSvg('intencao.svg', r.svg, 'Baixar colorido')}${baixarSvg('intencao_imprimir.svg', r.svg_claro, 'Baixar para imprimir')}</div>`;
  });
  $('#miBtn').onclick = ger; ger();
}

/* ---------------------------------------------------------------- duas ou três palavras sobrepostas e ligadas */
async function simSigilos2(el) {
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Sigilo de palavras sobrepostas</h2>
    <p class="sub">Cada palavra principal vira um monograma (as letras fundidas numa figura só). Com duas ou três palavras, os desenhos ficam sobrepostos no mesmo centro, girados pela geometria da frase, e uma curva liga as pontas mais próximas.</p>
    <label class="rot">Frase</label><input id="ssFrase" maxlength="200" value="amor e paz">
    <label class="rot">Contorno</label><select id="ssForma"><option value="onda">onda suave</option><option value="circulo">círculo perfeito</option></select>
    <button class="btn grande" id="ssBtn">Desenhar</button>
    <p class="sub">Quer os quatro métodos (letras, roda, quadrado planetário e composição integrada), receitas e camadas? Veja <a href="#" id="irSgm">Sigilos e pontos</a>.</p></div>
    <div class="vidro painel" id="ssRes"><p class="vazio">Escreva e desenhe.</p></div></div>`;
  $('#irSgm').onclick = e => { e.preventDefault(); irPara('sigilos'); };
  const ger = tentar(async () => {
    const r = await api('sigilo_sobreposto', { dados: { frase: $('#ssFrase').value, forma: $('#ssForma').value } });
    $('#ssRes').innerHTML = `<div style="text-align:center">${r.svg}</div>
      <p>${r.palavras.map(p => `<span class="chip" style="border-color:${p.cor};color:${p.cor}">${esc(p.palavra)} · ${esc(p.letras)}</span>`).join(' ')}</p>
      <ol class="sub">${r.explicacao.map(t => `<li>${esc(t)}</li>`).join('')}</ol>
      <div class="linha">${baixarSvg('sigilo.svg', r.svg, 'Baixar colorido')}${baixarSvg('sigilo_imprimir.svg', r.svg_claro, 'Baixar para imprimir')}</div>`;
  });
  $('#ssBtn').onclick = ger; ger();
}

/* ---------------------------------------------------------------- Cabala em português */
async function simCabala2(el) {
  const F = await api('cabala_fichas');
  el.innerHTML = `<div class="vidro painel form"><h2>Cabala a partir do português</h2>
    <p class="sub">${LabI18n.t("Escreva em português. O Lab passa para letras hebraicas (tradução quando a palavra está no dicionário pequeno; senão, pelo som), soma a gematria, marca as letras nos caminhos da Árvore da Vida e faz três desenhos com as duas tradições.","Enter Portuguese text. The Lab converts it to Hebrew (dictionary translation when available, otherwise phonetic transliteration), sums gematria, marks the Tree of Life paths and generates three drawings from the two traditions.")}</p>
    <div class="linha"><div style="flex:3;min-width:14rem"><label class="rot">Palavra ou frase</label><input id="cbTxt" maxlength="120" value="amor e paz"></div>
    <div style="flex:1;min-width:11rem"><label class="caixinha rot"><input type="checkbox" id="cbTrad" checked> usar tradução quando houver</label></div></div>
    <button class="btn grande" id="cbBtn">Converter e desenhar</button></div>
    <div id="cbRes"></div>
    <div class="vidro painel"><h2>As 10 sefirot</h2><p class="sub">${LabI18n.t("Correspondências da tradição hermética (Golden Dawn e as tabelas que ela usou). Autores e escolas divergem em vários itens; a coluna \"sombra\" é a face invertida (Qliphoth) que essa tradição lista para cada sefirá.","Correspondences from Hermetic tradition (Golden Dawn and its reference tables). Authors and schools differ on various details; the shadow field lists the inverted aspect (Qliphoth) associated with each sefirah in this tradition.")}</p>
    <div class="cb-fichas">${F.sefirot.map(fichaSefira).join('')}</div></div>
    <details class="vidro painel" open><summary><b>Os 22 caminhos</b></summary><table class="tabela"><tr><th>Caminho</th><th>Letra</th><th>Valor</th><th>Liga</th><th>Tipo</th><th>Astro</th><th>Arcano do tarô</th></tr>${F.caminhos.map(c => `<tr><td>${c.caminho}</td><td style="font-size:1.4rem">${c.letra} <span class="sub">${esc(c.letra_nome)}</span></td><td>${c.valor}</td><td>${esc(c.de)} – ${esc(c.para)}</td><td>${esc(LabCabalaLocale.text(c.tipo))}</td><td>${esc(LabCabalaLocale.text(c.astro))}</td><td>${esc(LabCabalaLocale.text(c.taro))}</td></tr>`).join('')}</table>
    <p class="sub">Atribuição da Golden Dawn. Na escola de Crowley, He (caminho 15) e Tsadi (28) trocam de arcano: O Imperador e A Estrela.</p></details>`;
  const ger = tentar(async () => {
    const r = await api('cabala_pt', { dados: { texto: $('#cbTxt').value, traducao: $('#cbTrad').checked } });
    $('#cbRes').innerHTML = `<div class="vidro painel"><h2 style="direction:rtl;text-align:center;font-size:2.4rem;margin:.2rem 0">${esc(r.hebraico)}</h2>
      <table class="tabela"><tr><th>Palavra</th><th>Hebraico usado</th><th>Como saiu</th><th>Gematria</th></tr>${r.palavras.map(p => `<tr><td>${esc(p.palavra)}</td><td style="font-size:1.5rem;direction:rtl">${esc(p.hebraico)}</td><td>${p.usada === 'tradução' ? `${LabI18n.t("tradução (pelo som seria ","translation (phonetic form would be ")}<span style="direction:rtl">${esc(p.transliteracao)}</span>)` : `${LabI18n.t("pelo som: ","phonetic: ")}${p.passos.map(s => `${esc(s.de)}→${esc(s.para)}`).join(' ')}`}</td><td>${p.gematria}</td></tr>`).join('')}</table>
      <p>${LabI18n.t("Gematria total ","Total gematria ")}<b class="numero" style="font-size:1.4rem">${r.gematria.total}</b>${LabI18n.t(" → reduzido "," → reduced ")}<b>${r.gematria.reduzido}</b>${LabI18n.t(" → sefirá "," → sefirah ")}<b>${esc(r.sefira_numero.nome)}</b> (${esc(LabCabalaLocale.text(r.sefira_numero.pt))})${LabI18n.t(". A sefirá mais tocada pelos caminhos das letras: ",". Sefirah most touched by the letter paths: ")}<b>${esc(r.sefira_centro.nome)}</b>.</p>
      <div class="cx">${r.letras.map(l => `<span class="j"><b style="font-size:1.2rem">${l.letra}</b> ${esc(l.nome)} = ${l.valor}${LabI18n.t(" · caminho "," · path ")}${l.caminho} (${esc(l.liga)}) · ${esc(LabCabalaLocale.text(l.taro))}</span>`).join('')}</div>
      <div class="cb-des"><figure>${LabCabalaLocale.svg(r.svg_arvore)}<figcaption>${LabI18n.t("Árvore da Vida: caminhos das letras em dourado, número = ordem da letra; tracejado = o traço do nome.","Tree of Life: gold letter paths; numbers indicate letter order; dashed line traces the name.")}</figcaption></figure>
      <figure>${LabCabalaLocale.svg(r.svg_rosa)}<figcaption>${LabI18n.t("Rosa de 22 pétalas: mães no centro, duplas no meio, simples fora; o nome traçado de pétala em pétala.","22-petal rose: mothers at the center, doubles in the middle, simples outside; the name traced petal by petal.")}</figcaption></figure>
      <figure>${LabCabalaLocale.svg(r.svg_quadrado)}<figcaption>${LabI18n.t("Quadrado de ","Square of ")}${esc(LabCabalaLocale.text(r.planeta))}${LabI18n.t(": as letras pelos seus valores (",": letters by their values (")}${r.valores_no_quadrado.join(', ')}).</figcaption></figure></div>
      <ol class="sub">${r.explicacao.map(t => `<li>${esc(LabCabalaLocale.text(t))}</li>`).join('')}</ol>
      <div class="linha">${baixarSvg('arvore.svg', LabCabalaLocale.svg(r.svg_arvore), 'Baixar a Árvore')}${baixarSvg('rosa.svg', LabCabalaLocale.svg(r.svg_rosa), 'Baixar a rosa')}${baixarSvg('quadrado.svg', LabCabalaLocale.svg(r.svg_quadrado), 'Baixar o quadrado')}</div>
      <h3>Sefirá do número</h3><div class="cb-fichas">${fichaSefira(r.sefira_numero)}${r.sefira_centro.n !== r.sefira_numero.n ? fichaSefira(r.sefira_centro) : ''}</div>
      <p class="aviso">${esc(LabCabalaLocale.text(r.aviso))}</p></div>`;
  });
  $('#cbBtn').onclick = ger; ger();
}
function fichaSefira(s) {
  const L = [['Número', s.numero], ['Nome divino', s.nome_divino], ['Arcanjo', s.arcanjo], ['Coro de anjos', s.anjos], ['Planeta', s.planeta], ['Dia', s.dia], ['Pedra', s.pedra],
    ['Planta', s.planta], ['Metal', s.metal], ['Cor', s.cor], ['Sombra', s.sombra], ['Caminhos', s.caminhos.join(', ')]];
  return `<div class="cb-ficha"><h3>${s.n}. ${esc(s.nome)} <span class="sub">· ${esc(LabCabalaLocale.text(s.pt))}</span></h3><p><i>${LabI18n.t("Na vida:","In life:")}</i> ${esc(LabCabalaLocale.text(s.vida))}</p>
    <div class="cb-lista">${L.map(([k, v]) => `<div class="cb-lin"><span class="cb-k">${esc(LabCabalaLocale.text(k))}</span><span>${esc(LabCabalaLocale.text(String(v)))}</span></div>`).join('')}</div></div>`;
}

/* ---------------------------------------------------------------- Runas: sigilo e lista */
async function simRunas2(el) {
  const T = (await api('runas_fichas')).runas;
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Sigilo de runas</h2>
    <p class="sub">Escreva até 3 palavras em português. Cada letra vira a runa do seu som. Dois jeitos de montar:</p>
    <label class="rot">Palavras</label><input id="rsTxt" maxlength="80" value="coragem e firmeza">
    <label class="rot">Montagem</label><select id="rsModo"><option value="resumo">Resumo: cada runa uma vez, maior quanto mais aparece, as outras em volta</option><option value="todas">Todas: as runas na ordem, ligadas por uma estrela regular</option></select>
    <button class="btn grande" id="rsBtn">Montar</button>
    <p class="sub">Embaixo de cada runa fica a letra que ela representa: são letras, não rabiscos.</p></div>
    <div class="vidro painel" id="rsRes"><p class="vazio">Escreva e monte.</p></div></div>
    <div class="vidro painel"><h2>As 24 runas (Elder Futhark)</h2><p class="sub">Três famílias (ættir) de 8. Sentidos curtos a partir dos nomes tradicionais.</p>
    <div class="rn-grade">${T.map(r => `<div class="rn-ficha"><div class="rn-svg">${r.svg}</div><div><b>${r.n}. ${esc(r.nome)}</b> <span class="sub">som ${esc(r.som)}${r.letras_pt.length ? ' · letras ' + esc(r.letras_pt.join(', ')) : ''}</span><div>${esc(labText(r.sentido))}</div><div class="sub"><i>${esc(labText(r.reflexao))}</i></div><div class="sub">${esc(labText(r.sombra))}</div><div class="sub">${esc(labText(r.aett_nome))}</div></div></div>`).join('')}</div></div>
    <details class="vidro painel"><summary>Sortear runas</summary><label class="rot">Quantas</label><input id="rnQ" type="number" min="1" max="24" value="3"><button class="btn s" id="rnBtn">Sortear</button><div id="rnRes"></div></details>`;
  const ger = tentar(async () => {
    const r = await api('runas_sigilo', { dados: { texto: $('#rsTxt').value, modo: $('#rsModo').value } });
    $('#rsRes').innerHTML = `<div style="text-align:center">${r.svg}</div><p style="font-size:1.6rem;letter-spacing:.12em;text-align:center">${r.escrita}</p>
      <p class="sub">${esc(r.explicacao)}</p>
      <table class="tabela"><tr><th>Runa</th><th>Letras</th><th>Vezes</th><th>Sentido</th></tr>${r.usadas.map(u => `<tr><td><span style="font-size:1.4rem">${u.simbolo}</span> ${esc(u.runa)}</td><td>${esc(u.letras.join(', '))}</td><td>${u.vezes}</td><td>${esc(labText(u.sentido))}</td></tr>`).join('')}</table>
      <div class="linha">${baixarSvg('runas.svg', r.svg)}</div><p class="aviso">${esc(r.aviso)}</p>`;
  });
  $('#rsBtn').onclick = ger; ger();
  $('#rnBtn').onclick = tentar(async () => { const r = await api('simbolo_runas', { dados: { quantas: +$('#rnQ').value } }); $('#rnRes').innerHTML = `<div class="linha">${r.runas.map(x => `<div class="vidro painel" style="min-width:140px;text-align:center"><div style="font-size:2.6rem">${x.simbolo}</div><b>${esc(x.nome)}</b><div class="sub">${esc(labText(x.sentido))}</div></div>`).join('')}</div>`; });
}

/* ---------------------------------------------------------------- I Ching passo a passo, com treino de chute */
const IC = { valores: [], chutes: [], pergunta: '' };
function moedaSvg(v) { return `<span class="ic-moeda ${v === 3 ? 'cara' : 'coroa'}">${v === 3 ? LabI18n.t('cara<br>3','heads<br>3') : LabI18n.t('coroa<br>2','tails<br>2')}</span>`; }
async function simIChing2(el) {
  IC.valores = []; IC.chutes = [];
  const placar = JSON.parse(localStorage.getItem('lab_iching_placar') || '{"chutes":0,"acertos":0}');
  el.innerHTML = `<div class="vidro painel"><h2>I Ching: o que é e para que serve aqui</h2>
    <p>O I Ching é um livro chinês antigo com <b>64 figuras de 6 linhas</b> (hexagramas). Cada linha é <b>inteira</b> (━━━) ou <b>partida</b> (━ ━). A pessoa pensa numa pergunta, joga três moedas seis vezes e monta a figura <b>de baixo para cima</b>. Depois lê o texto da figura como um espelho para pensar na pergunta.</p>
    <p>No Lab ele é também <b>treino de chute</b>: antes de cada jogada, chute se a linha vai sair inteira ou partida. O acaso acerta metade (50%). O placar mostra se você está acima ou igual ao acaso.</p>
    <p class="sub">Como a linha sai: cara vale 3, coroa vale 2; soma 7 = inteira, 8 = partida. Soma 9 (três caras) = inteira <b>que muda</b>; soma 6 (três coroas) = partida <b>que muda</b>. Linha que muda vira o contrário e forma uma segunda figura: <b>para onde a situação caminha</b>.</p></div>
    <div class="duas"><div class="vidro painel form"><h2>Consulta</h2>
    <label class="rot">1. Sua pergunta (opcional, não é guardada)</label><input id="icPerg" maxlength="160" placeholder="ex.: como lidar com a mudança no trabalho?">
    <label class="rot" id="icPasso">2. Linha 1 de 6: chute antes de jogar</label>
    <div class="linha"><button class="btn s" data-chute="1">Inteira ━━━</button><button class="btn s" data-chute="0">Partida ━ ━</button><button class="btn s" data-chute="">Sem chute</button></div>
    <button class="btn grande" id="icJogar">Jogar as 3 moedas</button>
    <div id="icMoedas" class="ic-moedas"></div>
    <p id="icPlacar" class="sub"></p>
    <button class="btn s" id="icNovo">Recomeçar</button></div>
    <div class="vidro painel"><h2>A figura se formando</h2><div id="icFig"></div></div></div>
    <div id="icRes"></div>
    <details class="vidro painel"><summary>Os 64 hexagramas</summary><div id="icLista"><p class="sub">carregando…</p></div></details>`;
  let chute = null;
  const mostrarPlacar = () => {
    const ses = IC.chutes.filter(c => c.chute !== null), ok = ses.filter(c => c.acertou).length;
    $('#icPlacar').innerHTML = `${LabI18n.t('Nesta consulta:','This consultation:')} <b>${ok}</b> ${LabI18n.t('de','of')} ${ses.length} ${LabI18n.t('chutes (o acaso daria','guesses (expected by chance')} ${num(ses.length / 2, 1)}). ${LabI18n.t('No total:','Overall:')} <b>${placar.acertos}</b> ${LabI18n.t('de','of')} ${placar.chutes} (${placar.chutes ? num(100 * placar.acertos / placar.chutes, 0) : 0}%; ${LabI18n.t('o acaso é','chance is')} 50%).`;
  };
  const desenhar = () => {
    $('#icFig').innerHTML = `<div style="text-align:center">${IC.valores.length ? hexSvg(IC.valores) : '<p class="vazio">Nenhuma linha ainda.</p>'}</div><p class="sub" style="text-align:center">${IC.valores.length} ${LabI18n.t('de 6 linhas (a primeira fica embaixo)','of 6 lines (the first is at the bottom)')}</p>`;
    $('#icPasso').textContent = IC.valores.length < 6 ? LabI18n.t(`2. Linha ${IC.valores.length + 1} de 6: chute antes de jogar`,`2. Line ${IC.valores.length + 1} of 6: guess before tossing`) : LabI18n.t('As 6 linhas estão prontas.','All six lines are ready.');
    $('#icJogar').disabled = IC.valores.length >= 6;
  };
  $$('[data-chute]').forEach(b => b.onclick = () => { chute = b.dataset.chute === '' ? null : b.dataset.chute === '1'; $$('[data-chute]').forEach(x => x.classList.toggle('on', x === b)); });
  $('#icJogar').onclick = tentar(async () => {
    if (IC.valores.length >= 6) return;
    const r = await api('iching_moedas');
    IC.valores.push(r.soma);
    const acertou = chute === null ? null : chute === r.yang;
    IC.chutes.push({ chute, acertou });
    if (chute !== null) { placar.chutes++; if (acertou) placar.acertos++; localStorage.setItem('lab_iching_placar', JSON.stringify(placar)); }
    $('#icMoedas').innerHTML = `${r.moedas.map(moedaSvg).join('')}<p>Soma <b>${r.soma}</b>: linha <b>${esc(r.nome)}</b>.${chute === null ? '' : acertou ? ' <span class="chip ac">acertou o chute</span>' : ' <span class="chip">errou o chute</span>'}</p>`;
    chute = null; $$('[data-chute]').forEach(x => x.classList.remove('on'));
    desenhar(); mostrarPlacar();
    if (IC.valores.length === 6) await fechar();
  });
  const fechar = async () => {
    const r = await api('simbolo_iching', { dados: { valores: IC.valores } });
    const mut = r.linhas_mutaveis;
    $('#icRes').innerHTML = `<div class="vidro painel"><h2>Resultado</h2>${$('#icPerg').value ? `<p data-user-content><i>${LabI18n.t('Pergunta:','Question:')}</i> ${esc($('#icPerg').value)}</p>` : ''}
      <div class="linha" style="align-items:stretch">${fichaHex(r.primario, 'Agora: a situação')}${r.relacionado ? fichaHex(r.relacionado, 'Depois: para onde caminha') : ''}</div>
      <p>${mut.length ? `Linhas que mudam: <b>${mut.join(', ')}</b> (contando de baixo). Elas viram o contrário e formam a segunda figura. Leia a primeira como o momento e a segunda como a tendência.` : 'Nenhuma linha muda: a figura descreve uma situação estável; não há segunda figura.'}</p>
      <p class="aviso">${esc(r.primario.numero ? LabI18n.t('Cada uma das 64 figuras tem a mesma chance (1/64). Os textos são leituras simbólicas curtas escritas para o Lab, não tradução de livro. ','Each of the 64 figures is equally likely (1/64). These are symbolic readings written for the Lab, not translations of a book. ') : '')}${LabI18n.t('Não prevê nada nem indica dezena.','Does not predict the future or recommend numbers.')}</p></div>`;
  };
  $('#icNovo').onclick = () => simIChing2(el);
  desenhar(); mostrarPlacar();
  const H = await api('simbolo_hexagramas');
  $('#icLista').innerHTML = `<table class="tabela"><tr><th>#</th><th>Nome</th><th>Imagem</th><th>Símbolo</th><th>Leitura curta</th></tr>${H.hexagramas.map(h => `<tr><td>${h.numero}</td><td>${esc(h.pinyin)} · ${esc(labText(h.nome))}</td><td>${esc(labText(h.imagem))}</td><td style="font-size:1.3rem">${h.simbolos}</td><td>${esc(labText(h.texto))}</td></tr>`).join('')}</table>`;
}
