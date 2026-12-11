/* LABORATÓRIO ESOTÉRICO · módulos simbólicos (I Ching, runas, cabala, sigilos, geometria sagrada) e painel da ligação com o MCR. Claude, 01/12/2026.
   Tradição simbólica, calculada assim: nenhuma tela indica dezena nem promete nada. */
'use strict';
const SIM = { sub: 'iching', metodo: 'moedas', letras: [], dados: null };
const AVISO_SIM = 'Tradição simbólica e cultural, calculada assim. Não indica dezena, não prevê sorteio e não promete nada.';
const NOME_METODO = { moedas: 'três moedas', varetas: 'varetas de milefólio', manual: 'valores digitados' };
const baixar = (nome, svg) => `<a class="btn s peq" download="${nome}" href="data:image/svg+xml;charset=utf-8,${encodeURIComponent(svg)}">Baixar SVG</a>`;

async function renderSimbolos() {
  const el = $('#aba-simbolos');
  el.innerHTML = `<div class="sub-abas" id="subSim">${[['iching', 'I Ching'], ['runas', 'Runas'], ['cabala', 'Cabala'], ['sigilos', 'Sigilos'], ['geometria', 'Geometria sagrada']].map(([k, n]) => `<button class="opc ${SIM.sub === k ? 'on' : ''}" data-s="${k}">${n}</button>`).join('')}</div>
    <p class="aviso">${AVISO_SIM}</p><div id="simCorpo"></div>`;
  $$('#subSim .opc').forEach(b => b.onclick = () => { SIM.sub = b.dataset.s; renderSimbolos(); });
  await ({ iching: simIChing, runas: simRunas, cabala: simCabala, sigilos: simSigilos, geometria: simGeometria }[SIM.sub])($('#simCorpo'));
}

