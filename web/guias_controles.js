/* Guided controls: explicit selectors and bilingual instructions; never click a save/start control. */
'use strict';
window.LabControlGuides={
inicio:[
['#perfil','Perfil|Profile','Selecione quem usará o laboratório. Visitante não registra resultados reais.|Select who will use the laboratory. Guest does not record real results.'],
['#fModo','Tipo de sorteio|Draw type','Escolha geração aleatória local ou passado às cegas. O histórico anterior não revela o alvo.|Choose local random generation or blind historical draws. Previous history does not reveal the target.'],
['#fM','Dezenas|Numbers','Informe entre 1 e 30; o mesmo valor vale para todo o bloco.|Enter 1–30; this value applies to the entire block.'],
['#fTam','Tamanho|Block size','Escolha 5–100 jogos. Amostras curtas têm maior incerteza.|Choose 5–100 draws. Small samples have greater uncertainty.'],
['#fCans','Cansaço|Fatigue','Registre sua condição antes do exercício.|Record your condition before the exercise.'],
['#fEst','Estresse|Stress','Opcional: marque intensidade de 1 a 5; não informar é válido.|Optional: select intensity 1–5; leaving it unspecified is valid.'],
['#fHip','Hipótese|Hypothesis','Digite sua hipótese antes de conhecer os resultados.|Enter your hypothesis before seeing results.'],
['#boxPoder','Referência|Baseline','Compare a média esperada e a quantidade de jogos sugerida.|Compare the expected mean and suggested sample size.'],
['#bIniciar','Começar|Start','Inicia uma sessão real e sela os alvos. O tutorial não aciona este botão.|Starts a real session and seals targets. The tutorial does not activate this button.'],
['#bContinuar','Retomar|Resume','Se houver bloco aberto, continue sem criar outro.|If a block is open, resume it instead of creating another.'],
['#bLetra','Tamanho da fonte|Font size','Alterne entre três tamanhos para melhorar a leitura.|Cycle through three sizes for easier reading.'],
['#bTour','Como funciona?|How does it work?','Abre guias opcionais. Nenhuma aula bloqueia o programa.|Opens optional guides. No lesson blocks the application.'],
['#bAula','Modo aula|Lesson mode','Abra exercícios e acompanhe o XP sem alterar resultados reais.|Open exercises and track XP without changing real results.'],
['#labIdioma','Idioma|Language','Selecione português ou inglês; salve rascunhos antes de trocar.|Select Portuguese or English; save drafts before switching.']],
mesa:[
['#svgMesa','Matriz|Board','Clique ou arraste sobre os números para selecionar; repita para remover.|Click or drag over numbers to select; repeat to remove.'],
['#cMarc','Cor da marca|Mark color','Selecione a cor das próximas marcações.|Choose the color for new marks.'],
['#bLinha','Linha|Line','Ative o desenho de linhas e arraste na matriz. Desative para marcar números.|Enable line drawing and drag on the board. Disable to mark numbers.'],
['#cLinha','Cor da linha|Line color','Escolha a cor do próximo traço.|Choose the color of the next stroke.'],
['#cFundo','Fundo|Background','Muda a cor dos cartões, não os resultados.|Changes card color, not results.'],
['#bLimpar','Limpar|Clear','Remove marcas e traços da matriz atual; não apaga blocos salvos.|Clears marks and strokes on the current board; does not delete saved blocks.'],
['#minis','Miniaturas|Thumbnails','Selecione uma miniatura para alterar a geometria da mesa.|Select a thumbnail to change the board geometry.'],
['#sFormato','Formato|Layout','Alternativa às miniaturas para selecionar a disposição.|Alternative to thumbnails for choosing the layout.'],
['#sOrdem','Ordem|Order','Natural, reversa, frequência ou atraso reorganizam a posição dos números.|Natural, reverse, frequency or delay rearrange number positions.'],
['#grupoTam','Tamanho|Size','P/M/G ajusta os números nos cartões.|S/M/L adjusts the numbers on the cards.'],
['#bExpandir','Expandir|Expand','Amplia a matriz; repita para voltar.|Enlarge the board; repeat to restore it.'],
['#vel','Velocidade|Speed','Ajuste o intervalo de reprodução entre 0,04 e 2 segundos.|Set the playback interval between 0.04 and 2 seconds.'],
['#bPlay','Reproduzir|Play','Exibe os dez jogos anteriores em sequência, sem revelar o alvo.|Displays the ten preceding draws in sequence without revealing the target.'],
['#subL','Painel lateral|Side panel','Alterne entre treino, técnica, chutes e jogos anteriores.|Switch among training, technique, guesses and previous draws.'],
['#sConf','Confiança|Confidence','Com bloco ativo, informe de 1 a 5 antes de selar.|With an active block, enter 1–5 before sealing.','treino'],
['#sNota','Anotação|Note','Registre uma observação opcional antes de revelar.|Record an optional note before revealing.','treino'],
['#bSelar','Selar|Seal','Marque exatamente m números; só sele quando terminar. A tentativa não pode ser alterada.|Mark exactly m numbers; seal only when finished. The attempt cannot be edited.','treino'],
['#bPausa','Pausar|Pause','Suspenda a contagem durante uma pausa; não revela resultados.|Suspend timing during a break; this does not reveal results.','treino'],
['#bProxima','Próxima|Next','Depois da revelação, avance para a próxima tentativa.|After revealing, move to the next attempt.','treino'],
['#bFecharInc','Encerrar incompleto|Close incomplete','Guarda o que foi selado e identifica a interrupção.|Preserves sealed attempts and identifies interruption.','treino'],
['#nSel','Números da técnica|Technique numbers','Revise as dezenas selecionadas ou cole uma lista válida.|Review selected numbers or paste a valid list.','tecnica'],
['#tNome','Nome da técnica|Technique name','Dê um nome identificável à técnica.|Give the technique an identifiable name.','tecnica'],
['#tAlvo','Data alvo|Target date','Registre a data de referência da técnica.|Record the technique reference date.','tecnica'],
['#tFeito','Data de execução|Execution date','Informe quando a técnica foi aplicada.|Enter when the technique was applied.','tecnica'],
['#tDesc','Descrição|Description','Anote procedimento, parâmetros e contexto para reproduzir.|Record procedure, parameters and context for reproduction.','tecnica'],
['#bSalvarT','Salvar técnica|Save technique','Grava a técnica no perfil; revise os campos antes de salvar.|Saves the technique to the profile; review fields before saving.','tecnica'],
['#chAlvo','Concurso alvo|Target draw','Selecione o concurso futuro que será registrado.|Select the future draw to record.','chute'],
['#chNums','Chute|Guess','Selecione ou digite 6–30 dezenas distintas.|Select or type 6–30 distinct numbers.','chute'],
['#chCans','Condição|Condition','Informe cansaço antes de selar.|Enter fatigue before sealing.','chute'],
['#chEst','Estresse|Stress','Informe estresse opcional de 1 a 5.|Enter optional stress from 1 to 5.','chute'],
['#chNota','Nota|Note','Identifique a técnica utilizada antes de selar.|Identify the technique used before sealing.','chute'],
['#bChute','Selar chute|Seal guess','Confirma um registro imutável; não use para editar um anterior.|Confirms an immutable record; do not use it to edit an earlier guess.','chute'],
['#rcConc','Concurso para conferência|Draw to check','Identifique o concurso correspondente ao resultado real.|Identify the draw corresponding to the actual result.','chute'],
['#rcDez','Resultado|Result','Informe as seis dezenas reais e confira a fonte.|Enter the six actual numbers and check the source.','chute'],
['#bColar','Colar resultado|Paste result','Registre apenas resultados confirmados.|Record confirmed results only.','chute'],
['#bFonte','Fonte MCR|MCR source','Atualiza a fonte se a integração estiver disponível.|Updates the source if the integration is available.','chute'],
['#bTodos','Reprodução dos jogos|Draw playback','Veja os dez jogos reais anteriores, sem criar registros.|View the ten preceding actual draws without creating records.','jogos']],
simples:[
['#zTipo','Tipo de treino|Training type','Escolha Zener com cinco símbolos ou dado de seis faces.|Choose Zener with five symbols or a six-sided die.'],
['#zCans','Condição inicial|Initial condition','Informe cansaço antes de começar.|Enter fatigue before starting.'],
['#zHip','Hipótese|Hypothesis','Registre sua hipótese previamente.|Record your hypothesis in advance.'],
['#zIniciar','Começar|Start','Cria um bloco real. Não será acionado pelo tutorial.|Creates a real block. The tutorial will not activate it.'],
['#zConf','Confiança|Confidence','Selecione de 1 a 5 antes de selar.|Select 1–5 before sealing.'],
['#zSelar','Selar|Seal','Confirme símbolo ou face antes da revelação.|Confirm a symbol or face before the reveal.'],
['#zProx','Próxima|Next','Avance depois de observar a revelação.|Advance after observing the reveal.'],
['#zCansFim','Condição final|Final condition','Registre como se sente ao concluir.|Record how you feel on completion.'],
['#zFechar','Fechar|Close','Encerra o bloco completo e mostra o resultado.|Closes the complete block and shows the result.'],
['#zFecharInc','Incompleto|Incomplete','Encerra mantendo o registro das tentativas feitas.|Closes while retaining attempted records.']],
precisao:[
['#aba-precisao','Séries|Series','Leia quantidade, média, faixa esperada e referência do acaso para cada série. Não compare séries diferentes como se fossem iguais.|Read count, mean, expected range and chance baseline for each series. Do not treat different series as equivalent.']],
condicoes:[
['#aba-condicoes','Condições|Conditions','Compare cansaço, estresse, horário e formato com seus tamanhos de amostra. Associação não prova causalidade.|Compare fatigue, stress, time and layout with their sample sizes. Association does not prove causality.'],
['#bPausa20','Pausa guiada|Guided break','Use a pausa opcional de 20 segundos quando desejar descansar a vista.|Use the optional 20-second break to rest your eyes.'],
['#boxVista','Cuidados|Eye comfort','Consulte instruções de pausas e exercícios de conforto, sem substituir atendimento profissional.|Consult break and comfort instructions; these do not replace professional care.']],
contas:[
['#cTexto','Texto|Text','Digite o nome ou palavra que será usada na conta.|Enter the name or word used in the calculation.'],
['#cCifra','Cifra|Cipher','Selecione o sistema de conversão das letras.|Select the letter conversion system.'],
['#cData','Data|Date','Informe a data usada na receita.|Enter the date used by the procedure.'],
['#cConc','Concurso|Draw','Opcional: identifique o concurso de referência.|Optional: identify the reference draw.'],
['#bCalc','Calcular|Calculate','Execute o procedimento e leia cada etapa do resultado.|Run the procedure and read each result step.'],
['#mcNome','Nome da cifra|Cipher name','Identifique sua cifra personalizada.|Name your custom cipher.'],
['#mcMapa','Mapa de letras|Letter mapping','Informe pares letra=valor separados por vírgulas.|Enter letter=value pairs separated by commas.'],
['#bSalvaCifra','Salvar cifra|Save cipher','Guarda a cifra personalizada após validação.|Stores the custom cipher after validation.'],
['#bMedir','Medir técnicas|Evaluate techniques','Compara técnicas com dados históricos e ajuste por múltiplos testes.|Compares techniques with historical data and multiple-testing adjustment.'],
['#mtK','Seleção de contas|Choose calculations','Escolha de uma a três contas para compor a técnica.|Choose one to three calculations to compose the technique.'],
['#mtMap','Mapeamento|Mapping','Escolha como os valores são convertidos em dezenas.|Choose how values are mapped to numbers.'],
['#mtOp','Operação|Operation','Escolha como combinar as contas selecionadas.|Choose how to combine selected calculations.'],
['#mtMedir','Medir técnica|Evaluate technique','Avalia a composição e registra a análise.|Evaluates the composition and records the analysis.'],
['#nmNome','Nome de registro|Registered name','Informe o nome para o cálculo numerológico.|Enter the name for the numerology calculation.'],
['#nmNasc','Nascimento|Birth date','Informe a data conforme o campo.|Enter the date in the field.'],
['#nmHoje','Data de referência|Reference date','Opcional: escolha o dia para o cálculo pessoal.|Optional: choose a day for the personal calculation.'],
['#nmCalc','Calcular numerologia|Calculate numerology','Mostra os valores e as etapas; não demonstra previsão.|Shows values and steps; does not establish prediction.'],
['#nmMedir','Medir numerologia|Evaluate numerology','Compara os recortes pessoais com o acaso.|Compares personal subsets with chance.'],
['#mcExp','Exportar MCR|Export to MCR','Gera a tabela de integração na pasta SAIDA.|Generates the integration table in the SAIDA folder.'],
['#mcConf','Conferir MCR|Check with MCR','Executa a conferência externa quando o motor está disponível.|Runs external verification when the engine is available.']],
simbolos:[
['#subSim','Subáreas|Subareas','Escolha intenção, sigilo, Cabala, runas, I Ching ou formas sagradas.|Choose intention, sigil, Kabbalah, runes, I Ching or sacred geometry.'],
['#miFrase','Intenção|Intention','Digite sua frase para a construção simbólica.|Enter your phrase for symbolic construction.','intencao'],
['#miInt','Conceito|Concept','Escolha o conceito principal ou deixe a análise identificar pela frase.|Choose the main concept or let the analysis infer it from the phrase.','intencao'],
['#miCont','Contorno|Outline','Selecione onda ou círculo, conforme a composição.|Select wave or circle for the composition.','intencao'],
['#miBtn','Desenhar|Draw','Gere a figura calculada pela receita.|Generate the shape calculated by the procedure.','intencao'],
['#ssFrase','Palavras|Words','Digite as palavras que serão sobrepostas.|Enter the words to overlay.','sigilos'],
['#ssForma','Forma|Shape','Ajuste a estrutura da composição de monogramas.|Adjust the structure of the monogram composition.','sigilos'],
['#ssBtn','Desenhar palavras|Draw words','Gere e compare os monogramas.|Generate and compare monograms.','sigilos'],
['#cbTxt','Texto para Cabala|Kabbalah text','Digite palavra ou frase para transliteração e soma.|Enter a word or phrase for transliteration and summation.','cabala'],
['#cbTrad','Tradição|Tradition','Selecione o sistema apresentado; confira os resultados e fontes.|Select the displayed system; review results and sources.','cabala'],
['#cbBtn','Converter|Convert','Mostra letras, soma e desenhos associados.|Shows letters, sum and associated drawings.','cabala'],
['#rsTxt','Palavras em runas|Rune words','Digite até três palavras para a composição.|Enter up to three words for the composition.','runas'],
['#rsModo','Montagem|Assembly','Escolha resumo ou sequência de runas.|Choose a summary or sequence of runes.','runas'],
['#rsBtn','Montar|Assemble','Gera o sigilo e permite consultar as fichas.|Generates the sigil and allows reference-card consultation.','runas'],
['#rnQ','Quantidade|Count','Defina quantas runas serão sorteadas.|Set how many runes to draw.','runas'],
['#rnBtn','Sortear|Draw runes','Realiza o sorteio simbólico.|Performs the symbolic draw.','runas'],
['#icPerg','Pergunta|Question','Opcional: formule sua pergunta sem gravá-la.|Optional: formulate your question without storing it.','iching'],
['#icPasso','Palpite da linha|Line guess','Escolha inteira ou partida antes do lançamento, ou pule o palpite.|Choose solid or broken before tossing, or skip the guess.','iching'],
['#icJogar','Moedas|Coins','Jogue três moedas por linha, de baixo para cima, até seis linhas.|Toss three coins per line, bottom to top, until six lines are formed.','iching'],
['#icNovo','Recomeçar|Restart','Inicia uma nova consulta; anote resultados anteriores se necessário.|Starts a new consultation; note earlier results if needed.','iching'],
['#gmForma','Forma geométrica|Geometric shape','Escolha a figura desejada entre as receitas disponíveis.|Choose the desired shape among available procedures.','geometria'],
['#gmCam','Camadas|Layers','Ajuste as camadas quando a figura permitir.|Adjust layers when the shape supports them.','geometria'],
['#gmGer','Gerar figura|Generate shape','Desenha a construção geométrica pela fórmula.|Draws the geometric construction using its formula.','geometria']],
sigilos:[
['#subSgm','Subáreas|Subareas','Navegue entre criar, padrões, comparação, biblioteca, fontes e motor antigo.|Navigate among create, presets, comparison, library, sources and legacy engine.'],
['#s2Frase','Frase|Phrase','Escolha intenção pronta ou digite a frase desejada.|Select a preset intention or enter the phrase.','criar'],
['#s2Vog','Vogais|Vowels','Defina se as vogais participam da redução das letras.|Set whether vowels participate in letter reduction.','criar'],
['#s2Fus','Fusão|Fusion','Alterne a fusão de componentes quando a receita permitir.|Toggle component fusion when supported by the recipe.','criar'],
['#s2Aux','Auxiliares|Auxiliary elements','Escolha se elementos auxiliares entram no desenho.|Choose whether auxiliary elements enter the drawing.','criar'],
['#s2Mono','Monocromático|Monochrome','Alterna a apresentação sem prometer mudança de eficácia espiritual.|Changes presentation without claiming a change in spiritual effectiveness.','criar'],
['#s2Gerar','Quatro métodos|Four methods','Gera candidatos com a mesma frase e opções; examine receita, camadas, animação e exportação.|Generates candidates from the same phrase and options; inspect recipe, layers, animation and export.','criar'],
['#s2Json','Exportar módulos|Export modules','Baixe JSON para reproduzir parâmetros da composição.|Download JSON to reproduce composition parameters.','criar'],
['#sgmCorpo','Padrões|Presets','Escolha uma intenção pronta para examinar exemplos de cada método.|Choose a preset intention to examine examples of each method.','prontos'],
['#sgmCorpo','Comparação|Comparison','Compare indicadores gráficos, reprodutibilidade e privacidade; não são medidas de eficácia espiritual.|Compare visual indicators, reproducibility and privacy; these are not measures of spiritual effectiveness.','comparar'],
['#sgmCorpo','Biblioteca|Library','Consulte itens salvos; abra ou arquive somente quando desejar.|Consult saved items; open or archive only when desired.','biblioteca'],
['#sgmCorpo','Fontes|Sources','Leia métodos, tradições e contexto de origem.|Read methods, traditions and source context.','fontes'],
['#sgmFrase','Motor antigo|Legacy engine','Mantenha acesso à construção anterior para reproduzir receitas legadas.|Retain access to the earlier generator to reproduce legacy procedures.','v1'],
['#sgmMet','Método legado|Legacy method','Selecione o método de composição do motor anterior.|Select the composition method from the earlier engine.','v1'],
['#sgmVar','Variação|Variation','Informe o índice da variação para reproduzir um desenho.|Enter the variation index to reproduce a drawing.','v1'],
['#sgmGerar','Desenhar legado|Legacy drawing','Gere o resultado antes de editar a biblioteca.|Generate the result before editing the library.','v1']],
pendulo:[
['#subPnm','Subáreas|Subareas','Alterne entre gráficos, montagem, teste, comparação, resultados e fontes.|Switch among charts, builder, test, comparison, results and sources.'],
['#pnmVer','Visualização|Preview','Escolha um gráfico e veja os setores e a referência esperada.|Choose a chart and view sectors and the expected baseline.','graficos'],
['#pnmClaro','Fundo|Background','Ative fundo claro para impressão.|Enable a light background for printing.','graficos'],
['#pnmBaixa','SVG|SVG','Exporte o gráfico em formato vetorial.|Export the chart in vector format.','graficos'],
['#pnmImp','Imprimir|Print','Abre o diálogo de impressão do sistema.|Opens the system print dialog.','graficos'],
['#pnmTestar','Testar gráfico|Test chart','Leva o gráfico selecionado ao teste cego.|Takes the selected chart to the blind test.','graficos'],
['#pmNome','Nome|Name','Identifique o gráfico que será montado.|Name the chart to be built.','montar'],
['#pmForma','Forma|Shape','Escolha leque ou rosa circular.|Choose fan or circular rose.','montar'],
['#pmFoto','Imagem central|Central image','Opcional: escolha uma imagem para o centro.|Optional: choose an image for the center.','montar'],
['#pmRot','Rótulos|Labels','Digite posições separadas por vírgula ou linha.|Enter positions separated by comma or line.','montar'],
['#pmExLista','Exemplo lista|List example','Carrega um exemplo de rótulos, sem salvar.|Loads example labels without saving.','montar'],
['#pmExReg','Exemplo regiões|Region example','Carrega um modelo de regiões, sem salvar.|Loads a region model without saving.','montar'],
['#pmPrev','Prévia|Preview','Confira o gráfico antes de guardar.|Review the chart before saving.','montar'],
['#pmSalvar','Guardar|Save','Salva o gráfico no perfil após a conferência.|Saves the chart to the profile after review.','montar'],
['#ptGraf','Gráfico|Chart','Escolha o instrumento gráfico do teste.|Choose the chart for the test.','teste'],
['#ptInst','Instrumento|Instrument','Identifique o instrumento utilizado.|Identify the instrument used.','teste'],
['#ptTam','Tentativas|Attempts','Escolha 5–100 tentativas antes de começar.|Choose 5–100 attempts before starting.','teste'],
['#ptHip','Hipótese|Hypothesis','Registre a hipótese antes da coleta.|Record the hypothesis before collection.','teste'],
['#ptIniciar','Começar teste|Start test','Cria o teste e sela alvos. Não será acionado pelo guia.|Creates the test and seals targets. The guide will not activate it.','teste'],
['#pnConf','Confiança|Confidence','Opcional: informe 1–5 antes de selar.|Optional: enter 1–5 before sealing.','teste'],
['#pnSelar','Selar palpite|Seal guess','Confirme sua posição antes de revelar.|Confirm your position before revealing.','teste'],
['#pnFechar','Encerrar|Close','Registra interrupção sem apagar tentativas feitas.|Records interruption without deleting completed attempts.','teste'],
['#pnmCorpo','Comparar|Compare','Compare número de posições, largura e amostra necessária.|Compare position count, width and required sample size.','comparar'],
['#pnmCorpo','Resultados|Results','Consulte testes por gráfico e instrumento; considere o tamanho da amostra.|Consult tests by chart and instrument; consider sample size.','resultados'],
['#pnmCorpo','Fontes|Sources','Leia contexto tradicional, construção e limites do teste.|Read traditional context, construction and test limitations.','sobre']],
blocos:[
['#aba-blocos','Lista de blocos|Block list','Selecione um bloco registrado para ver detalhes; se estiver vazio, realize um treino primeiro.|Select a recorded block for details; if empty, complete a training session first.'],
['#detalhe','Detalhes|Details','Leia placar, estado e referência. Blocos incompletos continuam no histórico.|Read score, status and baseline. Incomplete blocks remain in history.']],
experimentos:[
['#expModo','Modalidade|Modality','Escolha cores, formas, direções ou números.|Choose colors, shapes, directions or numbers.'],
['#expN','Tentativas|Attempts','Defina 10–1.000 antes de fixar o plano.|Set 10–1,000 before locking the plan.'],
['#expH','Hipótese|Hypothesis','Registre a hipótese que será testada.|Record the hypothesis to be tested.'],
['#expForm button','Fixar plano|Lock plan','Inicia sessão real, sem feedback intermediário; não será acionado pelo tutorial.|Starts a real session without intermediate feedback; the tutorial will not activate it.'],
['#expAtivo','Resposta|Response','Escolha uma opção em cada tentativa. O alvo fica oculto até encerrar.|Choose an option per attempt. The target remains hidden until closing.'],
['#expC','Confiança|Confidence','Declare confiança de 0 a 100% antes da resposta.|Declare confidence from 0 to 100% before answering.'],
['#expParar','Interromper|Stop','Encerra como incompleto; não interpreta como teste confirmatório completo.|Closes as incomplete; it is not interpreted as a completed confirmatory test.'],
['#expAnterior','Anterior|Previous','Volte uma página no histórico.|Go back one history page.'],
['#expMais','Mais antigos|Older','Avance para registros antigos.|Go to older records.'],
['#expDetalhe','Detalhe|Details','Consulte taxa de acertos, intervalo e selo quando disponíveis.|Review hit rate, interval and seal when available.'],
['#expExport','Exportar|Export','Baixe protocolo e revelação para verificação independente.|Download the protocol and revealed targets for independent verification.']],
aprendizado:[
['#aba-aprendizado','Grafo|Graph','Observe nós, arestas e episódios; se a integração estiver ausente, utilize os recursos locais.|Review nodes, edges and episodes; if integration is unavailable, use local features.'],
['#boxLig','Relações|Relationships','Examine o que o uso reforçou ou enfraqueceu sem confundir peso com prova.|Examine relationships strengthened or weakened by use without equating weight with proof.']],
'historico-local':[
['#bCelular','Acesso móvel|Mobile access','No PC, abra o diálogo Celular e ative o PIN. No telefone, entre pelo endereço ou QR usando a mesma rede privada.|On the PC, open Mobile and enable the PIN. On the phone, use the address or QR on the same private network.'],
['#hlAtualizar','Sincronizar|Sync','Busca os resumos recentes do perfil autorizado no PC.|Fetches recent summaries for the authorized PC profile.'],
['#hlExportar','Exportar JSON|Export JSON','Salva uma cópia local para preservar os resumos.|Saves a local copy to retain summaries.'],
['#hlLimpar','Limpar cópia|Clear copy','Remove apenas a cópia do perfil neste navegador, após confirmação.|Removes only this profile’s copy in this browser, after confirmation.'],
['#hlSair','Sair|Sign out','No telefone, revoga a sessão móvel; exige novo PIN para entrar.|On the phone, revokes the mobile session; a new PIN is required to enter.']]
};

