const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.join(__dirname,'..'),window={LabI18n:{lang:'en'}};
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const ctx=vm.createContext({window});
vm.runInContext(read('web/i18n_pendulo.js'),ctx);
new vm.Script(read('web/pendulo_mesa.js'));
const l=window.LabPendulumLocale;
const a=read('lab/padroes_pendulo.py'),b=read('lab/padroes_pendulo_extra.py');
const ids=[...a.matchAll(/"id": "([^"]+)"/g),...b.matchAll(/_g\("([^"]+)"/g)].map(m=>m[1]);
assert.equal(ids.length,37);assert.equal(new Set(ids).size,37);assert.equal(l.charts.size,37);
let checks=0;
for(const id of ids){
 assert.ok(l.charts.has(id));
 const g={id,nome:'original',para_que:'original',como_usar:'original',fonte:'original'};
 for(const lang of ['en','pt-BR']){
  window.LabI18n.lang=lang;
  for(const k of ['nome','para_que','como_usar','fonte']){
   if(lang==='en'){assert.notEqual(l.field(g,k),'original');assert.ok(l.field(g,k));}
   else assert.equal(l.field(g,k),'original');
   checks++;
  }
 }
}
window.LabI18n.lang='en';
for(const [pt,en] of Object.entries(l.labels)){
 assert.equal(l.label({id:'sim_nao'},pt),en);
 assert.equal(l.label({id:'pessoal_123'},pt),pt);checks+=2;
}
for(const [id,pt,en] of [['notas','Sol','G'],['planetas','Sol','Sun'],['direcoes','O','W'],['alfabeto','O','O'],['vitaminas_minerais','A','A'],['pessoal_123','Sol','Sol']]){
 assert.equal(l.label({id},pt),en);checks++;
}
const custom={id:'pessoal_123',nome:'Sol',rotulos:['SIM','NÃO']};
assert.equal(l.field(custom,'nome'),'Sol');
assert.equal(l.svg(custom,'<svg/>'),'<svg/>');
assert.equal(l.label(custom,'SIM'),'SIM');
const out={ok:true,charts:ids.length,labels:Object.keys(l.labels).length,checks:checks+3};
console.log(JSON.stringify(out));
fs.writeFileSync(path.join(root,'relatorios','i18n-pendulo-ci.json'),JSON.stringify(out,null,2),'utf8');
