/* LABORATÓRIO ESOTÉRICO · Sigilos, motor 2.0 (Claude, 07/12/2026; especificação do GPT trazida pelo doug + feedback do doug).
   Quatro colunas: letras condensadas, roda de letras, quadrado planetário e composição integrada (que reutiliza a geometria das três).
   Cada coluna tem "Ver receita", "Ver camadas", animação da construção e download colorido ou monocromático. Estudo de composição; não promete efeito. */
'use strict';
const sgText=window.LabSigilLocale.translate, sgT=LabI18n.t;
const SG2 = { cat: null, res: null, form: { finalidade: 'calma', frase: '', modo: 'semantico', complexidade: 'moderado', receita: '', molde: '', planeta: '', contorno: '',
  nucleo: 'auto', geometria: 'intencao', variacoes: 10, padrao_roda: '', qp: 'QP-02', tirar_vogais: true, fusao: true, auxiliares: true, mono: false,
  motores: ['letras_condensadas', 'roda_letras', 'quadrado_planetario'] } };
const SG2_COLS = [['letras_condensadas', '01 · Letras condensadas', 'Um monograma por palavra; traços compatíveis fundidos (haste, curva ou diagonal compartilhada).'],
  ['roda_de_letras', '02 · Roda de letras', 'Um percurso por palavra na roda de 26 letras, ligados pela conexão de menor custo.'],
  ['quadrado_planetario', '03 · Quadrado planetário', 'Percurso de cada palavra nas casas do quadrado de Agrippa; a matriz original não muda.'],
  ['composicao_integrada', '04 · Composição integrada', 'Contorno, eixos, geometria sagrada, núcleo, módulos dos três motores, conexões e terminações.']];
const SG2_PAPEL = { estado: 'núcleo', acao: 'ação', qualificador: 'qualificador', complemento: 'complemento', ligacao: 'ligação' };

function sg2Sel(id, rot, opcoes, valor) {
  return `<div><label class="rot" for="${id}">${rot}</label><select id="${id}">${opcoes.map(([v, n]) => `<option value="${esc(v)}" ${v === valor ? 'selected' : ''}>${esc(sgText(n))}</option>`).join('')}</select></div>`;
}