// Supplementary coverage for conditional and generated controls discovered in the source audit.
Object.entries({
 inicio:[
 ['#navCompacta','Menu compacto|Compact menu','Escolha qualquer área no celular; o menu substitui as abas largas.|Choose any area on mobile; this menu replaces the wide tabs.'],
 ['#abas','Abas|Tabs','Clique na área desejada para trabalhar diretamente, sem aulas obrigatórias.|Select the desired area to work directly, without mandatory lessons.'],
 ['#bContinuarS','Retomar Zener/dado|Resume Zener/die','Continua o bloco simples que já está aberto.|Resumes the simple block already open.']],
 mesa:[
 ['#bIr','Ir ao início|Go to Home','Sem bloco ativo, abra a configuração do próximo bloco.|Without an active block, open the next block setup.','treino'],
 ['#ladoCorpo [data-pj]','Jogo anterior|Previous draw','Exibe um dos jogos de referência na matriz, sem alterar o alvo.|Displays one reference draw on the board without changing the target.','treino'],
 ['#sCansFim','Cansaço final|Final fatigue','Informe a condição após concluir o bloco.|Enter your condition after completing the block.','treino'],
 ['#bFechar','Fechar completo|Close completed block','Finaliza o bloco após todas as tentativas e mostra o resultado.|Finalizes the block after all attempts and shows results.','treino'],
 ['#sCansFim2','Condição ao interromper|Condition on interruption','Registre a condição ao encerrar antes do planejado.|Record your condition when ending before the planned count.','treino'],
 ['#listaT [data-ab]','Abrir técnica|Open technique','Carrega os números da técnica salva na matriz.|Loads saved technique numbers on the board.','tecnica'],
 ['#listaT [data-ar]','Arquivar técnica|Archive technique','Retira a técnica da lista ativa; use apenas quando desejar.|Removes the technique from the active list; use only when intended.','tecnica'],
 ['#listaC [data-arq]','Arquivar chute|Archive guess','Arquiva o item; não altera o registro selado.|Archives the item; does not alter its sealed record.','chute'],
 ['#ladoCorpo [data-d]','Jogo individual|Individual draw','Exibe apenas o jogo escolhido na matriz.|Displays only the selected draw on the board.','jogos']],
 simples:[
 ['#aba-simples [data-v]','Resposta|Response','Escolha o símbolo ou número da tentativa atual antes de selar.|Choose the current attempt’s symbol or number before sealing.'],
 ['#zCansFim2','Cansaço ao interromper|Fatigue on interruption','Informe a condição final do bloco incompleto.|Enter the final condition of the incomplete block.']],
 contas:[['#nmPart','Partículas do nome|Name particles','Define se partículas como da, de, do e e entram no cálculo.|Controls whether name particles such as da, de, do and e count in the calculation.']],
 simbolos:[['#aba-simbolos [data-chute]','Escolher linha|Choose line','Escolha linha inteira, partida ou sem palpite antes das moedas.|Choose solid, broken or no guess before the coin toss.','iching']],
 sigilos:[
 ['#s2Fin','Intenção pronta|Preset intention','Escolha uma intenção de exemplo ou Escrever a minha para usar uma frase própria.|Choose a preset or Write my own to use a custom phrase.','criar'],
 ['#s2Modo','Segmentação|Segmentation','Compare conceitos semânticos, palavras literais ou a composição combinada.|Compare semantic concepts, literal words or combined composition.','criar'],
 ['#s2Comp','Complexidade|Complexity','Ajuste a densidade visual do desenho; isso não altera o valor espiritual comprovado.|Adjust visual density; this does not establish spiritual effectiveness.','criar'],
 ['#s2Rec','Receita|Procedure','Selecione a regra de composição integrada ou use a associada à intenção.|Select the integrated composition procedure or use the intention default.','criar'],
 ['#s2Mol','Molde|Template','Escolha a estrutura geométrica externa que organiza os módulos.|Choose the outer geometric structure organizing the modules.','criar'],
 ['#s2Pla','Planeta|Planet','Escolha o quadrado planetário tradicional que fornece a matriz.|Choose the traditional planetary square that provides the matrix.','criar'],
 ['#s2Cont','Contorno|Outline','Escolha círculo, onda ou padrão da intenção.|Choose circle, wave or intention default.','criar'],
 ['#s2Nuc','Núcleo|Core','Escolha automático, letra-síntese ou monograma principal.|Choose automatic, synthesis letter or main monogram.','criar'],
 ['#s2Geo','Geometria|Geometry','Escolha a geometria associada à intenção ou à redução simbólica da frase.|Choose geometry associated with intention or symbolic phrase reduction.','criar'],
 ['#s2Var','Variações|Variations','Selecione 1, 3, 5 ou 10 candidatos a avaliar pela composição gráfica.|Select 1, 3, 5 or 10 candidates to evaluate visually.','criar'],
 ['#s2Roda','Padrão da roda|Wheel pattern','Escolha a disposição das letras no método de roda.|Choose letter arrangement in the wheel method.','criar'],
 ['#s2Qp','Receita do quadrado|Square procedure','Selecione o método de percurso do quadrado planetário.|Select the planetary-square path method.','criar'],
 ['.s2Mot','Motores da composição|Composition engines','Marque ao menos um motor que contribui para a composição integrada.|Select at least one engine contributing to integrated composition.','criar'],
 ['#s2Res [data-rec]','Ver receita|View procedure','Abre a sequência de construção do candidato correspondente.|Opens the construction sequence of the corresponding candidate.','criar'],
 ['#s2Res [data-cams]','Ver camadas|View layers','Mostra os controles de visibilidade das camadas.|Shows layer visibility controls.','criar'],
 ['#s2Res [data-cam]','Visibilidade|Visibility','Marque ou desmarque uma camada para inspecioná-la; o resultado salvo não muda.|Toggle a layer to inspect it; the saved result does not change.','criar'],
 ['#s2Res [data-anim]','Animação|Animation','Reproduz a construção por etapas.|Plays the construction in stages.','criar'],
 ['#s2Res [data-bx="svg"]','Baixar colorido|Download color','Exporta o candidato atual em SVG colorido.|Exports the current candidate as color SVG.','criar'],
 ['#s2Res [data-bx="svg_mono"]','Impressão|Print version','Exporta o candidato em versão monocromática para impressão.|Exports the candidate in monochrome for printing.','criar'],
 ['#sgmFin','Intenção legada|Legacy intention','Escolha o exemplo de intenção do motor antigo.|Choose the legacy engine’s intention example.','v1'],
 ['#sgmSem','Simetria|Symmetry','Ajuste a opção de simetria do método quando disponível.|Adjust the method’s symmetry setting when available.','v1'],
 ['#sgmOutra','Outra variação|Another variation','Avança para outra variação do desenho.|Moves to another drawing variation.','v1'],
 ['#sgmVog','Vogais|Vowels','Escolha se as vogais são retiradas da construção.|Choose whether vowels are removed from the construction.','v1'],
 ['#sgmPla','Planeta legado|Legacy planet','Selecione o quadrado planetário do motor antigo.|Select the legacy engine’s planetary square.','v1'],
 ['#sgmLin','Linha do ponto|Drawing line','Escolha o estilo de linha do ponto riscado.|Choose the ritual drawing line style.','v1'],
 ['#sgmNome','Nome na biblioteca|Library name','Identifique o desenho que será guardado.|Name the drawing to be saved.','v1'],
 ['#sgmEsc','Ocultar frase|Hide phrase','Marque para ocultar a frase na listagem da biblioteca.|Select to hide the phrase in the library listing.','v1'],
 ['#sgmSalvar','Guardar|Save','Guarda o desenho e parâmetros no perfil.|Stores the drawing and parameters in the profile.','v1'],
 ['#sgmBaixaE','SVG escuro|Dark SVG','Baixa a versão de fundo escuro.|Downloads the dark-background version.','v1'],
 ['#sgmBaixaC','SVG claro|Light SVG','Baixa a versão adequada para impressão.|Downloads the print-friendly version.','v1'],
 ['#sgmCorpo [data-ver]','Abrir salvo|Open saved','Abre um desenho guardado para consulta.|Opens a saved drawing for review.','biblioteca'],
 ['#sgmCorpo [data-arq]','Arquivar desenho|Archive drawing','Retira o item da biblioteca ativa.|Removes the item from the active library.','biblioteca']],
 pendulo:[
 ['#pnmCorpo [data-g]','Escolher gráfico|Choose chart','Escolha um modelo para visualizar suas posições.|Choose a model to preview its positions.','graficos'],
 ['#pmCont','Contorno|Outline','Configure o contorno do gráfico quando a opção estiver disponível.|Configure the chart outline when the option is available.','montar'],
 ['#pnmCorpo [data-arq]','Arquivar gráfico|Archive chart','Arquiva um gráfico personalizado da lista ativa.|Archives a custom chart from the active list.','montar'],
 ['#pnmCorpo [data-p]','Escolher posição|Choose position','Selecione seu palpite antes de selar.|Select your guess before sealing.','teste']],
 experimentos:[
 ['#aba-experimentos [data-exp]','Abrir experimento|Open experiment','Selecione um registro para consultar ou retomar se ainda aberto.|Select a record to review or resume if still open.'],
 ['#expAtivo [data-escolha]','Escolher resposta|Choose response','Clique na opção escolhida; a resposta é registrada sem revelar o alvo.|Select your option; the answer is recorded without revealing the target.']],
 'historico-local':[
 ['#alternarCelular','Ativar ou desligar|Enable or disable','No diálogo Celular, ative o PIN ou desligue o acesso para revogar sessões.|In the Mobile dialog, enable the PIN or disable access to revoke sessions.'],
 ['#celularFechar','Fechar diálogo|Close dialog','Volta à tela anterior sem apagar o rascunho de trabalho.|Returns to the previous screen without deleting the work draft.']]
}).forEach(([id,steps])=>window.LabControlGuides[id].push(...steps));

