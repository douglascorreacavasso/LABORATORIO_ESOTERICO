/* Same local preference as the operational workspace, without persisting PINs. */
'use strict';
(()=>{
 const key='lab.locale.v1', select=document.querySelector('#loginIdioma');
 let lang='pt-BR';try{if(localStorage.getItem(key)==='en')lang='en';}catch{}
 const translations={
  'login-title':['Laboratório Esotérico','Esoteric Laboratory'],
  'login-info':['Digite o PIN de seis números exibido no botão Celular do computador. Mantenha o PC ligado e use a mesma rede Wi-Fi privada.','Enter the six-digit PIN shown by the Mobile button on the PC. Keep the PC running and use the same private Wi-Fi.'],
  'login-label':['PIN do computador','Computer PIN'],
  'login-button':['Conectar ao laboratório','Connect to laboratory'],
  'login-warning':['Não compartilhe seu PIN.','Do not share your PIN.']
 };
 const err=document.querySelector('#login-error'),originalError=err?.textContent||'';
 function apply(){
  document.documentElement.lang=lang;select.value=lang;
  for(const [id,pair] of Object.entries(translations)){const el=document.getElementById(id);if(el)el.textContent=pair[lang==='en'?1:0];}
  document.title=lang==='en'?'Laboratory · PIN':'Laboratório · PIN';
  if(err)err.textContent=lang==='en'&&originalError==='PIN incorreto ou limite temporário de acesso.'?'Incorrect PIN or temporary access limit.':originalError;
 }
 select.onchange=()=>{lang=select.value;try{localStorage.setItem(key,lang);}catch{}apply();};apply();
})();
