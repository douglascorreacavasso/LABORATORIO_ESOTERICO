/* LABORATÓRIO ESOTÉRICO · pausas para a vista, ligações aprendidas pelo grafo e "minha técnica" com registro cumulativo de recortes. Claude, 01/12/2026. */
'use strict';

/* ---------------------------------------------------------------- pausas e exercícios para a vista (biblioteca local, com fonte) */
async function acrescentaVista(el) {
  el.insertAdjacentHTML('beforeend', '<div class="vidro painel" id="boxVista"></div>');
  const r = await api('exercicios_vista'); const box = $('#boxVista');
  box.innerHTML = `<h2>Pausas e exercícios para a vista</h2><p class="aviso">${esc(r.aviso)}</p>
    <div class="linha"><button class="btn" id="bPausa20">Pausa guiada de 20 segundos</button><span class="contador-m numero" id="pausaN"></span><span class="sub" id="pausaTxt"></span></div>
    ${r.exercicios.map(e => `<div class="item"><b>${esc(e.titulo)}</b> <span class="chip">${e.duracao_s} s</span> <span class="chip ${e.nivel.startsWith('recomend') ? 'ac' : ''}">${esc(e.nivel)}</span>
      <ol>${e.passos.map(p => `<li>${esc(p)}</li>`).join('')}</ol><div class="sub">${esc(e.nota)} Fonte: <span class="numero">${esc(e.fonte)}</span></div></div>`).join('')}`;
  $('#bPausa20').onclick = () => {
    let t = 20; const n = $('#pausaN'), tx = $('#pausaTxt'); $('#bPausa20').disabled = true; tx.textContent = 'Olhe para algo longe, ou feche os olhos.'; n.textContent = t;
    const iv = setInterval(() => { t--; n.textContent = t > 0 ? t : ''; if (t <= 0) { clearInterval(iv); tx.textContent = 'Pronto. Pode voltar.'; $('#bPausa20').disabled = false; } }, 1000);
  };
}

/* ---------------------------------------------------------------- o que o grafo aprendeu (ligações reforçadas ou enfraquecidas pelo uso) */
async function painelLigacoes(el) {
  const r = await api('aprendizado_ligacoes');
  el.innerHTML = `<h2>O que o uso reforçou ou enfraqueceu</h2><p class="sub">Ligações do grafo do Lab (formato, ordem, condição, dezena) mais mexidas pelos seus treinos e chutes conferidos. Episódios no grafo: <b>${r.episodios}</b>.</p>
    <p class="aviso">O peso só muda pela diferença ao acaso. Poucas vezes não é padrão: o mesmo cuidado das Condições vale aqui (recorte pequeno é só descrição, e olhar muitas ligações engana).</p>
    ${r.ligacoes.length ? `<table class="tabela"><tr><th>De</th><th>Para</th><th>Peso</th><th>Vezes</th><th>Acima do acaso</th><th>Abaixo</th></tr>${r.ligacoes.map(l => `<tr><td>${esc(l.de)}</td><td>${esc(l.para)}</td><td>${num(l.peso, 3)}</td><td>${l.usos}</td><td>${l.sucessos}</td><td>${l.falhas}</td></tr>`).join('')}</table>` : '<p class="vazio">Ainda não há ligações com feedback.</p>'}`;
}

/* ---------------------------------------------------------------- minha técnica (combinar contas) com o registro cumulativo de recortes */
async function painelMinhaTecnica(el) {
  const R = await api('contas_recortes');
  el.innerHTML = `<h2>Criar a minha técnica</h2>
    <p class="sub">Combine de 1 a 3 contas, escolha como elas viram dezenas e meça contra o acaso. <b>Toda técnica que você olha conta:</b> o programa guarda quantas já foram olhadas (as 99 do banco contam desde o começo) e a correção usa todas.</p>
    <p><span class="chip ac">técnicas olhadas até agora: <b id="mtK">${R.recortes_olhados}</b></span> <span class="chip ac">${LabI18n.t("chance de ao menos uma parecer especial só por sorte: ","chance of at least one appearing unusual by chance: ")}${pct(R.chance_de_ao_menos_uma_parecer_especial_so_por_sorte)}</span></p>
    <div class="linha">${Object.entries(R.bases).map(([k, v]) => `<label class="caixinha rd" style="min-width:16rem"><input type="checkbox" class="mtB" value="${k}"> ${esc(LabContasLocale.text(v))}</label>`).join('')}</div>
    <div class="linha"><div style="flex:1"><label class="rot">Como viram dezenas</label><select id="mtMap">${Object.entries(R.mapeamentos).map(([k, v]) => `<option value="${k}">${esc(LabContasLocale.text(v))}</option>`).join('')}</select></div>
    <div style="flex:1"><label class="rot">Com mais de uma conta</label><select id="mtOp">${Object.entries(R.operacoes).map(([k, v]) => `<option value="${k}">${esc(LabContasLocale.text(v))}</option>`).join('')}</select></div></div>
    <button class="btn" id="mtMedir">Medir esta técnica</button><div id="mtRes"></div>`;
  $('#mtMedir').onclick = tentar(async () => {
    const bases = $$('.mtB').filter(x => x.checked).map(x => x.value);
    $('#mtRes').innerHTML = '<p class="sub">'+LabI18n.t('medindo (a primeira vez mede o banco inteiro, alguns segundos)…','evaluating (the first evaluation measures the entire bank; this may take a few seconds)…')+'</p>';
    const r = await api('contas_minha_tecnica', { dados: { bases, mapeamento: $('#mtMap').value, operacao: $('#mtOp').value } });
    $('#mtK').textContent = r.recortes_olhados;
    $('#mtRes').innerHTML = `<div class="revelado ${r.veredito.startsWith('igual') ? 'mal' : ''}"><p><b>${esc(LabContasLocale.text(r.nome))}</b></p><p>${r.n}${LabI18n.t(" concursos: "," draws: ")}<b>${r.acertos}</b>${LabI18n.t(" acertos; o acaso daria "," hits; expected by chance ")}<b>${num(r.esperado, 1)}</b> (${r.excesso >= 0 ? '+' : ''}${num(r.excesso, 1)}). p = ${num(r.p, 3)}; <b>${LabI18n.t("p ajustado por ","p adjusted for ")}${r.recortes_olhados}${LabI18n.t(" técnicas olhadas = "," techniques examined = ")}${num(r.p_ajustado, 3)}</b>. ${esc(labText(r.veredito))}.</p>
      <p class="sub">${esc(LabContasLocale.text(r.aviso))}${r.ja_olhada_antes ? LabI18n.t(' Esta combinação já tinha sido olhada: não contou de novo.',' This combination had already been examined and was not counted again.') : ''}</p></div>
      <h3>As 5 de menor p entre todas as olhadas</h3><table class="tabela"><tr><th>Técnica</th><th>p</th><th>p ajustado</th></tr>${r.menores_p_do_registro.map(x => `<tr><td>${esc(x.id)}</td><td>${num(x.p, 3)}</td><td>${num(x.p_ajustado, 3)}</td></tr>`).join('')}</table>`;
  });
}