/* ---------------------------------------------------------------- I Ching */
function linhaSvg(v, y, dest) {
  const yang = v === 7 || v === 9, vel = v === 6 || v === 9, cor = vel ? '#d9c9a0' : '#cfd8e3';
  const corpo = yang ? `<rect x="10" y="${y}" width="120" height="10" rx="2" fill="${cor}"/>` : `<rect x="10" y="${y}" width="50" height="10" rx="2" fill="${cor}"/><rect x="80" y="${y}" width="50" height="10" rx="2" fill="${cor}"/>`;
  return corpo + (vel ? `<text x="145" y="${y + 9}" font-size="13" fill="#d9c9a0">${v === 9 ? '○ yang velho' : '× yin velha'}</text>` : '');
}
function hexSvg(linhas) { // linhas de baixo para cima
  return `<svg viewBox="0 0 270 118" class="hex" width="270" height="118" role="img" aria-label="hexagrama">${linhas.map((v, i) => linhaSvg(v, 100 - i * 19)).join('')}</svg>`;
}
function fichaHex(f, titulo) {
  return `<div class="vidro painel" style="flex:1;min-width:260px"><h3>${esc(LabI18n.t(titulo,({'Agora: a situação':'Now: the situation','Depois: para onde caminha':'Then: the direction of change','Hexagrama relacionado':'Related hexagram'})[titulo]||titulo))}</h3>${hexSvg(f.linhas.map(x => x ? 7 : 8))}<p><b>${f.numero}. ${esc(f.pinyin)}</b> · ${esc(labText(f.nome))}</p><p class="sub">${esc(labText(f.imagem))} (${f.simbolos})</p><p>${esc(labText(f.texto))}</p><p class="sub"><i>${LabI18n.t('Para refletir:','For reflection:')}</i> ${esc(labText(f.pergunta))}</p><p class="sub"><i>${LabI18n.t('Atenção:','Caution:')}</i> ${esc(labText(f.cuidado))}</p><details><summary class="sub">${LabI18n.t('Os dois trigramas','The two trigrams')}</summary><p class="sub">${esc(labText(f.qualidade_cima))}</p><p class="sub">${esc(labText(f.qualidade_baixo))}</p></details></div>`;
}
async function simIChing(el) {
  const H = await api('simbolo_hexagramas');
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>I Ching</h2>
    <p class="sub">Seis linhas de baixo para cima formam um hexagrama (64 possíveis, cada um com chance 1/64). Linhas velhas mudam e formam o hexagrama relacionado.</p>
    <label class="rot">Método</label><select id="icMet"><option value="moedas">Três moedas</option><option value="varetas">Varetas de milefólio</option></select>
    <button class="btn grande" id="icBtn">Consultar</button>
    <details><summary>Digitar as seis linhas</summary><label class="rot">Seis números 6, 7, 8 ou 9, de baixo para cima</label><input id="icMan" placeholder="ex.: 7 8 9 7 7 6"><button class="btn s" id="icManBtn">Mostrar</button></details>
    <p class="aviso">${esc(H.explicacao.moedas)}<br>${esc(H.explicacao.varetas)}<br>${esc(H.explicacao.nota)}</p></div>
    <div id="icRes"><div class="vidro painel"><p class="vazio">Escolha o método e consulte.</p></div></div></div>
    <details class="vidro painel"><summary>Os 64 hexagramas (sequência do Rei Wen)</summary><table class="tabela"><tr><th>#</th><th>Nome</th><th>Imagem</th><th>Símbolo</th><th>Leitura simbólica curta</th></tr>${H.hexagramas.map(h => `<tr><td>${h.numero}</td><td>${esc(h.pinyin)} · ${esc(labText(h.nome))}</td><td>${esc(labText(h.imagem))}</td><td style="font-size:1.3rem">${h.simbolos}</td><td>${esc(labText(h.texto))}<div class="sub">${esc(labText(h.pergunta))}</div><div class="sub">${esc(labText(h.cuidado))}</div></td></tr>`).join('')}</table></details>`;
  const mostrar = r => { $('#icRes').innerHTML = `<p class="sub">Método: ${esc(NOME_METODO[r.metodo] || r.metodo)}. Linhas mutáveis: ${r.linhas_mutaveis.length ? r.linhas_mutaveis.join(', ') : 'nenhuma'}.</p><div class="linha" style="align-items:stretch">${r.primario.linhas ? `<div class="vidro painel" style="flex:1;min-width:260px"><h3>Hexagrama</h3>${hexSvg(r.valores)}<p><b>${r.primario.numero}. ${esc(r.primario.pinyin)}</b> · ${esc(labText(r.primario.nome))}</p><p class="sub">${esc(labText(r.primario.imagem))} (${r.primario.simbolos})</p><p>${esc(labText(r.primario.texto))}</p><p class="sub"><i>${LabI18n.t('Para refletir:','For reflection:')}</i> ${esc(labText(r.primario.pergunta))}</p><p class="sub"><i>${LabI18n.t('Atenção:','Caution:')}</i> ${esc(labText(r.primario.cuidado))}</p><details><summary class="sub">${LabI18n.t('Os dois trigramas','The two trigrams')}</summary><p class="sub">${esc(labText(r.primario.qualidade_cima))}</p><p class="sub">${esc(labText(r.primario.qualidade_baixo))}</p></details></div>` : ''}${r.relacionado ? fichaHex(r.relacionado, 'Hexagrama relacionado') : ''}</div><p class="aviso">${esc(H.explicacao.aviso)} Os textos são leituras simbólicas curtas escritas pelo Claude; não são tradução de livro.</p>`; };
  $('#icBtn').onclick = tentar(async () => mostrar(await api('simbolo_iching', { dados: { metodo: $('#icMet').value } })));
  $('#icManBtn').onclick = tentar(async () => mostrar(await api('simbolo_iching', { dados: { valores: $('#icMan').value.trim().split(/[ ,;]+/).map(Number) } })));
}