async function sgmCriarV2(el) {
  if (!SG2.cat) SG2.cat = await api('sig2_catalogo');
  const C = SG2.cat, F = SG2.form, fins = SGM.cat.finalidades;
  if (!F.frase) F.frase = fins.find(f => f.id === F.finalidade).frase;
  const daInt = [['', 'o da intenção']];
  el.innerHTML = `<div class="vidro painel form sg2form"><h2>Criar sigilo · motor 2.0</h2>
    <p class="sub">A frase é quebrada em conceitos (núcleo, ação, qualificador). Cada conceito vira um desenho próprio em cada método, e a composição integrada junta os três numa estrutura de geometria sagrada. A mesma frase com as mesmas opções dá sempre o mesmo desenho.</p>
    <div class="sg2campos">
      ${sg2Sel('s2Fin', 'Intenção (16 prontas)', fins.map(f => [f.id, f.nome]).concat([['livre', 'Escrever a minha']]), F.finalidade)}
      <div class="sg2larga"><label class="rot" for="s2Frase">Frase de intenção</label><input id="s2Frase" maxlength="200" value="${esc(F.frase)}"></div>
      ${sg2Sel('s2Modo', 'Segmentação', [['semantico', 'Por conceito (semântico)'], ['literal', 'Todas as palavras (literal)'], ['composto', 'Conceitos + frase inteira (composto)']], F.modo)}
      ${sg2Sel('s2Comp', 'Complexidade', Object.entries(C.complexidades), F.complexidade)}
      ${sg2Sel('s2Rec', 'Receita da composição', daInt.concat(Object.entries(C.receitas).map(([k, v]) => [k, k + ' · ' + v.split(':')[0]])), F.receita)}
      ${sg2Sel('s2Mol', 'Molde (estrutura)', [['', 'o da intenção']].concat(C.moldes.map(m => [m.id, m.nome])), F.molde)}
      ${sg2Sel('s2Pla', 'Planeta (quadrado)', [['', 'o da intenção']].concat(SGM.cat.planetas.map(p => [p.id, `${sgText(p.nome)} ${p.ordem}×${p.ordem} · ${sgT('soma','sum')} ${p.constante}`])), F.planeta)}
      ${sg2Sel('s2Cont', 'Contorno', [['', 'o da intenção'], ['circulo', 'Círculo perfeito'], ['onda', 'Onda suave da frequência']], F.contorno)}
      ${sg2Sel('s2Nuc', 'Núcleo', [['auto', 'Automático'], ['letra', 'Letra-síntese (uma letra para a frase)'], ['monograma', 'Monograma da palavra principal']], F.nucleo)}
      ${sg2Sel('s2Geo', 'Geometria sagrada', [['intencao', 'A da intenção'], ['frequencia', 'Pela frequência da frase']], F.geometria)}
      ${sg2Sel('s2Var', 'Candidatos avaliados', [1, 3, 5, 10].map(n => [String(n), n + (n === 1 ? sgT(' (sem comparar)',' (no comparison)') : sgT(' variações',' variations'))]), String(F.variacoes))}
      ${sg2Sel('s2Roda', 'Padrão da roda', [['', 'automático']].concat(C.padroes_roda.map(p => [p, p])), F.padrao_roda)}
      ${sg2Sel('s2Qp', 'Receita do quadrado', Object.entries(C.receitas_qp).map(([k, v]) => [k, k + ' · ' + v.split(':')[0]]), F.qp)}
    </div>
    <div class="linha" style="flex-wrap:wrap">
      <label class="caixinha"><input type="checkbox" id="s2Vog" ${F.tirar_vogais ? 'checked' : ''}> tirar vogais e letras repetidas</label>
      <label class="caixinha"><input type="checkbox" id="s2Fus" ${F.fusao ? 'checked' : ''}> fundir traços compatíveis</label>
      <label class="caixinha"><input type="checkbox" id="s2Aux" ${F.auxiliares ? 'checked' : ''}> mostrar matrizes e rodas auxiliares</label>
      <label class="caixinha"><input type="checkbox" id="s2Mono" ${F.mono ? 'checked' : ''}> monocromático</label>
      <span class="sub">Na composição entram:</span>
      ${[['letras_condensadas', 'monogramas'], ['roda_letras', 'rodas'], ['quadrado_planetario', 'quadrados']].map(([k, n]) => `<label class="caixinha"><input type="checkbox" class="s2Mot" value="${k}" ${F.motores.includes(k) ? 'checked' : ''}> ${n}</label>`).join('')}
    </div>
    <button class="btn grande" id="s2Gerar">Desenhar os quatro</button></div>
    <div id="s2Res"></div>`;
  const ler = () => {
    F.finalidade = $('#s2Fin').value; F.frase = $('#s2Frase').value; F.modo = $('#s2Modo').value; F.complexidade = $('#s2Comp').value; F.receita = $('#s2Rec').value;
    F.molde = $('#s2Mol').value; F.planeta = $('#s2Pla').value; F.contorno = $('#s2Cont').value; F.nucleo = $('#s2Nuc').value; F.geometria = $('#s2Geo').value;
    F.variacoes = parseInt($('#s2Var').value) || 10; F.padrao_roda = $('#s2Roda').value; F.qp = $('#s2Qp').value; F.tirar_vogais = $('#s2Vog').checked;
    F.fusao = $('#s2Fus').checked; F.auxiliares = $('#s2Aux').checked; F.mono = $('#s2Mono').checked; F.motores = $$('.s2Mot').filter(x => x.checked).map(x => x.value);
  };
  $('#s2Fin').onchange = e => {
    const f = fins.find(x => x.id === e.target.value);
    if (f) { $('#s2Frase').value = f.frase; } else { $('#s2Frase').value = ''; $('#s2Frase').focus(); }
  };
  $('#s2Gerar').onclick = tentar(async () => {
    ler();
    if (!F.motores.length) { toast('Marque ao menos um método para entrar na composição.', true); return; }
    const dados = { frase: F.frase, modo: F.modo, complexidade: F.complexidade, nucleo: F.nucleo, geometria: F.geometria, variacoes: F.variacoes, qp: F.qp,
      tirar_vogais: F.tirar_vogais, fusao: F.fusao, auxiliares: F.auxiliares, mono: F.mono, motores: F.motores, tam: 380 };
    if (F.finalidade !== 'livre') dados.intencao = F.finalidade;
    for (const k of ['receita', 'molde', 'planeta', 'contorno', 'padrao_roda']) if (F[k]) dados[k] = F[k];
    $('#s2Res').innerHTML = '<p class="vazio">desenhando…</p>';
    SG2.res = await api('sig2_gerar', { dados });
    sg2Mostrar();
  });
  if (SG2.res) sg2Mostrar(); else $('#s2Gerar').click();
}

