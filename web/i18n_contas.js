/* Calculation labels only; no change to numeric results, IDs, formulas or personal input. */
'use strict';
window.LabContasLocale=(()=>{
 const entries=[
  [
    "raiz digital do número do concurso",
    "digital root of the draw number"
  ],
  [
    "raiz digital da data (dia+mês+ano, algarismo por algarismo)",
    "digital root of the date (day+month+year, digit by digit)"
  ],
  [
    "raiz digital do dia do mês",
    "digital root of the day of the month"
  ],
  [
    "raiz digital de dia + mês",
    "digital root of day + month"
  ],
  [
    "raiz digital de concurso + dia + mês + ano",
    "digital root of draw + day + month + year"
  ],
  [
    "dia da semana (segunda = 1 … domingo = 7)",
    "day of week (Monday = 1 … Sunday = 7)"
  ],
  [
    "hexagrama do I Ching do concurso: ((concurso − 1) mod 64) + 1",
    "I Ching hexagram of draw: ((draw − 1) mod 64) + 1"
  ],
  [
    "hexagrama do I Ching da data: ((ano×372 + mês×31 + dia) mod 64) + 1",
    "I Ching hexagram of date: ((year×372 + month×31 + day) mod 64) + 1"
  ],
  [
    "runa do Elder Futhark da data: (número do dia no calendário mod 24) + 1",
    "Elder Futhark rune of date: (calendar day ordinal mod 24) + 1"
  ],
  [
    "dezenas com a mesma raiz digital do valor (6 ou 7 dezenas)",
    "numbers with the same digital root as the value (6 or 7 numbers)"
  ],
  [
    "dezenas que terminam no mesmo algarismo do valor (6 dezenas)",
    "numbers ending in the same digit as the value (6 numbers)"
  ],
  [
    "uma só dezena: (valor − 1) mod 60 + 1 (1 dezena)",
    "one number: (value − 1) mod 60 + 1 (1 number)"
  ],
  [
    "união das dezenas das bases",
    "union of numbers from the bases"
  ],
  [
    "só as dezenas que todas as bases apontam",
    "only numbers shared by all bases"
  ],
  [
    "numerologia (raiz digital)",
    "numerology (digital root)"
  ],
  [
    "cruzamento de duas técnicas (união das dezenas)",
    "combination of two techniques (union of numbers)"
  ],
  [
    "Tradição simbólica, calculada assim. Isto não indica dezena nem aposta.",
    "Symbolic tradition, calculated as shown. This does not recommend numbers or bets."
  ],
  [
    "Numerologia pitagórica local; números mestres 11, 22 e 33. Tradição simbólica.",
    "Local Pythagorean numerology; master numbers 11, 22 and 33. Symbolic tradition."
  ],
  [
    "Tradição simbólica, calculada assim. Não indica dezena, não prevê sorteio e não promete nada.",
    "Symbolic tradition, calculated as shown. It does not recommend numbers, predict draws or promise anything."
  ],
  [
    "A data de nascimento não foi guardada. Cada data experimentada é outro conjunto de 9 técnicas: testar várias datas aumenta a chance de achar algo só por sorte.",
    "The birth date was not stored. Every date tested is another set of nine techniques: testing several dates increases the chance of finding something by chance alone."
  ],
  [
    "Caminho de vida",
    "Life path"
  ],
  [
    "Expressão",
    "Expression"
  ],
  [
    "Alma (vogais)",
    "Soul (vowels)"
  ],
  [
    "Personalidade (consoantes)",
    "Personality (consonants)"
  ],
  [
    "Ano pessoal",
    "Personal year"
  ],
  [
    "Mês pessoal",
    "Personal month"
  ],
  [
    "Dia pessoal",
    "Personal day"
  ],
  [
    "ano pessoal (numerologia do ASTRAL)",
    "personal year (ASTRAL numerology)"
  ],
  [
    "mes pessoal (numerologia do ASTRAL)",
    "personal month (ASTRAL numerology)"
  ],
  [
    "dia pessoal (numerologia do ASTRAL)",
    "personal day (ASTRAL numerology)"
  ],
  [
    "mês pessoal (numerologia do ASTRAL)",
    "personal month (ASTRAL numerology)"
  ],
  [
    "Data no formato AAAA-MM-DD.",
    "Date format: YYYY-MM-DD."
  ],
  [
    "Nascimento fora do intervalo razoável.",
    "Birth date outside the accepted range."
  ],
  [
    "Escreva o nome completo de registro (letras).",
    "Enter the full registered name (letters)."
  ],
  [
    "A cifra precisa ter de 1 a 26 letras.",
    "The cipher requires 1–26 letters."
  ],
  [
    "Cada chave é uma letra de A a Z.",
    "Each key must be a letter from A to Z."
  ],
  [
    "Cada letra vale um inteiro de 0 a 99.",
    "Each letter must have an integer value from 0 to 99."
  ],
  [
    "Nenhum concurso depois dessa data de nascimento.",
    "No draws after that birth date."
  ],
  [
    "Escolha de 1 a 3 bases diferentes da lista.",
    "Select one to three distinct bases from the list."
  ],
  [
    "Mapeamento ou operação desconhecidos.",
    "Unknown mapping or operation."
  ],
  [
    "Poucos concursos aplicáveis a esta técnica (a interseção deixou quase tudo vazio). Escolha outra combinação.",
    "Too few applicable draws (the intersection left nearly everything empty). Choose another combination."
  ],
  [
    "igual ao acaso",
    "compatible with chance"
  ],
  [
    "diferença detectável (a confirmar em dados novos)",
    "detectable difference (confirm with new data)"
  ]
];
 const map=new Map(entries);
 const bases=[["concurso","raiz digital do número do concurso","digital root of the draw number"],["data","raiz digital da data (dia+mês+ano, algarismo por algarismo)","digital root of the date (day+month+year, digit by digit)"],["dia","raiz digital do dia do mês","digital root of the day of the month"],["mes_dia","raiz digital de dia + mês","digital root of day + month"],["concurso_data","raiz digital de concurso + dia + mês + ano","digital root of draw + day + month + year"],["semana","dia da semana (segunda = 1 … domingo = 7)","day of week (Monday = 1 … Sunday = 7)"],["hex_concurso","hexagrama do I Ching do concurso: ((concurso − 1) mod 64) + 1","I Ching hexagram of draw: ((draw − 1) mod 64) + 1"],["hex_data","hexagrama do I Ching da data: ((ano×372 + mês×31 + dia) mod 64) + 1","I Ching hexagram of date: ((year×372 + month×31 + day) mod 64) + 1"],["runa_data","runa do Elder Futhark da data: (número do dia no calendário mod 24) + 1","Elder Futhark rune of date: (calendar day ordinal mod 24) + 1"]];
 const mappings=[["mesma_raiz","dezenas com a mesma raiz digital do valor (6 ou 7 dezenas)","numbers with the same digital root as the value (6 or 7 numbers)"],["mesma_terminacao","dezenas que terminam no mesmo algarismo do valor (6 dezenas)","numbers ending in the same digit as the value (6 numbers)"],["unica","uma só dezena: (valor − 1) mod 60 + 1 (1 dezena)","one number: (value − 1) mod 60 + 1 (1 number)"]];
 const byId=new Map();
 for(const [id,pt,en] of bases)for(const [mid,mpt,men] of mappings)byId.set(id+'+'+mid,[pt+' → '+mpt,en+' → '+men]);
 for(let i=0;i<bases.length;i++)for(let j=i+1;j<bases.length;j++)for(const [mid,mpt,men] of mappings.slice(0,2)){
 const [a,ap,ae]=bases[i],[b,bp,be]=bases[j];byId.set(a+'&'+b+'+'+mid,['cruzamento: ('+ap+') E ('+bp+'), dezenas juntas → '+mpt,'combination: ('+ae+') AND ('+be+'), union of numbers → '+men]);}
 const byName=new Map([...byId.values()]);
 function english(x){
 if(typeof x!=='string')return x;
 if(map.has(x))return map.get(x);if(byName.has(x))return byName.get(x);
 const personal=x.match(/^(ano|mes|mês|dia) pessoal \(numerologia do ASTRAL\) → (.+)$/);
 if(personal&&map.has(personal[2]))return ({ano:'personal year',mes:'personal month','mês':'personal month',dia:'personal day'})[personal[1]]+' (ASTRAL numerology) → '+map.get(personal[2]);
 if(x.startsWith('minha técnica: ')){
 let body=x.slice('minha técnica: '.length),match=body.match(/^(.*) → (.*)$/);
 if(match){let op='';for(const p of ['união das dezenas das bases','só as dezenas que todas as bases apontam']){const suffix=' ('+p+')';if(match[2].endsWith(suffix)){match[2]=match[2].slice(0,-suffix.length);op=' ('+map.get(p)+')';break;}}
 const terms=match[1].split(' E ');if(terms.every(t=>map.has(t))&&map.has(match[2]))return 'my technique: '+terms.map(t=>map.get(t)).join(' AND ')+' → '+map.get(match[2])+op;}
 }
 const n=x.match(/^Você já olhou (\d+) técnicas \(as 99 do banco contam\)\. A correção considera todas, não só esta\.$/);
 if(n)return 'You have examined '+n[1]+' techniques (the original 99 count). The adjustment includes all of them, not just this one.';
 return window.LabDynamicLocale?.en(x)??x;
 }
 function text(x){return window.LabI18n?.lang==='en'?english(x):x;}
 return {entries,bases,mappings,byId,text,english};
})();
