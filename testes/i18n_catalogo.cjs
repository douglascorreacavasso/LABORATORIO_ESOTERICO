// Catalog regression: no translation may change answers, lesson identity or stable progress keys.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const root=path.join(__dirname,'..','web'),window={};
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const files=['educacao_dados.js','educacao_en.js','guias_controles.js','i18n_textos.js','i18n.js','guias_runtime.js','educacao.js','tour.js','historico_local.js','experimentos.js','celular.js','login.js'];
for(const file of files)new vm.Script(read(file),{filename:file});
const ctx=vm.createContext({window});
for(const file of files.slice(0,4))vm.runInContext(read(file),ctx);
const pts=window.LabCursos,ens=window.LabEnglishCourses,g=window.LabControlGuides;
assert.equal(pts.length,13);assert.equal(ens.length,pts.length);
let questions=0,steps=0,controls=0;
for(const p of pts){
 const e=ens.find(x=>x.id===p.id);assert.ok(e,p.id);assert.equal(e.passos.length,p.passos.length);assert.equal(e.questoes.length,p.questoes.length);
 assert.ok(e.titulo&&e.teoria&&p.pratica);
 for(let i=0;i<p.questoes.length;i++){
  assert.equal(e.questoes[i][2],p.questoes[i][2],p.id);
  assert.equal(e.questoes[i][1].length,p.questoes[i][1].length);
  assert.ok(e.questoes[i][0]&&e.questoes[i][3]);
 }
 const guide=g[p.id];assert.ok(guide?.length,p.id);
 for(const [selector,title,text] of guide){
  assert.ok(selector.startsWith('#')||selector.startsWith('.'));
  assert.equal(title.split('|').length,2);assert.equal(text.split('|').length,2);
  assert.ok([...title.split('|'),...text.split('|')].every(x=>x.trim().length>0));
 }
 questions+=p.questoes.length;steps+=p.passos.length;controls+=guide.length;
}
assert.equal(questions,26);assert.equal(steps,52);assert.ok(controls>=169);
const result={ok:true,syntax_files:files.length,modules:pts.length,questions,legacy_steps:steps,control_instructions:controls,activities:pts.length*2+questions,fixed_prose:window.LabI18nTextos.length};
console.log(JSON.stringify(result));
fs.writeFileSync(path.join(__dirname,'../relatorios/i18n-catalogo-ci.json'),JSON.stringify(result,null,2),'utf8');
