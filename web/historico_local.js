/* Histórico local: somente resumos de sessões concluídas; não guarda PIN, alvos futuros, frases ou datas de nascimento. */
(function(){
  const tr=LabI18n.t;
  const KEY='lab.historico.v1'; const mobile=()=>matchMedia('(pointer:coarse)').matches||innerWidth<1000;
  let warned=false;
  function ler(){try{const v=JSON.parse(localStorage.getItem(KEY)||'[]');return Array.isArray(v)?v.filter(x=>x&&typeof x.id==='string'):[];}catch{return [];}}
  function gravar(rows){try{localStorage.setItem(KEY,JSON.stringify(rows));return true;}catch{if(!warned){warned=true;toast(tr('Não foi possível salvar o histórico neste navegador.','Unable to save history in this browser.'),true);}return false;}}
  function registrar(acao,perfil,r){
    if(!(mobile()||S.inicio?.celular)||perfil==='visitante')return;
    let items=[];
    if(acao==='blocos')items=r.blocos||[];
    else if(acao==='exp_listar')items=r.experimentos||[];
    else if(['exp_responder','exp_encerrar','exp_ver'].includes(acao))items=[r];
    else if(acao==='pen_historico')items=r.sessoes||[];
    else if(acao==='pen_selar')items=r.sessao?[r.sessao]:[];
    else if(['fechar','fechar_simples','pen_fechar','resultado'].includes(acao))items=[r];
    else return;
    const map=new Map(ler().map(x=>[x.perfil+'|'+x.id,x]));
    for(const b of items){if(!b||!b.id||!['completo','incompleto','completa','incompleta'].includes(b.estado))continue;
      const v={id:String(b.id),perfil:String(perfil),tipo:String(b.tipo_nome||b.tipo||'Pêndulo'),estado:String(b.estado),criado:String(b.criado||''),acertos:Number(b.acertos??0),esperado:Number(b.esperado??b.esperado_ate_aqui??0),feitas:Number(b.feitas??b.n??0),salvo:new Date().toISOString()};
      map.set(v.perfil+'|'+v.id,v);
    }
    gravar([...map.values()].sort((a,b)=>b.salvo.localeCompare(a.salvo)).slice(0,2000));
  }
  function mostrar(){const rows=ler().filter(x=>x.perfil===S.perfil);const el=document.querySelector('#aba-historico-local');el.innerHTML=`<div class="vidro painel"><h2>Histórico deste navegador</h2><p>${tr('Resumos de sessões já concluídas, guardados neste dispositivo por perfil. O histórico completo permanece no PC. Sem ligação ao PC não é possível iniciar novos testes.','Summaries of completed sessions, stored on this device by profile. Complete history remains on the PC. You cannot start new tests without a PC connection.')}</p><p class="sub">${tr('Até 2.000 registros neste navegador. Limpar os dados do site remove a cópia local; exporte para guardar. Em rede local HTTP, o endereço deve permanecer o mesmo.','Up to 2,000 records in this browser. Clearing site data removes the local copy; export to keep it. On a local HTTP network, the address must remain the same.')}</p><div class="linha"><button id="hlAtualizar" class="btn">Sincronizar resumos</button><button id="hlExportar" class="btn">Exportar JSON</button><button id="hlLimpar" class="btn s">Limpar cópia deste perfil</button>${S.inicio?.celular?'<button id="hlSair" class="btn s">Encerrar sessão móvel</button>':''}</div><p id="hlStatus" role="status">${rows.length} ${tr('registros deste perfil','records for this profile')}</p><div class="hist-scroll"><table class="tabela"><tr><th>Quando</th><th>Tipo</th><th>Acertos</th><th>Esperado</th></tr>${rows.map(x=>`<tr><td>${esc(x.criado)}</td><td>${esc(labText(x.tipo))}</td><td>${esc(x.acertos)}</td><td>${esc(x.esperado)}</td></tr>`).join('')}</table></div></div>`;
    if($('#hlSair')) $('#hlSair').onclick=tentar(async()=>{const r=await fetch('/sair',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'sair=1'});if(!r.ok)throw new Error(tr('Não foi possível encerrar.','Unable to end session.'));location.assign('/entrar');});
    $('#hlAtualizar').onclick=tentar(async()=>{await api('blocos');await api('pen_historico');await api('exp_listar');mostrar();});
    $('#hlExportar').onclick=()=>{const url=URL.createObjectURL(new Blob([JSON.stringify(rows,null,2)],{type:'application/json'}));const a=document.createElement('a');a.href=url;a.download='laboratorio-historico.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);};
    $('#hlLimpar').onclick=()=>{if(confirm(tr('Remover somente a cópia deste perfil no navegador?','Remove only this profile’s copy in the browser?'))){gravar(ler().filter(x=>x.perfil!==S.perfil));mostrar();}};
  }
  window.LabHistorico={registrar,mostrar};
  const seletor=document.createElement('select');seletor.id='navCompacta';seletor.setAttribute('aria-label','Selecionar área do laboratório');
  for(const b of document.querySelectorAll('#abas [data-aba]:not([hidden])')){const o=document.createElement('option');o.value=b.dataset.aba;o.textContent=b.textContent;seletor.append(o);}
  seletor.onchange=()=>irPara(seletor.value);document.querySelector('.marca').after(seletor);
  document.querySelector('#abas').addEventListener('click',e=>{const b=e.target.closest('[data-aba]');if(b && !b.hidden)seletor.value=b.dataset.aba;});
  const observer=new MutationObserver(()=>{const b=document.querySelector('#abas .on');if(b && !b.hidden)seletor.value=b.dataset.aba;});observer.observe(document.querySelector('#abas'),{subtree:true,attributes:true,attributeFilter:['class']});
})();
