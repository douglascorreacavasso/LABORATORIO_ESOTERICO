const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.join(__dirname,'..'),window={LabI18n:{lang:'en'}};
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
vm.runInNewContext(read('web/i18n_contas.js'),{window});
for(const file of ['app.js','extra.js','simbolos.js','i18n.js','i18n_textos.js'])new vm.Script(read('web/'+file));
const l=window.LabContasLocale;assert.equal(l.byId.size,99);
let checks=0;
for(const [pt,en] of [...l.entries,...l.byId.values()]){
 window.LabI18n.lang='en';assert.equal(l.text(pt),en);
 window.LabI18n.lang='pt-BR';assert.equal(l.text(pt),pt);checks+=2;
}
window.LabI18n.lang='en';
for(const [id,pt,en] of l.bases)for(const [mid,mpt,men] of l.mappings){
 assert.equal(l.text('minha técnica: '+pt+' → '+mpt),'my technique: '+en+' → '+men);checks++;
}
for(const [p,e] of [
 ['Você já olhou 99 técnicas (as 99 do banco contam). A correção considera todas, não só esta.','You have examined 99 techniques (the original 99 count). The adjustment includes all of them, not just this one.'],
 ['Minha cifra pessoal','Minha cifra pessoal'],
 ['ano pessoal (numerologia do ASTRAL) → '+l.mappings[0][1],'personal year (ASTRAL numerology) → '+l.mappings[0][2]]
]){assert.equal(l.text(p),e);checks++;}
const src=read('lab/contas.py');
const extract=(a,b)=>[...src.split(a)[1].split(b)[0].matchAll(/^\s*"([^"]+)": \("([^"]+)"/gm)].map(m=>[m[1],m[2]]);
for(const [a,b,rows] of [['BASES = {','def tecnicas',l.bases],['MAPEAMENTOS = {','def _data',l.mappings]]){
 assert.equal(JSON.stringify(extract(a,b)),JSON.stringify(rows.map(x=>x.slice(0,2))));
}
const out={ok:true,checks,entries:l.entries.length,techniques:l.byId.size};
console.log(JSON.stringify(out));fs.writeFileSync(path.join(root,'relatorios','i18n-contas-ci.json'),JSON.stringify(out,null,2),'utf8');