/* ---------------------------------------------------------------- Runas */
async function simRunas(el) {
  const todas = (await api('simbolo_runas_tabela')).runas;
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Runas · Elder Futhark</h2>
    <p class="sub">24 runas em três ættir de 8. O sorteio é sem repor, cada runa com chance 1/24. Os sentidos são palavras curtas minhas a partir dos nomes tradicionais.</p>
    <label class="rot">Quantas runas</label><input id="rnQ" type="number" min="1" max="24" value="3"><button class="btn grande" id="rnBtn">Sortear</button>
    <label class="rot">Escrever um texto em runas (transliteração simples)</label><input id="rnTxt" placeholder="ex.: Maria"><button class="btn s" id="rnEsc">Escrever</button><p id="rnSaida" style="font-size:1.8rem;letter-spacing:.15em"></p></div>
    <div id="rnRes"><div class="vidro painel"><p class="vazio">Sorteie para ver as runas.</p></div></div></div>
    <details class="vidro painel"><summary>As 24 runas</summary><table class="tabela"><tr><th>#</th><th>Runa</th><th>Nome</th><th>Som</th><th>Sentido</th><th>Para refletir</th><th>Sombra</th><th>Ætt</th></tr>${todas.map(r => `<tr><td>${r.n}</td><td style="font-size:1.5rem">${r.simbolo}</td><td>${esc(r.nome)}</td><td>${esc(r.som)}</td><td>${esc(labText(r.sentido))}</td><td>${esc(labText(r.reflexao))}</td><td>${esc(labText(r.sombra))}</td><td>${r.aett}</td></tr>`).join('')}</table></details>`;
  $('#rnBtn').onclick = tentar(async () => { const r = await api('simbolo_runas', { dados: { quantas: +$('#rnQ').value } }); $('#rnRes').innerHTML = `<div class="linha" style="align-items:stretch">${r.runas.map(x => `<div class="vidro painel" style="min-width:150px;text-align:center"><div style="font-size:3rem;line-height:1.1">${x.simbolo}</div><b>${esc(x.nome)}</b><div class="sub">${esc(labText(x.sentido))}</div><div class="sub"><i>${esc(labText(x.reflexao))}</i></div><div class="sub">${esc(labText(x.sombra))}</div><div class="sub">${esc(labText(x.aett_nome))}</div></div>`).join('')}</div><p class="aviso">${esc(r.aviso)}</p>`; });
  $('#rnEsc').onclick = tentar(async () => { $('#rnSaida').textContent = (await api('simbolo_runas_escrever', { dados: { texto: $('#rnTxt').value } })).runas; });
}

