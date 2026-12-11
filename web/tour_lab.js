/* LABORATÓRIO ESOTÉRICO · passos do tour guiado (padrão comum E:\PROJETOS\_COMUM\TOUR_GUIADO\tour.js). Claude, 01/12/2026.
   Cada texto é uma instrução curta: "Primeiro clique aqui…". Os balões apontam o controle de verdade (alvo = seletor da tela). */
'use strict';
(() => {
  const esp = ms => new Promise(r => setTimeout(r, ms));
  const ir = aba => async () => { irPara(aba); await esp(900); };
  const lado = sub => async () => { irPara('mesa'); await esp(900); M.lado = sub; M.ladoEscolhido = true; await renderLado(); await esp(300); };
  const simb = sub => async () => { irPara('simbolos'); await esp(500); SIM.sub = sub; await renderSimbolos(); await esp(400); };

  Tour.registrar({ nome: 'principal', titulo: 'Primeiros passos', passos: [
    { alvo: '#perfil', titulo: 'Primeiro, veja quem está à mesa', texto: 'Aqui você escolhe o perfil. O Doug grava tudo; o Visitante só olha e não grava nada.', antes: ir('inicio') },
    { alvo: () => document.querySelector('#navCompacta')?.getBoundingClientRect().width ? document.querySelector('#navCompacta') : document.querySelector('#abas'), titulo: 'Estas são as telas', texto: 'Na ordem de uso: Início, Mesa de marcação, Zener e dado, Precisão, Condições, Banco de contas, Símbolos, Sigilos e pontos, Pêndulo, Blocos feitos, Experimentos, Aprendizado e Histórico local.' },
    { alvo: '.acaso', titulo: 'O aviso do acaso fica em toda tela', texto: 'O resultado esperado é igual ao acaso. O programa não prevê sorteio, não indica aposta e não promete nada. Todo número vem ao lado do que o acaso daria.' },
    { alvo: '#fModo', titulo: 'Para treinar, escolha o tipo de sorteio', texto: 'Sorteio do programa: ele sorteia 6 de 60 e tranca antes. Passado às cegas: um concurso real antigo fica escondido e você vê só os 10 jogos anteriores.' },
    { alvo: '#fM', titulo: 'Depois, quantas dezenas por jogo', texto: 'O padrão é 10: marcando 10 de 60 o acaso dá 1 acerto por jogo. Esse número fica travado até o fim do bloco.' },
    { alvo: '#fTam', titulo: 'Quantos jogos no bloco', texto: '20 é um bom começo. Com menos de 30 jogos ainda é cedo para concluir qualquer coisa.' },
    { alvo: '#fCans', titulo: 'Diga como você está', texto: 'O cansaço e o horário entram na tela Condições, para ver depois se mudam alguma coisa (com a correção de quem olha muitos recortes).' },
    { alvo: '#fHip', titulo: 'Se tiver uma hipótese, escreva agora', texto: 'Por exemplo: "marco melhor na colmeia". Hipótese escrita antes vale mais que explicação depois do resultado.' },
    { alvo: '#bIniciar', titulo: 'Por fim, comece o bloco', texto: 'Aperte aqui. O programa tranca os alvos e leva você para a Mesa. Se já houver um bloco aberto, o botão fica apagado: continue o bloco que está aberto.' },
    { alvo: '#boxPoder', titulo: 'O que o acaso diz', texto: 'Aqui o programa mostra quantos acertos o acaso daria e quantos jogos são necessários para enxergar um ganho de verdade. Serve para não se enganar com placar curto.' },
    { alvo: '#bLetra', titulo: 'Letra maior', texto: 'A+ aumenta a letra em dois passos. Aperte de novo para voltar.' },
    { alvo: '#bTour', titulo: 'Para ver este passo a passo de novo', texto: 'Aperte "Como funciona?" no alto para escolher um tutorial, ou use F1.' },
  ] });

  Tour.registrar({ nome: 'mesa', titulo: 'A Mesa de marcação', passos: [
    { alvo: () => document.querySelector('#svgMesa .cartao[data-n="14"]'), titulo: 'Esta é a matriz de números', texto: 'Primeiro clique numa dezena, como esta, para marcar; clique de novo para tirar. Também dá para arrastar o dedo ou o mouse por cima de várias.', antes: ir('mesa') },
    { alvo: '#lMarc', titulo: 'MARCAÇÃO: a cor', texto: 'Clique aqui para escolher a cor da marcação. Cada dezena guarda a cor com que foi marcada.' },
    { alvo: '#bLinha', titulo: 'LINHA: desenhar', texto: 'Clique para ligar o modo linha e arraste na matriz para traçar uma linha reta. Clique de novo para desligar. O quadradinho de baixo muda a cor da linha.' },
    { alvo: '#lFundo', titulo: 'MATRIZ: a cor do fundo', texto: 'Clique para trocar a cor dos cartões. O padrão é escuro e suave para cansar menos a vista.' },
    { alvo: '#bLimpar', titulo: 'LIMPAR', texto: 'Tira todas as marcações e linhas da matriz.' },
    { alvo: '#minis', titulo: 'Formato da mesa', texto: 'Os 19 formatos estão aqui em miniatura, em duas fileiras: um clique troca o formato do centro. A mesma dezena marcada em formatos diferentes é um recorte novo, e o programa conta isso. O menu logo abaixo da matriz faz o mesmo.' },
    { alvo: '#bExpandir', titulo: 'Expandir a matriz', texto: 'Aumenta a área da matriz (o painel da direita desce) e volta ao tamanho de antes.' },
    { alvo: '#sOrdem', titulo: 'Ordem das dezenas', texto: 'Escolha como os números ocupam a mesa: natural, reversa, por frequência, por atraso… Frequência e atraso usam só jogos anteriores ao ponto do treino.' },
    { alvo: () => document.querySelector('#grupoTam'), titulo: 'Tamanho dos números', texto: 'P, M ou G muda o tamanho do número dentro de cada cartão.' },
    { alvo: '#bPlay', titulo: 'Reproduzir os 10 últimos jogos', texto: 'Aperte para os 10 últimos jogos reais acenderem na matriz, um de cada vez, sem texto. O controle ao lado ajusta a velocidade, de 2 s até 0,04 s (bem rápido).' },
    { alvo: '#subL', titulo: 'Painel lateral', texto: 'Quatro abas: Treino selado, Técnica, Meus chutes e Últimos jogos. Vamos ver as três principais.' },
    { alvo: '#nSel', titulo: 'Técnica: os números marcados', texto: 'Os números marcados aparecem aqui, e você pode digitar ou colar uma lista. Depois dê um nome, as datas e uma descrição e aperte "Salvar números".', antes: lado('tecnica') },
    { alvo: '#bChute', titulo: 'Meus chutes: para concursos futuros', texto: 'Marque de 6 a 30 dezenas, escolha o concurso e aperte "Selar chute". Depois de selado não edita nem apaga; quando o resultado entra, o programa só confere.', antes: lado('chute') },
    { alvo: () => document.querySelector('#bSelar') || document.querySelector('#bProxima') || document.querySelector('#bFechar') || document.querySelector('#bIr'), titulo: 'Treino selado',
      texto: 'Com um bloco aberto: marque exatamente as m dezenas, aperte "Selar e revelar" e só então veja o jogo trancado. Sem bloco aberto, este botão leva ao Início para começar um.', antes: lado('treino') },
  ] });

  Tour.registrar({ nome: 'contas', titulo: 'Condições e Banco de contas', passos: [
    { alvo: '#aba-condicoes .painel', titulo: 'Condições', texto: 'Depois de alguns blocos, esta tela mostra em quais condições (cansaço, horário, formato, ordem) você acertou mais ou menos que o acaso. Recorte com menos de 30 jogos fica em cinza.', antes: ir('condicoes') },
    { alvo: '#bPausa20', titulo: 'Pausa para a vista', texto: 'Primeiro, quando a vista cansar, aperte aqui: a contagem de 20 segundos pede para olhar longe ou fechar os olhos. Abaixo estão os exercícios, com a fonte de cada um.' },
    { alvo: '#cTexto', titulo: 'Banco de contas: a calculadora', texto: 'Escreva um nome, escolha uma data ou um concurso e aperte "Calcular". O programa mostra a conta passo a passo. É tradição simbólica: não indica dezena.', antes: ir('contas') },
    { alvo: '#bMedir', titulo: 'Medir as técnicas contra o acaso', texto: 'Aperte aqui para aplicar as 99 técnicas a todos os concursos passados. Como são muitas, o programa corrige pelo número de técnicas olhadas.' },
    { alvo: '#mtMedir', titulo: 'Criar a minha técnica', texto: 'Marque de 1 a 3 contas, escolha como viram dezenas e aperte "Medir esta técnica". Toda técnica que você olha conta no registro, e a correção usa todas.' },
    { alvo: '#nmCalc', titulo: 'Numerologia completa (ASTRAL)', texto: 'Digite o nome completo de registro e o nascimento. A conta aparece letra por letra. O nascimento não é guardado em lugar nenhum.' },
    { alvo: '#mcExp', titulo: 'Ligação com o MCR', texto: '"Exportar" gera a tabela para o MCR em SAIDA\\para_o_MCR. "Conferir" mede de novo pelo núcleo de acaso do próprio MCR, para comparar.' },
  ] });

  Tour.registrar({ nome: 'simbolos', titulo: 'Símbolos', passos: [
    { alvo: '#subSim', titulo: 'Seis módulos', texto: 'Desenhar a intenção, Sigilo de palavras, Cabala, Runas, I Ching e Formas sagradas. Em todos: tradição simbólica, calculada assim; não indica dezena.', antes: simb('intencao') },
    { alvo: '#miBtn', titulo: 'Desenhar a intenção', texto: 'Escreva o que quer. As letras viram um número (a frequência simbólica); ele escolhe a forma da geometria sagrada e as ondas do contorno. No centro fica uma letra que representa a frase.' },
    { alvo: '#ssBtn', titulo: 'Palavras sobrepostas', texto: 'Cada palavra vira um monograma; com duas ou três palavras os desenhos ficam sobrepostos no mesmo centro e uma curva liga as pontas.', antes: simb('sigilos') },
    { alvo: '#cbTxt', titulo: 'Cabala em português', texto: 'Escreva em português: o Lab passa para letras hebraicas, soma a gematria, marca as letras na Árvore da Vida e faz três desenhos. Embaixo ficam as fichas das 10 sefirot e os 22 caminhos.', antes: simb('cabala') },
    { alvo: '#rsBtn', titulo: 'Sigilo de runas', texto: 'Até 3 palavras viram runas. No resumo cada runa aparece uma vez, maior quanto mais se repete; no outro modo todas ficam na ordem, ligadas por uma estrela. Embaixo, as 24 runas explicadas.', antes: simb('runas') },
    { alvo: '#icJogar', titulo: 'I Ching com treino', texto: 'Chute se a linha vai sair inteira ou partida e jogue as 3 moedas, seis vezes. O placar compara seus chutes com o acaso (50%) e no fim aparecem as duas figuras: agora e para onde caminha.', antes: simb('iching') },
    { alvo: '#gmGer', titulo: 'Formas sagradas', texto: 'Flor da vida, semente, vesica piscis, cubo de Metatron ou espiral áurea, desenhadas por fórmula.', antes: simb('geometria') },
  ] });

  const sgm = sub => async () => { irPara('sigilos'); await esp(500); SGM.sub = sub; await renderSigilosMesa(); await esp(400); };
  const pnm = sub => async () => { irPara('pendulo'); await esp(500); PNM.sub = sub; await renderPendulo(); await esp(400); };
  Tour.registrar({ nome: 'sigilos_mesa', titulo: 'Sigilos e pontos riscados', passos: [
    { alvo: '#subSgm', titulo: 'As partes', texto: 'Criar (motor 2.0), Padrões prontos, Qual é melhor?, Minha biblioteca, De onde vem e a versão antiga. É estudo de composição: o programa não mede nem promete efeito.', antes: sgm('criar') },
    { alvo: '#s2Frase', titulo: 'A frase', texto: 'Escolha uma das 16 intenções ou escreva a sua frase. Ela é quebrada em conceitos: núcleo, ação e qualificador.' },
    { alvo: '#s2Vog', titulo: 'As opções', texto: 'Complexidade, receita, molde, planeta, contorno e quais métodos entram na composição ficam nesta área; o botão grande desenha os quatro. A mesma frase com as mesmas opções dá sempre o mesmo desenho.' },
    { alvo: '[data-col=composicao_integrada] .sg2des', titulo: 'Quatro colunas', texto: 'Letras condensadas, roda de letras, quadrado planetário e a composição integrada. Em cada uma: Ver receita, Ver camadas, Animar a construção e baixar colorido ou para imprimir.' },
    { alvo: '#sgmCorpo', titulo: 'Padrões prontos', texto: '16 intenções × 4 métodos desenhados de uma vez; clique num desenho para levá-lo à mesa.', antes: sgm('prontos') },
    { alvo: '#sgmCorpo h2', titulo: 'Qual método é melhor?', texto: 'Compara só o que se pode medir: se frases diferentes dão desenhos diferentes, se trocar uma letra muda o desenho, se revela a frase e se é fácil refazer.', antes: sgm('comparar') },
  ] });

  Tour.registrar({ nome: 'pendulo', titulo: 'Pêndulo e gráficos de radiestesia', passos: [
    { alvo: '#subPnm', titulo: 'Seis partes', texto: 'Gráficos, Montar o meu, Teste cego, Qual é melhor?, Resultados e Sobre e fontes. Prática tradicional: o programa não afirma que o pêndulo acerta.', antes: pnm('graficos') },
    { alvo: '#pnmVer', titulo: 'Os gráficos', texto: 'Escolha um à esquerda. Você vê o desenho, quantas posições tem, o acaso, e quantas tentativas um teste honesto precisaria. Dá para baixar o SVG ou imprimir em fundo claro.' },
    { alvo: '#pmNome', titulo: 'Montar o meu', texto: 'Escreva o nome, escolha leque ou rosa e liste as posições separadas por vírgula. “Ver o desenho” não guarda nada; “Guardar” põe no seu perfil.', antes: pnm('montar') },
    { alvo: '#ptGraf', titulo: 'Teste cego', texto: 'Escolha o gráfico, o instrumento e o número de tentativas. O programa sorteia e tranca a posição certa; você só vê um selo até selar o palpite.', antes: pnm('teste') },
    { alvo: '#ptIniciar', titulo: 'Começar', texto: 'No fim, o placar é comparado com o que o acaso daria. Poucas tentativas não provam nada, e o programa diz isso.' },
    { alvo: '#pnmCorpo h2', titulo: 'Qual gráfico é melhor?', texto: 'Compara o que dá para contar: posições, informação por resposta, largura dos setores e tentativas necessárias.', antes: pnm('comparar') },
  ] });

  // primeira vez: um aviso discreto (não abre sozinho nem trava nada)
  const b = document.getElementById('bTour'); if (b) b.onclick = () => Tour.iniciar('principal');
})();
