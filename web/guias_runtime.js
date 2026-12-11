/* Detailed bilingual tours and contextual descriptions. These do not execute experimental actions. */
'use strict';
(()=>{
 const {lang,t}=window.LabI18n, en=lang==='en';
 const part=(s)=>s.split('|')[en?1:0];
 const sleep=ms=>new Promise(r=>setTimeout(r,ms));
 const original=window.LabCursos;
 const english=new Map(window.LabEnglishCourses.map(c=>[c.id,c]));
 if(en)window.LabCursos=original.map(c=>({...c,...english.get(c.id),tour:c.tour,pratica:c.pratica}));
 const courses=window.LabCursos;
 const groups=window.LabControlGuides;
 const subtabs={mesa:['#subL','data-l'],simbolos:['#subSim','data-s'],sigilos:['#subSgm','data-s'],pendulo:['#subPnm','data-s']};
 async function prepare(aba,sub){
   if(S.aba!==aba){irPara(aba);await sleep(450);}
   if(!sub)return;
   const [root,attr]=subtabs[aba]||[];
   if(!root)return;
   for(let i=0;i<15;i++){
     const b=document.querySelector(root+' ['+attr+'="'+sub+'"]');
     if(b){if(!b.classList.contains('on')){b.click();await sleep(450);}return;}
     await sleep(100);
   }
 }
 const unavailable=t('Este controle aparece apenas quando existe uma sessão, resultado ou integração correspondente. O guia não cria registros reais para exibi-lo.','This control appears only when its session, result or integration is available. The guide does not create real records to show it.');
 for(const course of courses){
   const steps=groups[course.id]||[];
   course.controles=steps.map(([alvo,titulo,texto,sub])=>({alvo,titulo:part(titulo),texto:part(texto),sub}));
   course.tourDetalhado='controles-'+course.id+'-'+lang;
   Tour.registrar({nome:course.tourDetalhado,titulo:course.titulo,passos:course.controles.map(p=>({
     alvo:p.alvo,titulo:p.titulo,texto:p.texto,semAlvo:unavailable,antes:async()=>{await prepare(course.id,p.sub);const el=document.querySelector(p.alvo);if(el){for(let node=el.parentElement;node;node=node.parentElement)if(node.tagName==='DETAILS')node.open=true;}}
   }))});
 }
 // Expose help on real controls, including controls rendered after startup.
 const selector='button,input,select,textarea,a.btn,summary,[role=button]';
 function help(){
   const area=typeof S!=='undefined'?S.aba:'inicio';
   const c=courses.find(c=>c.id===area);
   const list=[...(c?.controles||[]),...courses.find(c=>c.id==='inicio').controles.filter(p=>['#perfil','#bTour','#bAula','#bLetra','#labIdioma','#navCompacta'].includes(p.alvo)),...courses.find(c=>c.id==='historico-local').controles.filter(p=>['#bCelular','#alternarCelular','#celularFechar'].includes(p.alvo))];
   for(const p of list){
     for(const el of document.querySelectorAll(p.alvo)){
       if(!el.matches(selector))continue;
       if(!el.dataset.labHelp){el.dataset.labHelp='1';el.title=p.titulo+' — '+p.texto;el.setAttribute('aria-description',p.texto);}
     }
   }
 }
 let pending=false;
 const observer=new MutationObserver(()=>{if(!pending){pending=true;requestAnimationFrame(()=>{pending=false;help();});}});
 observer.observe(document.body,{childList:true,subtree:true});
 help();
 // Read-only inventory for browser QA. Unmatched controls are reported, not declared covered.
 function audit(root=document){
   const all=courses.flatMap(c=>c.controles);
   const visible=el=>el.getClientRects().length>0&&getComputedStyle(el).visibility!=='hidden';
   const rows=[...root.querySelectorAll(selector)].filter(el=>visible(el)&&!el.closest('#eduDialog,#labEducacao,.tour-bal')&&!el.matches('input[type=hidden]')).map(el=>{
     const matched=all.filter(p=>{try{return el.matches(p.alvo);}catch{return false;}});
     const parent=all.filter(p=>{try{return !el.matches(p.alvo)&&!!el.closest(p.alvo);}catch{return false;}});
     return {tag:el.tagName,id:el.id||null,selector:el.id?'#'+el.id:null,covered:matched.length>0,guide:matched.map(p=>p.alvo),groupGuide:parent.map(p=>p.alvo)};
   });
   return {area:S.aba,total:rows.length,covered:rows.filter(r=>r.covered).length,unmatched:rows.filter(r=>!r.covered)};
 }
 window.LabGuideCoverage={courses,help,groups,audit};
})();