Object.entries({
  "precisao": [
    [
      "#aba-precisao .graf",
      "Curva e referência|Curve and baseline",
      "Compare a curva observada com a linha esperada; a faixa de 95% não garante resultados futuros.|Compare observed curve with expected line; the 95% range does not guarantee future results."
    ]
  ],
  "contas": [
    [
      "#resCalc",
      "Resultado da conta|Calculation result",
      "Confira entradas, etapas e resultado; uma conta simbólica não é previsão.|Check inputs, steps and result; symbolic calculations are not predictions."
    ],
    [
      "#resMedir",
      "Tabela de comparação|Comparison table",
      "Leia jogos, acertos, acaso, p e p ajustado. Confirme diferenças em novos dados.|Read draws, hits, chance, p and adjusted p. Confirm differences with new data."
    ],
    [
      "#boxMinha",
      "Técnica composta|Combined technique",
      "Combine contas pelo mapeamento desejado; todas as técnicas examinadas contam na correção.|Combine calculations using the desired mapping; all examined techniques count in the adjustment."
    ]
  ],
  "simbolos": [
    [
      "#miRes",
      "Resultado da intenção|Intention result",
      "Leia forma, letra central e anéis; frequência é redução simbólica, não física.|Read shape, central letter and rings; frequency is symbolic reduction, not physical frequency.",
      "intencao"
    ],
    [
      "#ssRes",
      "Resultado do monograma|Monogram result",
      "Compare traços e etapas das palavras sobrepostas.|Compare strokes and steps of the overlaid words.",
      "sigilos"
    ],
    [
      "#cbRes",
      "Resultado da Cabala|Kabbalah result",
      "Compare transliteração, valores e caminhos. O motor utiliza português como idioma de entrada.|Compare transliteration, values and paths. The engine uses Portuguese as input.",
      "cabala"
    ],
    [
      "#rnRes",
      "Runas sorteadas|Drawn runes",
      "Consulte nomes e sentidos depois de sortear.|Consult names and meanings after drawing.",
      "runas"
    ],
    [
      "#icMoedas",
      "Lançamento|Coin toss",
      "Cada moeda vale 2 ou 3; a soma determina a linha.|Each coin is worth 2 or 3; the sum determines the line.",
      "iching"
    ],
    [
      "#icPlacar",
      "Placar|Score",
      "Compare palpites com 50% de acaso; pular não é errar.|Compare guesses with 50% chance; skipping does not count as a miss.",
      "iching"
    ],
    [
      "#icFig",
      "Figura parcial|Partial figure",
      "A primeira linha fica embaixo; acompanhe a construção até seis linhas.|The first line is at the bottom; follow construction up to six lines.",
      "iching"
    ],
    [
      "#icRes",
      "Consulta completa|Completed consultation",
      "Depois de seis lançamentos, consulte figura e eventual figura relacionada.|After six tosses, consult the figure and any related figure.",
      "iching"
    ],
    [
      "#icLista",
      "Catálogo de 64 figuras|Catalog of 64 figures",
      "Compare nome, imagem e leitura na sequência do Rei Wen.|Compare names, images and readings in King Wen sequence.",
      "iching"
    ]
  ],
  "sigilos": [
    [
      "#s2Res",
      "Resultado dos quatro motores|Four-engine result",
      "Compare desenhos mantendo parâmetros; a nota visual não mede eficácia espiritual.|Compare designs using the same parameters; visual score does not measure spiritual effectiveness.",
      "criar"
    ],
    [
      "#s2Gal",
      "Galeria de padrões|Preset gallery",
      "Abra um padrão para ajustar a composição; não salva por si só.|Open a preset to adjust composition; this does not save it.",
      "prontos"
    ],
    [
      "#sgmRes",
      "Resultado legado|Legacy result",
      "Confira desenho, parâmetros e etapas antes de exportar ou guardar.|Check drawing, parameters and steps before exporting or saving.",
      "v1"
    ]
  ],
  "pendulo": [
    [
      "#pmDes",
      "Resultado da prévia|Preview result",
      "Confira rótulos e setores antes de guardar; a prévia não cria registro permanente.|Check labels and sectors before saving; preview creates no permanent record.",
      "montar"
    ],
    [
      "#ptInfo",
      "Referência do teste|Test baseline",
      "Leia chances, quantidade de tentativas e limites antes de iniciar.|Read chance, required attempts and limitations before starting.",
      "teste"
    ]
  ],
  "blocos": [
    [
      "#aba-blocos tr[data-id]",
      "Selecionar registro|Select record",
      "Clique na linha para consultar detalhes sem alterar resultados.|Click a row to view details without changing results."
    ]
  ],
  "historico-local": [
    [
      "#hlStatus",
      "Estado do histórico|History status",
      "Confira quantos registros estão neste navegador e exporte antes de limpar.|Check the number of records in this browser and export before clearing."
    ]
  ]
}).forEach(([id,steps])=>window.LabControlGuides[id].push(...steps));

