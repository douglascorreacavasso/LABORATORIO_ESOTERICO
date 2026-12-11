/* Built-in pendulum catalog: presentation-only translations. Custom chart text is never translated. */
'use strict';
window.LabPendulumLocale=(()=>{
 const rows=[
  [
    "sim_nao",
    "Yes, rephrase or no",
    "Answer closed questions; the middle option is for a poorly formulated question.",
    "Use a short yes/no question. Hold the pendulum over the central point at the bottom and let it settle before asking.",
    "Pendulum guides (common chart); rephrase is a common addition."
  ],
  [
    "sim_nao_4",
    "Yes, no, rephrase, not now",
    "As above, with not now for questions about timing.",
    "As above; not now means that, in the tradition, the answer exists but the time is not right.",
    "Pendulum guides (yes/no with maybe or not now)."
  ],
  [
    "porcentagem",
    "Percentage (0–100)",
    "Traditionally used to express how true, complete or probable something is.",
    "Ask what percentage; alternatively count 10, 20, 30 and so on until the pendulum indicates yes.",
    "Pendulum guides and dowsing notebook (percentage fan, counting by tens)."
  ],
  [
    "escala_0a10",
    "Scale from 0 to 10",
    "Ratings from 0 to 10 (intensity, urgency, comfort).",
    "Ask for a rating and read the direction of the pendulum.",
    "Variation of the percentage chart."
  ],
  [
    "numeros_0a9",
    "Numbers from 0 to 9",
    "Construct numbers digit by digit.",
    "Record one digit at a time; suitable for dates and small quantities.",
    "Pendulum guides (number chart)."
  ],
  [
    "alfabeto",
    "Alphabet (A–Z)",
    "Spell words or names letter by letter.",
    "Record one letter at a time. Letters occupy narrow sectors; use a large printed chart.",
    "Pendulum guides (alphabet chart)."
  ],
  [
    "relogio_12",
    "Clock (1–12)",
    "Hours, months or periods in 12 parts.",
    "Specify beforehand whether the chart represents hours or months.",
    "Pendulum guides (timeline charts)."
  ],
  [
    "dias_semana",
    "Days of the week",
    "Choose a day of the week.",
    "Ask an open question about the day.",
    "Laboratory construction based on time charts."
  ],
  [
    "meses",
    "Months of the year",
    "Choose a month.",
    "Ask an open question about the month.",
    "Laboratory construction based on time charts."
  ],
  [
    "turno",
    "Time of day",
    "Choose a part of the day.",
    "Ask an open question about the time of day.",
    "Laboratory construction."
  ],
  [
    "fases_lua",
    "Moon phases",
    "Choose a lunar phase.",
    "Ask an open question about the phase.",
    "Laboratory construction (eight astronomical phases)."
  ],
  [
    "direcoes",
    "Directions (compass rose)",
    "Choose a direction (where to go, search or place a bed).",
    "Align the chart to true north using a compass, as described in the tradition.",
    "Traditional dowsing search chart."
  ],
  [
    "cores",
    "Rainbow colors",
    "Choose a color.",
    "Ask an open question about color. Colors are deliberately muted.",
    "Pendulum guides (color chart)."
  ],
  [
    "chakras",
    "The seven chakras",
    "Chakra tradition as a symbolic map of body and attention.",
    "Ask an open question; symbolic reading, not diagnosis.",
    "Pendulum guides (chakra chart); traditional colors."
  ],
  [
    "elementos",
    "Four elements",
    "Choose a symbolic element.",
    "Ask an open question.",
    "Four-element tradition; Laboratory construction."
  ],
  [
    "humor",
    "Mood",
    "Name what you feel as an exercise in attention.",
    "Use it to reflect on feelings. It does not replace talking with someone or professional care.",
    "Pendulum guides (emotion chart)."
  ],
  [
    "vibracao_3",
    "Vibration: low, medium or high",
    "A simple three-level traditional vibration chart.",
    "Ask about vibration as a symbolic reading, not a physical measurement.",
    "Laboratory construction based on dowsing charts."
  ],
  [
    "polaridade",
    "Polarity (+, 0, −)",
    "Express whether something seems favorable, neutral or unfavorable.",
    "Ask whether it is favorable; symbolic reading.",
    "Laboratory construction based on dowsing charts."
  ],
  [
    "bovis",
    "Bovis scale (0–10,000)",
    "Traditional dowsing vibration scale expressed in Bovis units; not a validated measurement.",
    "Move the pendulum or finger along the scale; 6,500 is a reference commonly cited in dowsing literature.",
    "Dowsing shops and books; numbers NOT confirmed in an accessible source (low confidence).",
    "The values 0–10,000 and 6,500 recur in dowsing literature, but were not confirmed in an accessible source. This is tradition, not measurement."
  ],
  [
    "corpo_regioes",
    "Body regions (fan with photo)",
    "Organize topics the client wishes to discuss about body regions; the 3×4 photo sits in the center.",
    "Place the client's 3×4 photo in the central frame. Choose a region as a conversation topic, not a diagnosis. Discuss actual symptoms with a health professional.",
    "Laboratory construction: conventional anatomical divisions; a central photo is common in dowsing practice."
  ],
  [
    "corpo_regioes_rosa",
    "Body regions (circle with photo)",
    "The same body map in a full circle, with the client's 3×4 photo in the middle.",
    "As above; the full circle provides wider sectors.",
    "Laboratory construction (same body divisions in a circle)."
  ],
  [
    "corpo_sistemas",
    "Body systems",
    "Organize conversation by body systems (movement, circulation, breathing, digestion, control and defense).",
    "Choose a system as a topic for discussion, not a diagnosis.",
    "Laboratory construction: school-level classification of body systems."
  ],
  [
    "vitaminas_minerais",
    "Vitamins and minerals",
    "Choose a nutrient to read about or discuss with a dietitian.",
    "Ask which nutrient to learn about. This only selects a topic; it cannot detect deficiency or excess.",
    "Laboratory construction: list of commonly discussed vitamins and minerals."
  ],
  [
    "areas_vida",
    "Areas of life by group",
    "Choose an area of life to consider, organized in four groups.",
    "Ask which area to pay attention to today.",
    "Laboratory construction."
  ],
  [
    "certeza_5",
    "Five degrees of certainty",
    "Add nuance to yes/no: strong yes, yes, neutral, no, strong no.",
    "Use a closed question and read the position and its weight.",
    "Laboratory construction based on the yes/no chart."
  ],
  [
    "passado_futuro",
    "Past, present and future",
    "Choose the time period associated with a question.",
    "Ask which time period the question concerns.",
    "Laboratory construction."
  ],
  [
    "origem_4",
    "Origin: physical, emotional, mental or spiritual",
    "Classify the apparent origin of a concern using four planes from various traditions.",
    "Ask which plane relates to the question; symbolic classification only.",
    "Western esoteric traditions (four planes); Laboratory construction."
  ],
  [
    "estacoes",
    "Seasons of the year",
    "Choose the season associated with an event or request.",
    "Ask which season.",
    "Calendar."
  ],
  [
    "horas_24",
    "Hours of the day (0–23)",
    "Choose the hour associated with an event.",
    "Ask what time.",
    "24-hour clock; Laboratory construction."
  ],
  [
    "dias_mes",
    "Days of the month (1–31)",
    "Choose the day of the month associated with an event.",
    "Ask which day of the month.",
    "Calendar."
  ],
  [
    "dezenas",
    "Tens (0–90)",
    "First digit of a two-digit number (use with the 0–9 chart).",
    "Choose the tens digit first, then the units digit.",
    "Laboratory construction."
  ],
  [
    "signos",
    "The twelve zodiac signs",
    "Choose a sign as a topic, period or conversational profile.",
    "Ask which sign relates to the question; symbolic reading.",
    "Tropical zodiac (names and order)."
  ],
  [
    "planetas",
    "The seven classical planets",
    "Choose one of the seven planets of ancient tradition.",
    "Ask which symbolic influence appears.",
    "Traditional astrology (Sun, Moon and five visible planets)."
  ],
  [
    "notas",
    "Musical notes",
    "Choose a note, key, sound or melody.",
    "Ask which note.",
    "C diatonic scale."
  ],
  [
    "direcoes_16",
    "16-point compass directions",
    "Indicate direction with more precision than an eight-point compass rose.",
    "Ask which direction.",
    "16-point compass rose."
  ],
  [
    "comodos",
    "Rooms in the house",
    "Choose a room to search in or associate with a topic.",
    "Ask which room.",
    "Laboratory construction."
  ],
  [
    "prioridade",
    "Priority",
    "Order what to do first.",
    "Ask what the priority is.",
    "Laboratory construction."
  ]
];
 const labels={
  "SIM": "YES",
  "REFORMULE": "REPHRASE",
  "NÃO": "NO",
  "AGORA NÃO": "NOT NOW",
  "SIM forte": "Strong yes",
  "sim": "yes",
  "neutro": "neutral",
  "não": "no",
  "NÃO forte": "Strong no",
  "Segunda": "Monday",
  "Terça": "Tuesday",
  "Quarta": "Wednesday",
  "Quinta": "Thursday",
  "Sexta": "Friday",
  "Sábado": "Saturday",
  "Domingo": "Sunday",
  "Fev": "Feb",
  "Abr": "Apr",
  "Mai": "May",
  "Ago": "Aug",
  "Set": "Sep",
  "Out": "Oct",
  "Dez": "Dec",
  "Madrugada": "Early hours",
  "Manhã": "Morning",
  "Tarde": "Afternoon",
  "Noite": "Night",
  "Nova": "New",
  "Crescente": "Waxing crescent",
  "Quarto cresc.": "First quarter",
  "Gibosa cresc.": "Waxing gibbous",
  "Cheia": "Full",
  "Gibosa ming.": "Waning gibbous",
  "Quarto ming.": "Last quarter",
  "Minguante": "Waning crescent",
  "Vermelho": "Red",
  "Laranja": "Orange",
  "Amarelo": "Yellow",
  "Verde": "Green",
  "Azul": "Blue",
  "Anil": "Indigo",
  "Violeta": "Violet",
  "Raiz": "Root",
  "Sacral": "Sacral",
  "Plexo solar": "Solar plexus",
  "Cardíaco": "Heart",
  "Laríngeo": "Throat",
  "Frontal": "Third eye",
  "Coronário": "Crown",
  "Terra": "Earth",
  "Água": "Water",
  "Fogo": "Fire",
  "Ar": "Air",
  "Calma": "Calm",
  "Alegria": "Joy",
  "Tristeza": "Sadness",
  "Raiva": "Anger",
  "Medo": "Fear",
  "Cansaço": "Fatigue",
  "Ansiedade": "Anxiety",
  "Confiança": "Confidence",
  "Baixa": "Low",
  "Média": "Medium",
  "Alta": "High",
  "+ positivo": "+ positive",
  "0 neutro": "0 neutral",
  "− negativo": "− negative",
  "Cabeça": "Head",
  "Enxaqueca": "Migraine",
  "Sinusite": "Sinusitis",
  "Tensão": "Tension",
  "Visão": "Vision",
  "Audição": "Hearing",
  "Dentes": "Teeth",
  "Pescoço": "Neck",
  "Garganta": "Throat",
  "Tireoide": "Thyroid",
  "Cervical": "Cervical spine",
  "Tórax": "Chest",
  "Coração": "Heart",
  "Pulmão": "Lung",
  "Pressão": "Pressure",
  "Costelas": "Ribs",
  "Abdômen": "Abdomen",
  "Estômago": "Stomach",
  "Fígado": "Liver",
  "Vesícula": "Gallbladder",
  "Intestino": "Intestine",
  "Pâncreas": "Pancreas",
  "Pelve": "Pelvis",
  "Rins": "Kidneys",
  "Bexiga": "Bladder",
  "Quadril": "Hip",
  "Ginecológico": "Gynecological",
  "Próstata": "Prostate",
  "Coluna": "Spine",
  "Lombar": "Lumbar",
  "Dorsal": "Thoracic",
  "Ciático": "Sciatic",
  "Braços": "Arms",
  "Ombro": "Shoulder",
  "Cotovelo": "Elbow",
  "Punho e mão": "Wrist and hand",
  "Pernas": "Legs",
  "Joelho": "Knee",
  "Tornozelo": "Ankle",
  "Pé": "Foot",
  "Circulação": "Circulation",
  "Geral": "General",
  "Imunidade": "Immunity",
  "Sono": "Sleep",
  "Estresse": "Stress",
  "Hormônios": "Hormones",
  "Pele": "Skin",
  "Movimento": "Movement",
  "Ossos": "Bones",
  "Músculos": "Muscles",
  "Articulações": "Joints",
  "Veias": "Veins",
  "Sangue": "Blood",
  "Linfa": "Lymph",
  "Respiração": "Breathing",
  "Pulmões": "Lungs",
  "Vias aéreas": "Airways",
  "Digestão": "Digestion",
  "Intestino fino": "Small intestine",
  "Intestino grosso": "Large intestine",
  "Controle": "Control",
  "Cérebro": "Brain",
  "Nervos": "Nerves",
  "Olhos": "Eyes",
  "Defesa": "Defense",
  "Vitaminas": "Vitamins",
  "Minerais": "Minerals",
  "Ferro": "Iron",
  "Cálcio": "Calcium",
  "Magnésio": "Magnesium",
  "Zinco": "Zinc",
  "Potássio": "Potassium",
  "Sódio": "Sodium",
  "Selênio": "Selenium",
  "Iodo": "Iodine",
  "Corpo": "Body",
  "Saúde": "Health",
  "Energia": "Energy",
  "Alimentação": "Nutrition",
  "Mente": "Mind",
  "Foco": "Focus",
  "Memória": "Memory",
  "Estudo": "Study",
  "Decisões": "Decisions",
  "Relações": "Relationships",
  "Família": "Family",
  "Amor": "Love",
  "Amigos": "Friends",
  "Colegas": "Colleagues",
  "Recursos": "Resources",
  "Dinheiro": "Money",
  "Casa": "Home",
  "Carreira": "Career",
  "Projetos": "Projects",
  "Passado": "Past",
  "Presente": "Present",
  "Futuro": "Future",
  "Física": "Physical",
  "Emocional": "Emotional",
  "Mental": "Mental",
  "Espiritual": "Spiritual",
  "Primavera": "Spring",
  "Verão": "Summer",
  "Outono": "Autumn",
  "Inverno": "Winter",
  "Áries": "Aries",
  "Touro": "Taurus",
  "Gêmeos": "Gemini",
  "Câncer": "Cancer",
  "Leão": "Leo",
  "Virgem": "Virgo",
  "Libra": "Libra",
  "Escorpião": "Scorpio",
  "Sagitário": "Sagittarius",
  "Capricórnio": "Capricorn",
  "Aquário": "Aquarius",
  "Peixes": "Pisces",
  "Sol": "Sun",
  "Lua": "Moon",
  "Mercúrio": "Mercury",
  "Vênus": "Venus",
  "Marte": "Mars",
  "Júpiter": "Jupiter",
  "Saturno": "Saturn",
  "Sala": "Living room",
  "Cozinha": "Kitchen",
  "Quarto": "Bedroom",
  "Banheiro": "Bathroom",
  "Corredor": "Hallway",
  "Escritório": "Office",
  "Garagem": "Garage",
  "Quintal": "Yard",
  "Varanda": "Porch",
  "Despensa": "Pantry",
  "Urgente": "Urgent",
  "Hoje": "Today",
  "Esta semana": "This week",
  "Este mês": "This month",
  "Depois": "Later",
  "Deixe": "Leave it"
};
 const charts=new Map(rows.map(([id,nome,para_que,como_usar,fonte,nota])=>[id,{nome,para_que,como_usar,fonte,nota}]));
 const groups={'Perguntas':'Questions','Medidas':'Measures','Tempo':'Time','Lugar':'Place','Símbolos':'Symbols','Vibração':'Vibration','Corpo':'Body','Vida':'Life','Meus gráficos':'My charts'};
 const conf={'baixa':'low','média-baixa':'medium-low','média':'medium','alta':'high'};
 const direction={'L':'E','O':'W','SO':'SW','NO':'NW','SSO':'SSW','OSO':'WSW','ONO':'WNW','NNO':'NNW'};
 const notes={'Dó':'C','Ré':'D','Mi':'E','Fá':'F','Sol':'G','Lá':'A','Si':'B'};
 const bodyWarning='Organizational chart from dowsing tradition. It cannot diagnose or replace a consultation: a pendulum does not detect illness (blind tests do not exceed chance). Actual symptoms require medical attention.';
 const warning='Traditional practice, treated here as tradition. Controlled studies show that pendulum movement responds to small involuntary movements of the holder (the ideomotor effect), and blind dowsing tests do not exceed chance. The Laboratory provides charts and, optionally, measures your performance against chance.';
 const en=()=>window.LabI18n?.lang==='en';
 const builtin=g=>!!g&&charts.has(g.id);
 const field=(g,key)=>{const value=g?.[key]??'';if(!en()||!builtin(g))return value;if(key==='nota'&&value&&['corpo_regioes','corpo_regioes_rosa','corpo_sistemas','vitaminas_minerais'].includes(g.id))return bodyWarning;return charts.get(g.id)[key]??value;};
 const label=(g,value)=>{if(!en()||!builtin(g))return value;if(g.id==='notas')return notes[value]??value;if(g.id==='direcoes'||g.id==='direcoes_16')return direction[value]??value;return Object.hasOwn(labels,value)?labels[value]:value;};
 const group=value=>en()?(groups[value]??value):value;
 const confidence=value=>en()?(conf[value]??value):value;
 // SVG transformation touches only display text, never sector paths, order, IDs or stored data.
 function svg(g,original){
   if(!en()||!builtin(g)||typeof original!=='string')return original;
   const doc=new DOMParser().parseFromString(original,'image/svg+xml');
   const root=doc.documentElement;
   if(root.localName!=='svg'||doc.querySelector('parsererror'))return original;
   root.setAttribute('aria-label',field(g,'nome'));
   for(const el of root.querySelectorAll('text')){
     const before=el.textContent;
     let after=label(g,before);
     if(before==='foto do')after='client';
     if(before==='consulente')after='photo';
     if(g.id==='bovis'&&before==='6500 (referência citada)')after='6500 (cited reference)';
     if(after===before)continue;
     el.textContent=after;
     // Do not expand beyond the original estimated text footprint.
     const fs=Number(el.getAttribute('font-size'));
     if(Number.isFinite(fs)&&fs>0&&after.length>before.length)
       el.setAttribute('font-size',String(Math.round(fs*before.length/after.length*100)/100));
   }
   return new XMLSerializer().serializeToString(root);
 }
 return {rows,labels,charts,groups,conf,direction,notes,builtin,field,label,group,confidence,warning,bodyWarning,svg};
})();