/* ---------------------------------------------------------------- Cabala: gematria e Árvore da Vida */
async function simCabala(el) {
  const A = await api('simbolo_arvore');
  const ALEF = 'אבגדהוזחטיכלמנסעפצקרשת'.split('');
  const W = 360, H = 560, px = s => s.x * W, py = s => s.y * H;
  const svg = `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="Árvore da Vida"><g stroke="#8fb3d9" stroke-width="1.3" opacity=".75">${A.caminhos.map(c => { const a = A.sefirot[c.de - 1], b = A.sefirot[c.para - 1]; return `<line x1="${px(a)}" y1="${py(a)}" x2="${px(b)}" y2="${py(b)}"/>`; }).join('')}</g>
    ${A.caminhos.map(c => { const a = A.sefirot[c.de - 1], b = A.sefirot[c.para - 1]; return `<text x="${(px(a) + px(b)) / 2}" y="${(py(a) + py(b)) / 2}" fill="#d9c9a0" font-size="15" text-anchor="middle" dominant-baseline="central" style="paint-order:stroke;stroke:#1c2127;stroke-width:4px">${c.letra}</text>`; }).join('')}
    ${A.sefirot.map(s => `<circle cx="${px(s)}" cy="${py(s)}" r="32" fill="#2b3440" stroke="#cfd8e3" stroke-width="1.6"/><text x="${px(s)}" y="${py(s) - 4}" text-anchor="middle" fill="#eef2f6" font-size="10" font-weight="700">${s.nome}</text><text x="${px(s)}" y="${py(s) + 10}" text-anchor="middle" fill="#aeb9c6" font-size="8.5">${s.pt}</text>`).join('')}</svg>`;
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Gematria (letras hebraicas)</h2>
    <p class="sub">Cada letra vale um número; a palavra vale a soma. Toque nas letras ou cole um texto em hebraico.</p>
    <input id="gmTxt" dir="rtl" style="font-size:1.4rem" placeholder="אהבה">
    <div class="linha" style="direction:rtl;margin-top:.4rem">${ALEF.map(l => `<button class="btn s peq" data-l="${l}" style="font-size:1.1rem">${l}</button>`).join('')}<button class="btn s peq" data-l="ם">ם</button><button class="btn s peq" data-l="ן">ן</button><button class="btn s peq" data-l="ץ">ץ</button><button class="btn s peq" data-l="ף">ף</button><button class="btn s peq" data-l="ך">ך</button></div>
    <label class="rot">Método</label><select id="gmMet"><option value="padrao">Padrão (Mispar Hechrachi: 1 a 400; letras finais valem como as normais)</option><option value="gadol">Grande (finais valem 500 a 900)</option><option value="ordinal">Ordinal (posição 1 a 22)</option><option value="reduzido">Reduzido (cada letra a um dígito)</option></select>
    <button class="btn grande" id="gmBtn">Calcular</button><div id="gmRes"></div>
    <p class="aviso">Exemplo conferido à mão: אהבה (amor) = 13 e אחד (um) = 13.</p></div>
    <div class="vidro painel"><h2>Árvore da Vida</h2><p class="sub">10 sefirot e 22 caminhos, uma letra por caminho (atribuição hermética da Golden Dawn; outras escolas numeram diferente).</p><div style="text-align:center">${svg}</div>
    <p class="aviso">${esc(A.aviso)}</p></div></div>`;
  $$('[data-l]').forEach(b => b.onclick = () => { $('#gmTxt').value += b.dataset.l; });
  $('#gmBtn').onclick = tentar(async () => {
    const r = await api('simbolo_gematria', { dados: { texto: $('#gmTxt').value, metodo: $('#gmMet').value } });
    $('#gmRes').innerHTML = `<div class="revelado"><p>Total <b class="numero" style="font-size:1.5rem">${r.total}</b> · reduzido a um dígito <b>${r.reduzido}</b> (${r.n_letras} letras)</p><div class="cx" style="direction:rtl">${r.letras.map(l => `<span class="j">${l.letra} ${esc(l.nome)} = ${l.valor}</span>`).join('')}</div></div>`;
  });
}

/* ---------------------------------------------------------------- Sigilos */
async function simSigilos(el) {
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Sigilo pelo método da letra</h2>
    <p class="sub">Escreva uma frase de intenção. Tiram-se as letras repetidas e as vogais; as que sobram são ligadas, em ordem, sobre uma roda de 26 letras (A no alto, sentido horário). Círculo verde = começo; traço rosado = fim.</p>
    <label class="rot">Frase de intenção</label><input id="sgFrase" maxlength="200" placeholder="ex.: eu tenho calma e foco"><label class="caixinha rot"><input type="checkbox" id="sgVog"> manter as vogais</label>
    <button class="btn grande" id="sgBtn">Gerar sigilo</button>
    <p class="sub">Quer mais métodos (roda, quadrado planetário, ponto riscado), 16 padrões prontos e comparação? Veja a aba <a href="#" id="irSgm">Sigilos e pontos</a>.</p><p class="aviso">Método da letra, atribuído a Austin Osman Spare (The Book of Pleasure, 1913); os passos em circulação são reconstruções. É só um símbolo: não indica dezena nem promete nada.</p></div>
    <div class="vidro painel" id="sgRes"><p class="vazio">Escreva a frase e gere.</p></div></div>`;
  $('#irSgm').onclick = e => { e.preventDefault(); irPara('sigilos'); };
  $('#sgBtn').onclick = tentar(async () => {
    const r = await api('simbolo_sigilo', { dados: { frase: $('#sgFrase').value, manter_vogais: $('#sgVog').checked } });
    $('#sgRes').innerHTML = `<div style="text-align:center">${r.svg}</div><p>Letras da frase: ${r.letras_da_frase} · que ficam: <b>${r.letras_que_ficam.join(' ')}</b></p><p class="sub">${esc(r.metodo)}</p>${baixar('sigilo.svg', r.svg)}`;
  });
}

/* ---------------------------------------------------------------- Geometria sagrada */
async function simGeometria(el) {
  el.innerHTML = `<div class="duas"><div class="vidro painel form"><h2>Geometria sagrada</h2><p class="sub">Desenhos gerados por fórmula (nenhum modelo de terceiros).</p>
    <label class="rot">Forma</label><select id="gmForma"><option value="flor">Flor da vida</option><option value="semente">Semente da vida</option><option value="vesica">Vesica piscis</option><option value="metatron">Cubo de Metatron</option><option value="espiral">Espiral áurea</option></select>
    <label class="rot">Camadas da flor (1 a 3)</label><input id="gmCam" type="number" min="1" max="3" value="2"><button class="btn grande" id="gmGer">Desenhar</button>
    <p class="aviso">Símbolo geométrico: não indica dezena nem promete nada.</p></div><div class="vidro painel" id="gmSaida"><p class="vazio">Escolha a forma e desenhe.</p></div></div>`;
  const ger = tentar(async () => {
    const r = await api('simbolo_geometria', { dados: { forma: $('#gmForma').value, camadas: +$('#gmCam').value } });
    $('#gmSaida').innerHTML = `<div style="text-align:center">${r.svg}</div><p>${r.circulos ? `Círculos: <b>${r.circulos}</b>. ` : ''}${r.linhas ? `Linhas: <b>${r.linhas}</b>. ` : ''}${r.razao_altura_largura ? `Altura da lente ÷ largura = √3 ≈ ${num(r.razao_altura_largura, 3)}. ` : ''}${r.razao ? `Razão áurea ≈ ${num(r.razao, 3)}. ` : ''}</p><p class="sub">${esc(r.regra)}</p>${baixar('geometria.svg', r.svg)}`;
  });
  $('#gmGer').onclick = ger; ger();
}