window.LabControlGuides.pendulo.push(...[
  [
    "#pnmCorpo [data-g=\"sim_nao\"]",
    "Perguntas fechadas|Closed questions",
    "Escolha um gráfico sim/não ou com opção de reformular. O número de posições determina a referência do acaso; não trate o pêndulo como fonte de fatos.|Choose a yes/no chart or one with a rephrase option. Position count determines the chance baseline; do not treat the pendulum as a source of facts.",
    "graficos"
  ],
  [
    "#pnmCorpo [data-g=\"porcentagem\"]",
    "Escalas numéricas|Numeric scales",
    "Escolha porcentagem, escala de 0 a 10 ou números. Leia o rótulo e compare as posições disponíveis; a escala é simbólica, não instrumento de medição.|Choose percentage, 0–10 scale or numbers. Read the labels and compare available positions; the scale is symbolic, not a measuring instrument.",
    "graficos"
  ],
  [
    "#pnmCorpo [data-g=\"dias_semana\"]",
    "Tempo|Time",
    "Escolha dias, meses, horas ou fases lunares. Identifique previamente o conjunto de respostas; não use o gráfico para prever eventos.|Choose days, months, hours or moon phases. Define the response set beforehand; do not use the chart to predict events.",
    "graficos"
  ],
  [
    "#pnmCorpo [data-g=\"direcoes\"]",
    "Lugar e orientação|Place and orientation",
    "Compare oito e dezesseis direções. O gráfico maior tem mais posições e setores mais estreitos; não substitui navegação real.|Compare eight and sixteen directions. The larger chart has more positions and narrower sectors; it does not replace actual navigation.",
    "graficos"
  ],
  [
    "#pnmCorpo [data-g=\"cores\"]",
    "Símbolos|Symbols",
    "Explore cores, elementos, chakras, signos, planetas e notas musicais. Os nomes são referências culturais e não evidências de propriedades ocultas.|Explore colors, elements, chakras, zodiac signs, planets and musical notes. Names are cultural references, not evidence of hidden properties.",
    "graficos"
  ],
  [
    "#pnmCorpo [data-g=\"bovis\"]",
    "Escalas tradicionais|Traditional scales",
    "Confira a nota sobre a origem não verificada dos números de Bovis. Não confunda unidades tradicionais com medição física.|Review the note about unverified Bovis numbers. Do not confuse traditional units with physical measurement.",
    "graficos"
  ],
  [
    "#pnmCorpo [data-g=\"corpo_regioes\"]",
    "Regiões e foto|Regions and photo",
    "Confira o agrupamento de regiões e o quadro central para foto. São temas de organização, não diagnóstico nem orientação de tratamento.|Inspect the region groups and central photo frame. These organize topics, not diagnoses or treatment advice.",
    "graficos"
  ],
  [
    "#pnmCorpo [data-g=\"areas_vida\"]",
    "Áreas da vida|Life areas",
    "Compare grupos e rótulos em círculo. Use como reflexão e, no teste cego, avalie acertos contra 1/N.|Compare groups and labels in the circle. Use for reflection and, in a blind test, compare hits against 1/N.",
    "graficos"
  ]
]);

