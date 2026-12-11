// Static coverage inventory. This is a source audit, not proof of visual or dynamic coverage.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const root=path.join(__dirname,'..'),files={};
const sources=['index.html','app.js','mesa.js','extra.js','simbolos.js','simbolos_v2.js','sigilos_v2.js','sigilos_mesa.js','pendulo_mesa.js','experimentos.js','historico_local.js','celular.js'];
const window={},document={documentElement:{},querySelector:()=>null},localStorage={getItem:()=>null};
const context=vm.createContext({window,document,localStorage});
for(const p of [...sources,'i18n.js','i18n_textos.js','guias_controles.js','guias_runtime.js']){
 files[p]=fs.readFileSync(path.join(root,'web',p),'utf8');
 if(p.endsWith('.js'))new vm.Script(files[p],{filename:p});
}
for(const p of ['i18n_textos.js','i18n.js','guias_controles.js'])vm.runInContext(files[p],context);
const known=new Set([...window.LabI18n.pairs,...window.LabI18nTextos].map(x=>x[0]));
const labels=new Set(),controls=new Set();
for(const p of sources){
 for(const m of files[p].matchAll(/<(?:button|label|h[1-4]|th|summary|option)\b[^>]*>([^<\x24{}\n]{2,160})</g))labels.add(m[1].trim());
 for(const m of files[p].matchAll(/<(?:button|input|select|textarea)\b([^>]{0,800})>/g)){const id=m[1].match(/\bid=["']([\w-]+)["']/)?.[1];if(id)controls.add(id);}
}
const intentional=new Set(['PT-BR','EN','A+','I Ching','Ætt','Vesica piscis','p MCR','q MCR','Gematria','Bits']);
const unknown=[...labels].filter(x=>!known.has(x)&&!intentional.has(x));
const guides=Object.values(window.LabControlGuides).flat(),ids=new Set(guides.flatMap(x=>[...x[0].matchAll(/#([\w-]+)/g)].map(m=>m[1])));
const report={method:'literal labels and ID references only; not rendered coverage',labels:labels.size,catalogued:[...labels].filter(x=>known.has(x)).length,intentionally_unchanged:[...labels].filter(x=>!known.has(x)&&intentional.has(x)),unknown,controls:controls.size,referenced:[...controls].filter(x=>ids.has(x)).length,unreferenced:[...controls].filter(x=>!ids.has(x)),guides:guides.length};
fs.writeFileSync(path.join(root,'relatorios','auditoria-i18n-estatica.json'),JSON.stringify(report,null,2),'utf8');console.log(JSON.stringify(report));
if(unknown.length)process.exitCode=1;
