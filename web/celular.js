/* LABORATÓRIO ESOTÉRICO · ajustes do CELULAR (06/12/2026). Classe "cel" no corpo, aviso do acaso que abre com um toque, convite para deitar o celular,
   e o painel "Usar no celular" na Instrução (só no PC). Nada aqui muda a conta do programa. */
(function () {
  const ehCel = () => matchMedia('(pointer:coarse)').matches || innerWidth < 1000;
  const aplicar = () => { document.body.classList.toggle('cel', ehCel()); };
  aplicar(); addEventListener('resize', aplicar); addEventListener('orientationchange', aplicar);

  const acaso = document.querySelector('.acaso');
  if (acaso) { acaso.title = 'Toque para ler inteiro'; acaso.addEventListener('click', () => acaso.classList.toggle('aberto')); }

  // convite (só em pé no toque): fecha com um toque, não volta nesta sessão
  const gira = document.createElement('div'); gira.id = 'giraAviso';
  gira.innerHTML = '<span>Fica melhor com o celular deitado.</span><button type="button">Entendi</button>';
  document.body.insertBefore(gira, document.querySelector('.acaso'));
  try { if (!sessionStorage.getItem('lab_gira_ok')) gira.classList.add('on'); } catch { gira.classList.add('on'); }
  gira.querySelector('button').onclick = () => { try { sessionStorage.setItem('lab_gira_ok', '1'); } catch {} gira.classList.remove('on'); };

  // Instrução: no celular não há "abrir o manual no Word"; no PC há o painel do celular
  const botao = document.querySelector('#bCelular');
  if (botao) {
    const atualizar = () => { botao.hidden = !S.inicio || !!S.inicio.celular; };
    // A API inicial é assíncrona; não exiba o controle de administração no celular.
    const timer = setInterval(() => { atualizar(); if (S.inicio) clearInterval(timer); }, 200);
    const dlg=document.querySelector('#labCelular'), corpo=document.querySelector('#celularCorpo');
    document.querySelector('#celularFechar').onclick=()=>dlg.close();
    botao.onclick=tentar(async()=>{if(!S.inicio || S.inicio.celular)return;corpo.textContent='Consultando rede…';dlg.showModal();await painelCelular(corpo);});
    atualizar();
  }
  const ra = window.renderAjuda;
  window.renderAjuda = function () {
    ra();
    const raiz = document.querySelector('#aba-ajuda .ajuda');
    if (!raiz) return;
    if (S.inicio && S.inicio.celular) {
      const m = document.querySelector('#ajManual'); if (m) m.remove();
      return;
    }
    const caixa = document.createElement('div'); caixa.id = 'boxCelular';
    const alvo = [...raiz.querySelectorAll('h3')].find(h => h.textContent.startsWith('Passo a passo e manual'));
    raiz.insertBefore(caixa, alvo || null);
    painelCelular(caixa);
  };
  async function painelCelular(caixa) {
    let r;
    try { r = await api('celular_info'); } catch (e) { caixa.innerHTML = '<p class="aviso">Não consegui ler o estado do acesso do celular: ' + esc(e.message) + '</p>'; return; }
    caixa.innerHTML = `<h3>Usar no celular</h3>
      <p>O programa funciona no navegador do celular, melhor <b>deitado</b>. Os dados completos e as contas ficam no PC; o navegador pode guardar os resumos concluídos na aba Histórico local. O PC precisa estar ligado e o celular no <b>mesmo Wi-Fi</b>.</p>
      ${r.ligado ? `<div class="celular-qr">${r.qr_svg ? `<div id="qrCel">${r.qr_svg}</div>` : ''}<div style="flex:1;min-width:240px"><p><b>Acesso do celular: ligado.</b> Aponte a câmera do celular para o QR (ou digite o endereço) e, quando pedir, digite o PIN:</p>
        ${r.pin ? `<p class="celular-pin">PIN: <b>${esc(r.pin)}</b> · perfil ${esc(r.perfil_celular)} <span class="sub">(muda a cada ativação; ao desligar, todas as sessões expiram)</span></p>` : ''}
        ${(r.enderecos || []).length ? `<p class="celular-url">${esc(r.enderecos[0])}</p>${r.enderecos.length > 1 ? `<details><summary class="sub">Outros endereços deste PC (só se o primeiro não abrir)</summary>${r.enderecos.slice(1).map(u => `<p class="celular-url">${esc(u)}</p>`).join('')}</details>` : ''}` : '<p class="vazio">Não achei o endereço do PC na rede. Confira o Wi-Fi.</p>'}
        </div></div>`
        : `<p><b>Acesso do celular: desligado.</b> ${esc(r.como_ligar)}</p>`}
      <ul>${(r.avisos || []).map(a => `<li>${esc(a)}</li>`).join('')}</ul><button class="btn" id="alternarCelular">${r.ligado?'Desligar acesso':'Ativar acesso por PIN'}</button>`;
    caixa.querySelector('#alternarCelular').onclick=tentar(async()=>{const b=caixa.querySelector('#alternarCelular');b.disabled=true;try{await api(r.ligado?'celular_desligar':'celular_ligar');await painelCelular(caixa);}finally{b.disabled=false;}});
  }
})();