window.LabControlGuides.sigilos.push(...[
  [
    "#s2Res [data-col=\"letras_condensadas\"]",
    "Letras condensadas|Condensed letters",
    "Abra Ver receita e confira as letras que restaram, as fusões e o monograma. A frase original permanece no idioma digitado.|Open View procedure and inspect retained letters, fusions and the monogram. The original phrase remains in the entered language.",
    "criar"
  ],
  [
    "#s2Res [data-col=\"roda_de_letras\"]",
    "Roda de letras|Letter wheel",
    "Acompanhe a sequência de letras, os retornos ao mesmo nó e os laços; use Animar para ver a ordem dos traços.|Follow letter sequence, repeated nodes and loops; use Animate to inspect stroke order.",
    "criar"
  ],
  [
    "#s2Res [data-col=\"quadrado_planetario\"]",
    "Quadrado planetário|Planetary square",
    "Confira a conversão das letras, o percurso e a soma da matriz; mudar a tradução não muda a matriz.|Inspect letter conversion, path and matrix sum; changing language does not change the matrix.",
    "criar"
  ],
  [
    "#s2Res [data-col=\"composicao_integrada\"]",
    "Composição integrada|Integrated composition",
    "Leia as etapas de contorno, núcleo, módulos, conexões e terminações. Compare Q e penalidade P como indicadores gráficos, não espirituais.|Read outline, core, modules, connections and endpoints. Compare Q and penalty P as drawing metrics, not spiritual measures.",
    "criar"
  ],
  [
    "#s2Res details",
    "Módulos e matrizes|Modules and matrices",
    "Abra os detalhes para conferir as matrizes e exportar JSON; o arquivo conserva as chaves e dados originais para reprodução.|Open details to inspect matrices and export JSON; the file retains original keys and data for reproduction.",
    "criar"
  ],
  [
    "#sgmOpcoes .sgmEl",
    "Elementos manuais|Manual elements",
    "No motor antigo selecione Estudo de ponto riscado e abra os elementos. As formas são estudos de composição, não reprodução de ritual.|In the legacy engine choose Study of ponto riscado and open the elements. Shapes are composition studies, not reproductions of ritual.",
    "v1"
  ]
]);