/* ---------------------------------------------------------------- painel da ligação com o MCR (aparece no Banco de contas) */
function painelMCR(el) {
  el.innerHTML = `<h2>Ligação com o MCR</h2>
    <p class="sub">O Lab não escreve nas pastas do MCR. <b>Exportar</b> gera uma tabela por concurso com os acertos de cada técnica (uma coluna por técnica) em SAIDA\\para_o_MCR. <b>Conferir</b> roda a medida de novo pelo núcleo de acaso do próprio MCR (embaralhando os sorteios) e compara com a conta exata do Lab.</p>
    <div class="linha"><button class="btn" id="mcExp">Exportar para o MCR</button><button class="btn s" id="mcConf">Conferir pelo núcleo do MCR</button></div><div id="mcRes"></div>`;
  $('#mcExp').onclick = tentar(async () => { const r = await api('mcr_exportar'); $('#mcRes').innerHTML = `<div class="revelado"><p>${r.linhas} concursos × ${r.tecnicas} técnicas gravados em <span class="numero">${esc(String(r.pasta).split(/[\x5c/]/).filter(Boolean).pop())}</span>: ${r.arquivos.map(esc).join(', ')}.</p></div>`; });
  $('#mcConf').onclick = tentar(async () => {
    $('#mcConf').disabled = true; $('#mcRes').innerHTML = '<p class="sub">conferindo (alguns minutos, um processo só)…</p>';
    try { const r = await api('mcr_conferir', { dados: { embaralhamentos: 1000 } });
      $('#mcRes').innerHTML = `<div class="revelado ${r.com_diferenca_mcr ? '' : 'mal'}"><p>Núcleo do MCR v${esc(r.nucleo)}, ${r.embaralhamentos} embaralhamentos, ${r.tecnicas} técnicas. Passaram na correção: <b>${r.com_diferenca_mcr}</b> pelo MCR e <b>${r.com_diferenca_lab}</b> pela conta exata do Lab. ${r.mesmo_veredito_em_todas ? 'Os dois métodos contam a mesma história.' : 'Os métodos divergem: olhe as linhas abaixo.'}</p>
      <p class="sub">Correlação dos p: ${num(r.correlacao_dos_p, 2)}; diferença média de p: ${num(r.diferenca_media_de_p, 3)}. Os dois nulos não são idênticos: o exato supõe as 60 dezenas igualmente frequentes; o embaralhamento fixa a frequência que cada dezena de fato teve.</p></div>
      <table class="tabela"><tr><th>Técnica</th><th>Acertos</th><th>Acaso exato</th><th>Média embaralhada</th><th>p exato</th><th>p MCR</th><th>q MCR</th></tr>${r.linhas.slice(0, 12).map(l => `<tr><td>${esc(l.id)}</td><td>${l.acertos}</td><td>${num(l.esperado_lab, 1)}</td><td>${num(l.media_dos_embaralhados, 1)}</td><td>${num(l.p_lab_exato, 3)}</td><td>${num(l.p_mcr, 3)}</td><td>${num(l.q_mcr, 3)}</td></tr>`).join('')}</table><p class="sub">As 12 técnicas com menor p.</p>`;
    } finally { $('#mcConf').disabled = false; }
  });
}


