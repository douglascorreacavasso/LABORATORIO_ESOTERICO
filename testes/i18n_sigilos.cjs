const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.join(__dirname,'..'),window={LabI18n:{lang:'en'}};
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
vm.runInNewContext(read('web/i18n_sigilos.js'),{window});
for(const file of ['web/sigilos_v2.js','web/sigilos_mesa.js'])new vm.Script(read(file));
const l=window.LabSigilLocale;
let checks=0;
for(const [pt,en] of window.LabSigilTranslations){
 window.LabI18n.lang='en';assert.equal(l.translate(pt),en);
 window.LabI18n.lang='pt-BR';assert.equal(l.translate(pt),pt);checks+=2;
}
window.LabI18n.lang='en';
for(const [pt,en] of [
 ['letras de CALMA sem repetir e sem vogais: C L M','Letters of CALMA without repeats or vowels: C L M'],
 ['CALMA na roda de 26 letras: C → A → L','CALMA on the 26-letter wheel: C → A → L'],
 ['núcleo: monograma de CALMA (M01-A) no centro, escala 118','Core: monogram of CALMA (M01-A) at center, scale 118'],
 ['ajuste ao contorno: o interior foi reduzido a 92% para nada ficar cortado pelo círculo','Outline fit: interior reduced to 92% to avoid clipping by the circle'],
 ['INT-01 · Núcleo monográfico','INT-01 · Monographic core'],
 ['no centro: Círculo','At the center: Circle'],
 ['A: traço girado 90°','A: stroke rotated 90°'],
 ['Minha frase pessoal','Minha frase pessoal']
]){assert.equal(l.translate(pt),en);checks++;}
const out={ok:true,checks,entries:window.LabSigilTranslations.length,patterns:l.patterns.length,syntax:3};
console.log(JSON.stringify(out));fs.writeFileSync(path.join(root,'relatorios','i18n-sigilos-ci.json'),JSON.stringify(out,null,2),'utf8');