window.LabControlGuides.simbolos.push(...[
  [
    "#aba-simbolos .cb-fichas",
    "Dez sefirot|Ten sefirot",
    "Leia cada ficha e seus atributos tradicionais. As escolas divergem; o programa preserva os nomes hebraicos.|Read each card and its traditional attributes. Schools differ; Hebrew names remain unchanged.",
    "cabala"
  ],
  [
    "#aba-simbolos details",
    "22 caminhos|22 paths",
    "Compare letras, valores, tipos e correspondências. Consulte a atribuição hermética e suas diferenças entre escolas.|Compare letters, values, types and correspondences. Review Hermetic attribution and differences between schools.",
    "cabala"
  ],
  [
    "#cbRes .cb-des",
    "Três desenhos|Three drawings",
    "Compare Árvore, rosa de 22 pétalas e quadrado. As letras e trajetórias são preservadas ao trocar o idioma.|Compare the Tree, 22-petal rose and square. Letters and paths are preserved when switching language.",
    "cabala"
  ],
  [
    "#cbRes ol",
    "Etapas da conversão|Conversion steps",
    "Confira a palavra original, o hebraico, a soma e a redução. A interface em inglês não muda o motor de entrada em português.|Check the original word, Hebrew, sum and reduction. English UI does not change the Portuguese input engine.",
    "cabala"
  ]
]);

window.LabControlGuides.contas.push(...[
  [
    "#boxMinha .mtB",
    "Selecionar bases|Select bases",
    "Marque uma a três bases; os rótulos traduzidos não alteram as chaves nem as fórmulas.|Select one to three bases; translated labels do not change keys or formulas."
  ],
  [
    "#mtRes",
    "Resultado da técnica composta|Combined technique result",
    "Compare acertos, acaso e p ajustado por todas as técnicas examinadas. Uma diferença precisa de confirmação independente.|Compare hits, chance and p adjusted for all examined techniques. A difference requires independent confirmation."
  ],
  [
    "#nmRes",
    "Resultados numerológicos|Numerology results",
    "Confira letras, soma, caminho de vida, expressão, alma, personalidade e ciclos pessoais. As contas são simbólicas.|Check letters, sum, life path, expression, soul, personality and personal cycles. Calculations are symbolic."
  ],
  [
    "#nmMed",
    "Comparação dos ciclos pessoais|Personal cycle comparison",
    "Após medir, confira as nove combinações e a quantidade de concursos. Não selecione apenas os melhores resultados.|After evaluation, inspect the nine combinations and draw count. Do not select only the best results."
  ]
]);