/* ---------------------------------------------------------------- numerologia completa do ASTRAL (no Banco de contas) */
function painelNumerologia(el) {
  el.innerHTML = `<h2>Numerologia completa (pelo ASTRAL)</h2>
    <p class="sub">${LabI18n.t("Usa o motor do ASTRAL quando disponível, ou o motor pitagórico local (tira acento, Ç conta como C, partículas opcionais, Y é consoante, números mestres 11, 22 e 33), com a conta à vista.","Uses the ASTRAL engine when available, or the local Pythagorean engine (ignores accents, Ç counts as C, optional particles, Y is a consonant, master numbers 11, 22 and 33), with visible calculations.")} ${LabI18n.t("Tradição simbólica: ","Symbolic tradition: ")}<b>não indica dezena</b>. ${LabI18n.t("A data de nascimento ","The birth date ")}<b>${LabI18n.t("não é guardada","is not stored")}</b>.</p>
    <div class="linha"><div style="flex:2;min-width:14rem"><label class="rot">Nome completo de registro</label><input id="nmNome" maxlength="200"></div>
    <div style="flex:1;min-width:10rem"><label class="rot">Nascimento</label><input id="nmNasc" type="date"></div>
    <div style="flex:1;min-width:10rem"><label class="rot">Para o dia (opcional)</label><input id="nmHoje" type="date"></div></div>
    <label class="caixinha rot"><input type="checkbox" id="nmPart" checked> contar as partículas (da, de, do, dos, das, e)</label>
    <div class="linha"><button class="btn" id="nmCalc">Calcular a numerologia</button><button class="btn s" id="nmMedir">Medir ano, mês e dia pessoais contra o acaso</button></div><div id="nmRes"></div><div id="nmMed"></div>`;
  const campo = (t, o) => `<tr><td>${esc(LabContasLocale.text(t))}</td><td class="numero"><b>${o.valor}</b></td><td>${esc(o.conta)}${o.tema ? ` <span class="chip">${esc(o.tema)}</span>` : ''}</td></tr>`;
  $('#nmCalc').onclick = tentar(async () => {
    const r = await api('contas_numerologia', { dados: { nome: $('#nmNome').value, nascimento: $('#nmNasc').value, hoje: $('#nmHoje').value, particulas: $('#nmPart').checked } });
    $('#nmRes').innerHTML = `<p class="aviso">${esc(LabContasLocale.text(r.regra))}</p>
      <table class="tabela"><tr><th>Palavra</th><th>Letras e valores</th><th>Soma</th></tr>${r.palavras.map(p => `<tr><td>${esc(p.palavra)}</td><td class="numero">${p.letras.map(([c, v]) => c + '=' + v).join(' ')}</td><td>${p.soma}</td></tr>`).join('')}</table>
      <p>${LabI18n.t("Soma total do nome: ","Total name sum: ")}<b class="numero">${r.total}</b></p>
      <table class="tabela"><tr><th>Conta</th><th>Valor</th><th>Como saiu</th></tr>${campo('Caminho de vida', r.caminho_de_vida)}${campo('Expressão', r.expressao)}${campo('Alma (vogais)', r.alma)}${campo('Personalidade (consoantes)', r.personalidade)}${campo('Ano pessoal', r.ano_pessoal)}${campo('Mês pessoal', r.mes_pessoal)}${campo('Dia pessoal', r.dia_pessoal)}</table>
      <p class="aviso">Tradição simbólica, calculada assim. Não indica dezena, não prevê sorteio e não promete nada.</p>`;
  });
  $('#nmMedir').onclick = tentar(async () => {
    $('#nmMed').innerHTML = '<p class="sub">medindo…</p>';
    const r = await api('contas_medir_pessoal', { dados: { nascimento: $('#nmNasc').value } });
    $('#nmMed').innerHTML = `<h3>Medida contra o acaso</h3><div class="revelado ${r.com_diferenca ? '' : 'mal'}"><p><b>${r.com_diferenca}</b> de ${r.tecnicas_medidas}${LabI18n.t(" técnicas passaram na correção, em "," techniques passed the adjustment, in ")}${r.concursos_medidos}${LabI18n.t(" concursos. "," draws. ")}${r.com_diferenca ? LabI18n.t('Confirme em dados novos antes de acreditar.','Confirm with new data.') : LabI18n.t('Igual ao acaso, como o esperado.','Compatible with chance, as expected.')}</p><p class="sub">${esc(LabContasLocale.text(r.aviso))}</p></div>
      <table class="tabela"><tr><th>Técnica</th><th>Jogos</th><th>Acertos</th><th>Acaso daria</th><th>p</th><th>p ajustado</th><th>Leitura</th></tr>${r.linhas.map(l => `<tr><td>${esc(LabContasLocale.text(l.nome))}</td><td>${l.n}</td><td>${l.acertos}</td><td>${num(l.esperado, 1)}</td><td>${num(l.p, 3)}</td><td>${num(l.p_ajustado, 3)}</td><td>${l.veredito === 'igual ao acaso' ? '<span class="chip">'+esc(LabContasLocale.text('igual ao acaso'))+'</span>' : '<span class="chip ac">' + esc(LabContasLocale.text(l.veredito)) + '</span>'}</td></tr>`).join('')}</table>`;
  });
}