function sg2Mostrar() {
  const r = SG2.res, box = $('#s2Res'); if (!box || !r) return;
  const it = r.interpretacao, fq = it.frequencia, cfg = r.config;
  const conc = it.conceitos.map((c, i) => `<span class="chip ac sg2c${i % 6}" title="${sgT('peso','weight')} ${c.peso}">${esc(c.texto)} · ${esc(sgText(SG2_PAPEL[c.papel] || c.papel))} · ${esc(c.letras.join(''))}${c.da_intencao ? sgT(' (da intenção)',' (from intention)') : ''}</span>`).join('');
  const nota = r.colunas.composicao_integrada.nota;
  box.innerHTML = `<div class="vidro painel"><p><b>Intenção:</b> ${esc(sgText(it.intencao_nome))} · <b>estrutura:</b> ${esc(sgText(it.estrutura))} · <b>planeta:</b> ${esc(sgText(cfg.planeta))} · <b>molde:</b> ${esc(sgText(cfg.molde))} · <b>geometria:</b> ${cfg.lados} lados</p>
      <p>${conc}</p>
      <p class="sub"><b>Frequência da intenção</b> (número simbólico tirado das letras, não frequência física): soma ${fq.soma} → ${esc(fq.conta)} → raiz <b>${fq.raiz}</b> → contorno com ${fq.ondas} ondas.</p></div>
    <div class="sg2grid">${SG2_COLS.map(([k, tit, txt]) => {
      const c = r.colunas[k];
      const cams = Object.entries(c.camadas || {}).map(([cam, n]) => `<label class="caixinha"><input type="checkbox" checked data-cam="${cam}"> ${esc(sgText(r.nomes_camada[cam] || cam))} (${n})</label>`).join('');
      const extra = k === 'composicao_integrada' ? `<p class="sub"><b>${esc(c.receita)}</b> · ${esc(sgText(c.receita_nome))} · ${sgT('candidato','candidate')} ${c.variacao + 1} ${sgT('de','of')} ${c.candidatos.length}</p>
        <p class="sub">${sgT('Nota','Score')} Q = ${nota.Q.toFixed(3)} − ${sgT('penalidade','penalty')} ${nota.P.toFixed(3)} = <b>${nota.Qf.toFixed(3)}</b>
        <span title="legibilidade, unidade, fidelidade, semântica, hierarquia, reprodutibilidade">(L ${nota.L} · U ${nota.U} · F ${nota.F} · S ${nota.S} · H ${nota.H} · R ${nota.R})</span>
        · ${sgT('cruzamentos acidentais','accidental crossings')} ${nota.intersecoes} · ${sgT('traços duplicados','duplicate strokes')} ${nota.duplicados} · ${sgT('pontos cortados','clipped points')} ${nota.pontos_fora}</p>` : `<p class="sub">${esc(sgT(txt,({'letras_condensadas':'One monogram per word; compatible strokes fused.','roda_de_letras':'One path per word on a 26-letter wheel, linked by minimum cost.','quadrado_planetario':'One path per word through Agrippa’s square; the original matrix is unchanged.','composicao_integrada':'Outline, axes, sacred geometry, core, modules, connections and endpoints.'})[k]))}</p>`;
      return `<div class="vidro painel sg2card" data-col="${k}"><h3>${esc(sgText(tit))}</h3><div class="sg2des">${LabSigilLocale.svg(c.svg)}</div>${extra}
        <div class="linha" style="flex-wrap:wrap"><button class="btn s peq" data-rec>Ver receita</button><button class="btn s peq" data-cams>Ver camadas</button>
          <button class="btn s peq" data-anim>Animar a construção</button><button class="btn s peq" data-bx="svg">Baixar colorido</button><button class="btn s peq" data-bx="svg_mono">Baixar para imprimir</button></div>
        <ol class="sub sg2rec" hidden>${(c.passos || []).map(p => `<li>${esc(sgText(p))}</li>`).join('')}</ol>
        <div class="sg2cams" hidden>${cams}</div></div>`;
    }).join('')}</div>
    <details class="vidro painel"><summary>Módulos gerados (formato comum de dados, com âncoras e de onde veio cada traço)</summary>
      <p class="sub">${r.modulos.length} módulos · matrizes conferidas: ${Object.entries(r.matrizes).map(([k, v]) => `${k} ${v.ordem}×${v.ordem} soma ${v.constante} ${v.valida ? 'ok' : 'FALHOU'}`).join(' · ')}</p>
      <button class="btn s peq" id="s2Json">Baixar os módulos em JSON</button></details>
    <p class="aviso">${esc(sgT(r.aviso,'Graphical composition study. Procedures and weights are engineering proposals, not ancient rules; the drawing study is not a religious ponto riscado. Frequency is a number derived from letters. The program promises no real-world effect.'))}</p>`;
  $$('.sg2card').forEach(card => {
    const k = card.dataset.col, c = r.colunas[k];
    card.querySelector('[data-rec]').onclick = () => { const o = card.querySelector('.sg2rec'); o.hidden = !o.hidden; };
    card.querySelector('[data-cams]').onclick = () => { const o = card.querySelector('.sg2cams'); o.hidden = !o.hidden; };
    card.querySelectorAll('[data-cam]').forEach(cb => cb.onchange = () => card.querySelectorAll('.cam-' + cb.dataset.cam).forEach(e => e.style.display = cb.checked ? '' : 'none'));
    card.querySelector('[data-anim]').onclick = () => { const s = card.querySelector('svg'); s.classList.remove('anim'); void s.getBoundingClientRect(); s.classList.add('anim'); };
    card.querySelectorAll('[data-bx]').forEach(b => b.onclick = () => pnBaixar(`sigilo_${k}${b.dataset.bx === 'svg' ? '' : '_imprimir'}.svg`, LabSigilLocale.svg(c[b.dataset.bx] || c.svg)));
  });
  $('#s2Json').onclick = () => { const a = document.createElement('a'); a.download = 'sigilo_modulos.json'; a.href = 'data:application/json;charset=utf-8,' + encodeURIComponent(JSON.stringify({ interpretacao: r.interpretacao, config: r.config, modulos: r.modulos }, null, 1)); document.body.appendChild(a); a.click(); a.remove(); };
}

