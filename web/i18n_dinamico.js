/* Localize presentation only. The canonical Portuguese payload, IDs, exports and seals remain untouched. */
'use strict';
window.LabDynamicLocale=(()=>{
 const exact=new Map(Object.entries({
 'descansado':'rested','normal':'normal','cansado':'tired','exausto':'exhausted',
 'aberto':'open','completo':'complete','incompleto':'incomplete','completa':'complete','incompleta':'incomplete',
 'cores':'Colors','formas':'Shapes','direcoes':'Directions','numeros':'Numbers',
 'Vermelho':'Red','Azul':'Blue','Verde':'Green','Amarelo':'Yellow','Roxo':'Purple',
 'Círculo':'Circle','Quadrado':'Square','Triângulo':'Triangle','Losango':'Diamond','Estrela':'Star',
 'Cima':'Up','Direita':'Right','Baixo':'Down','Esquerda':'Left',
 'Cruz':'Cross','Ondas':'Waves','Cartas de Zener':'Zener cards','Dado':'Die',
 'Grade 6×10 (cartela)':'6×10 grid (card)','Colmeia hexagonal':'Hexagonal honeycomb','Pirâmide':'Pyramid',
 'Pirâmide invertida':'Inverted pyramid','Diamante (losango)':'Diamond (rhombus)','Triângulo':'Triangle',
 'Círculo (relógio)':'Circle (clock)','Anéis concêntricos':'Concentric rings','Espiral':'Spiral','Fibonacci (áurea)':'Fibonacci (golden ratio)',
 'Onda senoidal':'Sine wave','Ampulheta':'Hourglass','Dispersão orgânica':'Organic scatter','Retângulo (6×10 esticado)':'Rectangle (stretched 6×10)',
 'Círculo em 3 anéis':'Circle in 3 rings','Hexágono (5-6-7-8-9-8-7-6-5)':'Hexagon (5-6-7-8-9-8-7-6-5)',
 'Pentágono (6-8-10-12-14-10)':'Pentagon (6-8-10-12-14-10)','Quadrado fixo (8×8)':'Fixed square (8×8)',
 'Natural (1→60)':'Natural (1→60)','Reversa (60→1)':'Reverse (60→1)','Pares primeiro, ímpares depois':'Even first, then odd',
 'Por frequência (mais saídas primeiro)':'Frequency (most frequent first)','Por atraso (mais tempo sem sair primeiro)':'Delay (longest since last draw first)',
 'Zigue-zague':'Zigzag','Espelhada (do meio pra fora)':'Mirrored (center outward)','Primos primeiro':'Primes first','Fibonacci primeiro':'Fibonacci first',
 'Agrupada por terminação':'Grouped by final digit','Aleatória (embaralhada, com semente)':'Random (seeded shuffle)',
 'Sorteio do programa (6 de 60, trancado antes)':'Program draw (6 of 60, sealed beforehand)',
 'Passado às cegas (um concurso real escondido)':'Blind historical draw (hidden actual draw)',
 'Pitagórica (A=1 … I=9, J=1 …)':'Pythagorean (A=1 … I=9, J=1 …)','Caldeia (sem o 9 nas letras)':'Chaldean (no 9 for letters)',
 'pêndulo':'pendulum','varetas':'rods','só intuição (sem instrumento)':'intuition only (no instrument)','dedo sobre o gráfico':'finger over chart',
 'igual ao acaso':'compatible with chance','diferença detectável (a confirmar em dados novos)':'detectable difference (confirm with new data)',
 'Acima da faixa do acaso. Confirme com blocos novos antes de acreditar.':'Above the chance range. Confirm with new blocks.',
 'Abaixo da faixa do acaso.':'Below the chance range.',
 'Dentro da faixa do acaso: por enquanto, igual a chutar.':'Within the chance range: currently compatible with guessing.',
 'acima da faixa de quem só chuta':'above the chance range','abaixo da faixa de quem só chuta':'below the chance range',
 'dentro da faixa de quem só chuta (igual ao acaso)':'within the chance range (compatible with chance)',
 'Visitante não grava. Escolha um perfil para treinar.':'Guest does not save records. Select a profile to train.',
 'perfil desconhecido':'Unknown profile','modo desconhecido':'Unknown mode','m e tamanho precisam ser números':'m and block size must be numbers',
 'Marque de 1 a 30 dezenas por jogo (o padrão é 10).':'Select 1–30 numbers per draw (default 10).',
 'Estresse de 1 a 5 (ou deixe em branco).':'Stress must be 1–5 (or leave blank).',
 'Já existe um bloco aberto. Termine ou feche como incompleto antes de começar outro.':'A block is already open. Finish it or close it as incomplete before starting another.',
 'Não há concursos passados novos suficientes para este perfil.':'There are not enough unused historical draws for this profile.',
 'formato ou ordem desconhecidos':'Unknown layout or order','Nenhum bloco aberto.':'No open block.','tentativa não existe':'Attempt does not exist',
 'Esta tentativa já foi selada; depois de selado não dá para trocar.':'This attempt has already been sealed and cannot be changed.',
 'Sele as tentativas na ordem.':'Seal attempts in order.','Mande a lista de dezenas marcadas.':'Provide the selected numbers.',
 'Dezena repetida.':'Duplicate number.','Dezenas de 1 a 60.':'Numbers must be between 1 and 60.',
 'Confiança de 1 a 5.':'Confidence must be 1–5.','tempo inválido':'Invalid time','Diga em qual formato e ordem você marcou.':'Specify the layout and order used.',
 'Selo de alvo inconsistente; tentativa não gravada.':'Inconsistent target seal; attempt not saved.',
 'Só dá para revisar tentativa já revelada.':'Only revealed attempts can be reviewed.',
 'O bloco ainda está aberto.':'The block is still open.','bloco não encontrado':'Block not found','Tipos simples: zener ou dado.':'Simple types: Zener or die.',
 'No modo por regiões, toda linha precisa ter o formato  Região: item, item, item.':'In region mode, each line must follow Region: item, item, item.',
 'Cada região precisa de um nome e de ao menos um item.':'Each region requires a name and at least one item.',
 'No máximo 12 regiões.':'At most 12 regions.','Mande os rótulos separados por vírgula.':'Provide comma-separated labels.',
 'A forma é leque ou rosa.':'Shape must be fan or rose.','Você já tem 100 gráficos próprios. Arquive alguns.':'You already have 100 custom charts. Archive some.',
 'O gráfico precisa de ao menos 2 posições.':'The chart requires at least two positions.','Instrumento desconhecido.':'Unknown instrument.',
 'O tamanho do bloco é de 5 a 100 tentativas.':'Block size must be 5–100 attempts.',
 'Já existe um teste aberto. Termine ou feche como incompleto antes de começar outro.':'A test is already open. Finish or close it as incomplete before starting another.',
 'Nenhum teste aberto.':'No open test.','Essa tentativa não é a atual (recarregue a tela).':'This is not the current attempt (reload the screen).',
 'O palpite é a posição escolhida no gráfico.':'The guess is the selected chart position.','A confiança vai de 1 a 5.':'Confidence ranges from 1 to 5.',
 'Escreva uma frase com letras.':'Enter a phrase containing letters.','Planeta desconhecido.':'Unknown planet.','Linha desconhecida.':'Unknown line.',
 'Escolha ao menos um elemento.':'Choose at least one element.','A frase é um texto.':'The phrase must be text.',
 'A variação é um número de 0 a 9999.':'Variation must be a number from 0 to 9999.',
 'A biblioteca está cheia (300 itens). Arquive alguns.':'The library is full (300 items). Archive some.','Item não encontrado.':'Item not found.',
 'Pedido inválido: ação, perfil e dados precisam ter o tipo certo.':'Invalid request: action, profile and data must have the correct type.',
 'Esta ação fica no PC (abre o Word, conferência pesada do MCR ou painel do celular).':'This action is available on the PC only (Word, intensive MCR verification or mobile administration).',
 'PIN vinculado a outro perfil.':'PIN belongs to another profile.','Dados inválidos para esta ação.':'Invalid data for this action.',
 'Mande a lista de 6 dezenas.':'Provide a list of six numbers.','Mande seis valores (6, 7, 8 ou 9) de baixo para cima.':'Provide six values (6, 7, 8 or 9), bottom to top.',
 'O manual ainda não foi gerado.':'The manual has not been generated.','Nome e datas precisam ser texto.':'Name and dates must be text.',
 'Dê um nome à cifra.':'Name the cipher.','Cifras demais; apague alguma.':'Too many ciphers; remove one.',
 'Rota desconhecida':'Unknown route','Desligue o acesso atual antes de trocar de perfil.':'Disable current access before changing profiles.',
 'Modalidade desconhecida.':'Unknown modality.','Informe uma hipótese de até 500 caracteres.':'Enter a hypothesis of up to 500 characters.',
 'Resposta já selada; não pode ser alterada.':'Response already sealed; it cannot be changed.',
 'Experimento encerrado ou resposta fora de ordem.':'Experiment closed or response out of order.',
 'Selo inválido: dados alterados.':'Invalid seal: data changed.','Já existe um experimento aberto neste perfil.':'An experiment is already open for this profile.',
 'Identificador inválido.':'Invalid identifier.','Experimento não encontrado.':'Experiment not found.',
 'Sessão encerrada.':'Session ended.','resposta inválida':'Invalid response','O perfil mudou durante a solicitação. Atualize a tela.':'Profile changed during the request. Refresh the screen.',
 'Cifra salva.':'Cipher saved.','Técnica salva.':'Technique saved.','A fonte não tem concurso novo.':'The source has no new draws.',
 'Modo linha: arraste na matriz para desenhar uma linha reta.':'Line mode: drag on the board to draw a straight line.','Modo linha desligado.':'Line mode disabled.',
 'Marque ao menos um método para entrar na composição.':'Select at least one composition method.','O navegador bloqueou a janela de impressão.':'The browser blocked the print window.',
 'Gráfico guardado.':'Chart saved.','Teste fechado como incompleto.':'Test closed as incomplete.',
 'Limpar todas as marcações e linhas?':'Clear all marks and lines?',
 'Treino de percepção e de contas simbólicas. O resultado esperado, enquanto os dados não disserem o contrário, é igual ao acaso. O programa não prevê sorteio, não indica aposta e não promete nada.':'Perception and symbolic calculation training. Unless data indicate otherwise, the expected result is chance. The program does not predict draws, recommend bets or make promises.'
 }));
 for(const [pt,en] of (window.LabSymbolTranslations||[]))exact.set(pt,en);
 for(const [pt,en] of Object.entries({'leque':'fan','rosa':'circle','regua':'scale','régua':'scale','setores estreitos':'narrow sectors','setores largos':'wide sectors','setores médios':'medium sectors','Pêndulo':'Pendulum','Varetas':'Rods','Intuição':'Intuition','Dedo':'Finger'}))exact.set(pt,en);
 for(const [pt,en] of Object.entries({'Formato da mesa':'Board layout','Ordem das dezenas':'Number order','Como você estava':'How you felt','Horário':'Time of day','Estresse (1 a 5)':'Stress (1–5)','Posição no bloco':'Position in block','acima':'above','abaixo':'below','primeira metade':'first half','segunda metade':'second half','manhã':'morning','tarde':'afternoon','noite':'night','madrugada':'early hours'}))exact.set(pt,en);
 const patterns=[
 [/^(Céu|Terra|Trovão|Vento|Água|Fogo|Montanha|Lago) sobre (Céu|Terra|Trovão|Vento|Água|Fogo|Montanha|Lago)$/,(m)=>exact.get(m[1])+' over '+exact.get(m[2])],
 [/^Dezenas \((\d+) por jogo\)$/,(m)=>'Numbers ('+m[1]+' per draw)'],
 [/^Experimento: (cores|formas|direcoes|numeros)$/,(m)=>'Experiment: '+exact.get(m[1])],
 [/^O bloco precisa ter de (\d+) a (\d+) jogos\.$/,(m)=>'Block must contain '+m[1]+'–'+m[2]+' draws.'],
 [/^Este bloco é de (\d+) dezenas por jogo: marque exatamente \d+ \(agora (\d+)\)\.$/,(m)=>'Select exactly '+m[1]+' numbers per draw (currently '+m[2]+').'],
 [/^Um gráfico precisa de (\d+) a (\d+) rótulos \(veio com (\d+)\)\.$/,(m)=>'Chart requires '+m[1]+'–'+m[2]+' labels (received '+m[3]+').'],
 [/^Porta móvel (\d+) indisponível\. Feche outra instância ou altere CELULAR_PORTA\.$/,(m)=>'Mobile port '+m[1]+' unavailable. Close another instance or change CELULAR_PORTA.'],
 [/^Diga como você está: descansado, normal, cansado, exausto$/ ,()=> 'Select how you feel: rested, normal, tired, exhausted.'],
 [/^(\d+): acima da faixa de quem só chuta \((\d+) a (\d+)\)\. Um bloco só não prova nada; confirme com blocos novos\.$/,(m)=>m[1]+': above the chance range ('+m[2]+'–'+m[3]+'). One block is not proof; confirm with new blocks.'],
 [/^(\d+): abaixo da faixa de quem só chuta \((\d+) a (\d+)\)\.$/,(m)=>m[1]+': below the chance range ('+m[2]+'–'+m[3]+').'],
 [/^(\d+): dentro da faixa de quem só chuta \((\d+) a (\d+)\)\. Igual ao acaso na faixa de referência \(compatível, não uma prova de igualdade\)\.$/,(m)=>m[1]+': within the chance range ('+m[2]+'–'+m[3]+'). Compatible with the reference range, not proof of equality.'],
 [/^Limite de (\d+) dezenas\. Tire uma antes\.$/,(m)=>'Limit: '+m[1]+' numbers. Remove one first.'],
 [/^Já são (\d+) dezenas\. Limpe ou clique numa marcada para tirar\.$/,(m)=>'Already '+m[1]+' numbers. Clear or click a selected number to remove it.']
 ];
 const prefixes=[
 ['Gráfico desconhecido: ','Unknown chart: '],['Elemento desconhecido: ','Unknown element: '],['Método desconhecido: ','Unknown method: '],
 ['ação desconhecida: ','Unknown action: '],['O contrato com a numerologia do ASTRAL mudou: ','ASTRAL numerology contract changed: '],
 ['O motor de treino do Tarô não carregou: ','Tarot training engine failed to load: '],['O contrato com o motor do Tarô mudou: ','Tarot engine contract changed: '],
 ['Manual aberto: ','Manual opened: ']
 ];
 function en(value){
  if(typeof value!=='string')return value;
  if(exact.has(value))return exact.get(value);
  for(const [re,fn] of patterns){const m=value.match(re);if(m)return fn(m);}
  for(const [a,b] of prefixes)if(value.startsWith(a))return b+value.slice(a.length);
  return value;
 }
 function text(value){return window.LabI18n?.lang==='en'?en(value):value;}
 return {text,en,exact,patterns,prefixes};
})();
