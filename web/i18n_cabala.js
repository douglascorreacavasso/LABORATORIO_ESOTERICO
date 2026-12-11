/* Cabala: translate presentation, not Hebrew, source words, numbers or geometry. */
'use strict';
window.LabCabalaLocale=(()=>{
 const entries=[
  [
    "a vontade mais alta e o propósito de fundo: o porquê que vem antes de qualquer plano",
    "The highest will and underlying purpose: the reason preceding any plan."
  ],
  [
    "o lampejo: a ideia que chega inteira antes de ter forma, a força que começa",
    "The flash of insight: an idea arriving whole before taking form, the force that begins."
  ],
  [
    "dar forma, limite e tempo à ideia; paciência, estrutura, o que gesta",
    "Giving form, limits and time to an idea; patience, structure and gestation."
  ],
  [
    "generosidade e expansão; abundância que se partilha; o rei justo e bondoso",
    "Generosity and expansion; abundance shared; the just and benevolent ruler."
  ],
  [
    "disciplina e coragem de cortar o que sobra; limites claros e justiça",
    "Discipline and courage to cut away excess; clear boundaries and justice."
  ],
  [
    "o centro: equilíbrio entre dar e conter; o coração, a identidade verdadeira, a harmonia",
    "The center: balance between giving and restraint; heart, true identity and harmony."
  ],
  [
    "sentimentos, desejo, arte e persistência: o que nos move por gostar",
    "Feelings, desire, art and persistence: what moves us because we love it."
  ],
  [
    "pensamento, linguagem, cálculo e comunicação; regras e rituais",
    "Thought, language, calculation and communication; rules and rituals."
  ],
  [
    "imaginação, sonhos, memória e inconsciente; a base que liga a ideia ao corpo",
    "Imagination, dreams, memory and the unconscious; the foundation linking idea to body."
  ],
  [
    "o corpo, a casa, o dinheiro e a vida prática: onde tudo se realiza",
    "The body, home, money and practical life: where everything takes form."
  ],
  [
    "Chayot ha-Kodesh (Seres Viventes Sagrados)",
    "Chayot ha-Kodesh (Holy Living Creatures)"
  ],
  [
    "Ophanim (Rodas)",
    "Ophanim (Wheels)"
  ],
  [
    "Aralim (Tronos)",
    "Aralim (Thrones)"
  ],
  [
    "Chashmalim (Brilhantes)",
    "Chashmalim (Shining Ones)"
  ],
  [
    "Seraphim (Serafins)",
    "Seraphim (Seraphs)"
  ],
  [
    "Malachim (Reis)",
    "Malachim (Kings)"
  ],
  [
    "Elohim (Deuses)",
    "Elohim (Gods)"
  ],
  [
    "Beni Elohim (Filhos de Deus)",
    "Beni Elohim (Sons of God)"
  ],
  [
    "Kerubim (Querubins)",
    "Kerubim (Cherubim)"
  ],
  [
    "Ishim (Almas de Fogo)",
    "Ishim (Souls of Fire)"
  ],
  [
    "Primeiro Movimento (acima dos sete planetas)",
    "First Motion (above the seven planets)"
  ],
  [
    "o Zodíaco inteiro",
    "The entire zodiac"
  ],
  [
    "Saturno",
    "Saturn"
  ],
  [
    "Júpiter",
    "Jupiter"
  ],
  [
    "Marte",
    "Mars"
  ],
  [
    "Sol",
    "Sun"
  ],
  [
    "Vênus",
    "Venus"
  ],
  [
    "Mercúrio",
    "Mercury"
  ],
  [
    "Lua",
    "Moon"
  ],
  [
    "a Terra e os quatro elementos",
    "Earth and the four elements"
  ],
  [
    "nenhum (fica acima dos sete dias)",
    "None (above the seven days)"
  ],
  [
    "nenhum",
    "None"
  ],
  [
    "sábado",
    "Saturday"
  ],
  [
    "quinta-feira",
    "Thursday"
  ],
  [
    "terça-feira",
    "Tuesday"
  ],
  [
    "domingo",
    "Sunday"
  ],
  [
    "sexta-feira",
    "Friday"
  ],
  [
    "quarta-feira",
    "Wednesday"
  ],
  [
    "segunda-feira",
    "Monday"
  ],
  [
    "diamante",
    "diamond"
  ],
  [
    "rubi-estrela e turquesa",
    "star ruby and turquoise"
  ],
  [
    "pérola e safira-estrela",
    "pearl and star sapphire"
  ],
  [
    "ametista e safira",
    "amethyst and sapphire"
  ],
  [
    "rubi",
    "ruby"
  ],
  [
    "topázio e diamante amarelo",
    "topaz and yellow diamond"
  ],
  [
    "esmeralda",
    "emerald"
  ],
  [
    "opala-de-fogo",
    "fire opal"
  ],
  [
    "quartzo",
    "quartz"
  ],
  [
    "cristal de rocha",
    "rock crystal"
  ],
  [
    "amendoeira em flor",
    "flowering almond tree"
  ],
  [
    "amaranto",
    "amaranth"
  ],
  [
    "cipreste e papoula",
    "cypress and poppy"
  ],
  [
    "oliveira e trevo",
    "olive and clover"
  ],
  [
    "carvalho e urtiga",
    "oak and nettle"
  ],
  [
    "acácia, louro e videira",
    "acacia, laurel and grapevine"
  ],
  [
    "rosa",
    "rose"
  ],
  [
    "moly (alho dourado)",
    "moly (golden garlic)"
  ],
  [
    "mandrágora e damiana",
    "mandrake and damiana"
  ],
  [
    "salgueiro, lírio e hera",
    "willow, lily and ivy"
  ],
  [
    "nenhum na lista clássica",
    "none in the classical list"
  ],
  [
    "chumbo",
    "lead"
  ],
  [
    "estanho",
    "tin"
  ],
  [
    "ferro",
    "iron"
  ],
  [
    "ouro",
    "gold"
  ],
  [
    "cobre",
    "copper"
  ],
  [
    "mercúrio",
    "mercury"
  ],
  [
    "prata",
    "silver"
  ],
  [
    "branco brilhante",
    "brilliant white"
  ],
  [
    "cinza",
    "gray"
  ],
  [
    "preto",
    "black"
  ],
  [
    "azul",
    "blue"
  ],
  [
    "vermelho",
    "red"
  ],
  [
    "amarelo",
    "yellow"
  ],
  [
    "verde",
    "green"
  ],
  [
    "laranja",
    "orange"
  ],
  [
    "violeta",
    "violet"
  ],
  [
    "citrino, oliva, castanho e preto",
    "citrine, olive, brown and black"
  ],
  [
    "Thaumiel, os gêmeos em disputa (nas listas: Satan e Moloch)",
    "Thaumiel, the contending twins (listed as Satan and Moloch)"
  ],
  [
    "Ghagiel, os que obstruem (nas listas: Beelzebub)",
    "Ghagiel, the obstructors (listed as Beelzebub)"
  ],
  [
    "Satariel, os que escondem (nas listas: Lucifuge)",
    "Satariel, the concealers (listed as Lucifuge)"
  ],
  [
    "Gamchicoth, os que devoram (nas listas: Astaroth)",
    "Gamchicoth, the devourers (listed as Astaroth)"
  ],
  [
    "Golachab, os que incendeiam (nas listas: Asmodeus)",
    "Golachab, the burners (listed as Asmodeus)"
  ],
  [
    "Thagirion, os que disputam (nas listas: Belphegor)",
    "Thagirion, the disputers (listed as Belphegor)"
  ],
  [
    "A'arab Zaraq, os corvos da dispersão (nas listas: Baal)",
    "A'arab Zaraq, the ravens of dispersion (listed as Baal)"
  ],
  [
    "Samael, o falso acusador (nas listas: Adrammelech)",
    "Samael, the false accuser (listed as Adrammelech)"
  ],
  [
    "Gamaliel, os obscenos (nas listas: Lilith)",
    "Gamaliel, the obscene ones (listed as Lilith)"
  ],
  [
    "Nahemoth, os sussurrantes (nas listas: Nahema)",
    "Nahemoth, the whisperers (listed as Nahema)"
  ],
  [
    "Ar",
    "Air"
  ],
  [
    "Áries",
    "Aries"
  ],
  [
    "Touro",
    "Taurus"
  ],
  [
    "Gêmeos",
    "Gemini"
  ],
  [
    "Câncer",
    "Cancer"
  ],
  [
    "Leão",
    "Leo"
  ],
  [
    "Virgem",
    "Virgo"
  ],
  [
    "Libra",
    "Libra"
  ],
  [
    "Água",
    "Water"
  ],
  [
    "Escorpião",
    "Scorpio"
  ],
  [
    "Sagitário",
    "Sagittarius"
  ],
  [
    "Capricórnio",
    "Capricorn"
  ],
  [
    "Aquário",
    "Aquarius"
  ],
  [
    "Peixes",
    "Pisces"
  ],
  [
    "Fogo",
    "Fire"
  ],
  [
    "O Louco",
    "The Fool"
  ],
  [
    "O Mago",
    "The Magician"
  ],
  [
    "A Sacerdotisa",
    "The High Priestess"
  ],
  [
    "A Imperatriz",
    "The Empress"
  ],
  [
    "O Imperador",
    "The Emperor"
  ],
  [
    "O Hierofante",
    "The Hierophant"
  ],
  [
    "Os Enamorados",
    "The Lovers"
  ],
  [
    "O Carro",
    "The Chariot"
  ],
  [
    "A Força",
    "Strength"
  ],
  [
    "O Eremita",
    "The Hermit"
  ],
  [
    "A Roda da Fortuna",
    "Wheel of Fortune"
  ],
  [
    "A Justiça",
    "Justice"
  ],
  [
    "O Enforcado",
    "The Hanged Man"
  ],
  [
    "A Morte",
    "Death"
  ],
  [
    "A Temperança",
    "Temperance"
  ],
  [
    "O Diabo",
    "The Devil"
  ],
  [
    "A Torre",
    "The Tower"
  ],
  [
    "A Estrela",
    "The Star"
  ],
  [
    "A Lua",
    "The Moon"
  ],
  [
    "O Sol",
    "The Sun"
  ],
  [
    "O Julgamento",
    "Judgement"
  ],
  [
    "O Mundo",
    "The World"
  ],
  [
    "Raphael (algumas escolas trocam com Michael)",
    "Raphael (some schools exchange with Michael)"
  ],
  [
    "Michael (algumas escolas trocam com Raphael)",
    "Michael (some schools exchange with Raphael)"
  ],
  [
    "Coroa",
    "Crown"
  ],
  [
    "Sabedoria",
    "Wisdom"
  ],
  [
    "Entendimento",
    "Understanding"
  ],
  [
    "Bondade",
    "Kindness"
  ],
  [
    "Rigor",
    "Severity"
  ],
  [
    "Beleza",
    "Beauty"
  ],
  [
    "Vitória",
    "Victory"
  ],
  [
    "Esplendor",
    "Splendor"
  ],
  [
    "Fundamento",
    "Foundation"
  ],
  [
    "Reino",
    "Kingdom"
  ],
  [
    "mãe",
    "mother"
  ],
  [
    "dupla",
    "double"
  ],
  [
    "simples",
    "simple"
  ],
  [
    "Número",
    "Number"
  ],
  [
    "Nome divino",
    "Divine name"
  ],
  [
    "Arcanjo",
    "Archangel"
  ],
  [
    "Coro de anjos",
    "Choir of angels"
  ],
  [
    "Planeta",
    "Planet"
  ],
  [
    "Dia",
    "Day"
  ],
  [
    "Pedra",
    "Stone"
  ],
  [
    "Planta",
    "Plant"
  ],
  [
    "Metal",
    "Metal"
  ],
  [
    "Cor",
    "Color"
  ],
  [
    "Sombra",
    "Shadow"
  ],
  [
    "Caminhos",
    "Paths"
  ],
  [
    "Árvore da Vida com as letras marcadas",
    "Tree of Life with marked letters"
  ],
  [
    "rosa de 22 pétalas com o traço do nome",
    "22-petal rose with the name path"
  ],
  [
    "quadrado planetário com o traço do nome",
    "Planetary square with the name path"
  ],
  [
    "Tradição simbólica, calculada assim. Não indica dezena, não prevê nada e não promete efeito. Correspondências da tradição hermética; outras escolas divergem.",
    "Symbolic tradition, calculated as shown. It does not recommend numbers, predict events or promise effects. These are Hermetic correspondences; other schools differ."
  ],
  [
    "Português → hebraico: quando a palavra está no dicionário pequeno do Lab, usa a tradução (hebraico moderno); senão, transliteração pelo som (a convenção está no quadro de cada palavra). Dá para desligar a tradução.",
    "Portuguese → Hebrew: when a word is in the Lab's small dictionary, the modern Hebrew translation is used; otherwise, phonetic transliteration is used (the convention is shown for each word). Translation can be disabled."
  ],
  [
    "Rosa de 22 pétalas: as 3 letras mães no centro, as 7 duplas no meio e as 12 simples fora; o nome é traçado de pétala em pétala (método hermético de sigilo).",
    "22-petal rose: three mother letters at the center, seven doubles in the middle and twelve simples outside; the name is traced from petal to petal (Hermetic sigil method)."
  ]
];
 const map=new Map(entries);
 const en=()=>window.LabI18n?.lang==='en';
 const term=x=>map.get(x)??x;
 const patterns=[
 [/^Gematria \(valor de cada letra somado\): (\d+) → reduzido (\d+) → sefirá número (\d+): (.+) \((.+)\)\.$/,(m)=>'Gematria (sum of letter values): '+m[1]+' → reduced '+m[2]+' → sefirah '+m[3]+': '+m[4]+' ('+term(m[5])+').'],
 [/^Na Árvore, cada letra é um dos 22 caminhos; o traço tracejado passa pelo meio de cada caminho na ordem das letras\. A sefirá mais tocada pelos caminhos é (.+)\.$/,(m)=>'On the Tree, each letter corresponds to one of 22 paths; the dashed line passes through each midpoint in letter order. The sefirah touched most is '+m[1]+'.'],
 [/^Quadrado de (.+) \(o planeta da sefirá (.+)\): cada letra vai para a casa do seu valor; valor maior que o quadrado é reduzido pela regra das nove câmaras \(200 → 2\)\.$/,(m)=>term(m[1])+' square (planet of '+m[2]+'): each letter goes to its value cell; values exceeding the square are reduced using the nine-chambers rule (200 → 2).']
 ];
 function text(x){if(!en()||typeof x!=='string')return x;if(map.has(x))return map.get(x);for(const [re,fn] of patterns){const m=x.match(re);if(m)return fn(m);}return x;}
 function svg(source){if(!en()||typeof source!=='string')return source;
 const doc=new DOMParser().parseFromString(source,'image/svg+xml'),root=doc.documentElement;
 if(root.localName!=='svg'||doc.querySelector('parsererror'))return source;
 if(root.hasAttribute('aria-label'))root.setAttribute('aria-label',text(root.getAttribute('aria-label')));
 for(const node of root.querySelectorAll('text')){const before=node.textContent,after=text(before);if(before===after)continue;node.textContent=after;
 const size=Number(node.getAttribute('font-size'));if(size>0&&after.length>before.length)node.setAttribute('font-size',String(Math.round(size*before.length/after.length*100)/100));}
 return new XMLSerializer().serializeToString(root);
 }
 return {entries,map,patterns,text,svg};
})();