/* ------------------------------------------------------------ Padrões prontos (16 intenções × 4 métodos, motor 2.0) */
async function sgmProntosV2(el) {
  const fins = SGM.cat.finalidades;
  el.innerHTML = `<div class="vidro painel"><h2>16 intenções prontas · motor 2.0</h2><p class="sub">Cada linha mostra a mesma frase nos quatro métodos, com a complexidade moderada. Clique em “Abrir” para ajustar no Criar.</p><div id="s2Gal"></div></div>`;
  const g = $('#s2Gal');
  for (const f of fins) {
    const r = await api('sig2_gerar', { dados: { frase: f.frase, intencao: f.id, complexidade: 'moderado', variacoes: 3, tam: 180 } });
    const it = r.interpretacao;
    const linha = document.createElement('div');
    linha.className = 'sg2linha';
    linha.innerHTML = `<div class="sg2lt"><b>${esc(sgText(f.nome))}</b><span class="sub">${esc(f.frase)}</span><span class="sub">${it.conceitos.map(c => esc(c.texto) + ' (' + sgText(SG2_PAPEL[c.papel] || c.papel) + ')').join(' · ')}</span>
      <button class="btn s peq">Abrir</button></div>${SG2_COLS.map(([k]) => `<div class="sg2mini">${LabSigilLocale.svg(r.colunas[k].svg)}</div>`).join('')}`;
    linha.querySelector('button').onclick = () => { SG2.form.finalidade = f.id; SG2.form.frase = f.frase; SG2.res = null; SGM.sub = 'criar'; renderSigilosMesa(); };
    g.appendChild(linha);
  }
}
