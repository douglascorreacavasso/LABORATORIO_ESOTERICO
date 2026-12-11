const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.join(__dirname,'..'),window={LabI18n:{lang:'en'}};
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const names=['i18n_cabala.js','simbolos_v2.js','i18n_sigilos.js','sigilos_v2.js','sigilos_mesa.js'];
for(const name of names){const s=read('web/'+name);new vm.Script(s);if(name.startsWith('i18n_'))vm.runInNewContext(s,{window});}
const l=window.LabCabalaLocale;let checks=0;
for(const [pt,en] of l.entries){window.LabI18n.lang='en';assert.equal(l.text(pt),en);window.LabI18n.lang='pt-BR';assert.equal(l.text(pt),pt);checks+=2;}
window.LabI18n.lang='en';
const src=read('lab/simbolos_v2.py'),rows=[...src.split('SEFIRA_FICHA = [')[1].split('CAMINHO_ASTRO')[0].matchAll(/\{[^{}]+\}/g)].map(m=>JSON.parse(m[0]));
assert.equal(rows.length,10);
for(const row of rows)for(const k of ['vida','anjos','planeta','dia','pedra','planta','metal','cor','sombra']){assert.ok(l.map.has(row[k]),k);checks++;}
for(const k of ['CAMINHO_ASTRO','CAMINHO_TARO']){const values=JSON.parse('['+src.split(k+' = [')[1].split(']')[0]+']');assert.equal(values.length,22);for(const v of values){assert.ok(l.map.has(v),v);checks++;}}
for(const [pt,en] of [
 ['Gematria (valor de cada letra somado): 100 → reduzido 1 → sefirá número 1: Keter (Coroa).','Gematria (sum of letter values): 100 → reduced 1 → sefirah 1: Keter (Crown).'],
 ['Na Árvore, cada letra é um dos 22 caminhos; o traço tracejado passa pelo meio de cada caminho na ordem das letras. A sefirá mais tocada pelos caminhos é Keter.','On the Tree, each letter corresponds to one of 22 paths; the dashed line passes through each midpoint in letter order. The sefirah touched most is Keter.'],
 ['Quadrado de Saturno (o planeta da sefirá Binah): cada letra vai para a casa do seu valor; valor maior que o quadrado é reduzido pela regra das nove câmaras (200 → 2).','Saturn square (planet of Binah): each letter goes to its value cell; values exceeding the square are reduced using the nine-chambers rule (200 → 2).'],
 ['אהיה','אהיה']
]){assert.equal(l.text(pt),en);checks++;}
const svg='<svg aria-label="sigilo"><path d="M 0 0 L 1 2"/><text>A</text></svg>';
assert.equal(window.LabSigilLocale.svg(svg),svg.replace('aria-label="sigilo"','aria-label="sigil"'));checks++;
window.LabI18n.lang='pt-BR';assert.equal(window.LabSigilLocale.svg(svg),svg);checks++;
const out={ok:true,checks,entries:l.entries.length,sefirot:rows.length,paths:22,syntax:names.length};
console.log(JSON.stringify(out));fs.writeFileSync(path.join(root,'relatorios','i18n-cabala-ci.json'),JSON.stringify(out,null,2),'utf8');
