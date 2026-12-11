// Regression for translation without changing canonical model values or unknown strings.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.join(__dirname,'..'),window={};
const context=vm.createContext({window});
const names=['i18n_simbolos.js','i18n_dinamico.js','i18n.js','app.js','mesa.js','simbolos.js','simbolos_v2.js','educacao.js','pendulo_mesa.js','experimentos.js','historico_local.js','extra.js','i18n_textos.js','guias_controles.js','guias_runtime.js'];
for(const name of names)new vm.Script(fs.readFileSync(path.join(root,'web',name),'utf8'),{filename:name});
for(const name of names.slice(0,2))vm.runInContext(fs.readFileSync(path.join(root,'web',name),'utf8'),context);
const d=window.LabDynamicLocale,pairs=window.LabSymbolTranslations;
assert.equal(pairs.length,357);
assert.equal(new Set(pairs.map(p=>p[0])).size,pairs.length);
let checks=0;
for(const [pt,en] of pairs){
 window.LabI18n={lang:'en'};assert.equal(d.text(pt),en);
 window.LabI18n={lang:'pt-BR'};assert.equal(d.text(pt),pt);checks+=2;
}
for(const [pt,en] of d.exact){assert.equal(d.en(pt),en);checks++;}
for(const [pt,en] of [
 ['Dezenas (10 por jogo)','Numbers (10 per draw)'],
 ['Céu sobre Terra','Heaven over Earth'],
 ['Este bloco é de 10 dezenas por jogo: marque exatamente 10 (agora 9).','Select exactly 10 numbers per draw (currently 9).'],
 ['Experimento: cores','Experiment: Colors'],
 ['Porta móvel 1234 indisponível. Feche outra instância ou altere CELULAR_PORTA.','Mobile port 1234 unavailable. Close another instance or change CELULAR_PORTA.'],
 ['O bloco precisa ter de 5 a 100 jogos.','Block must contain 5–100 draws.'],
 ['Mensagem pessoal inédita','Mensagem pessoal inédita']
]){assert.equal(d.en(pt),en);checks++;}
const manual=fs.readFileSync(path.join(root,'documentos','MANUAL_ORIGINAL_EN.md'),'utf8');
assert.equal([...manual.matchAll(/^## \d+\./gm)].length,14);
assert.equal([...manual.matchAll(/^\*Figure \d+\./gm)].length,20);
const out={ok:true,checks,syntax_files:names.length,exact:d.exact.size,symbols:pairs.length,manual_chapters:14,manual_captions:20};
console.log(JSON.stringify(out));fs.writeFileSync(path.join(root,'relatorios','i18n-dinamico-ci.json'),JSON.stringify(out,null,2),'utf8');
