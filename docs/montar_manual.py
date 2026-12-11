# -*- coding: utf-8 -*-
"""Gera o manualzinho do Laboratório Esotérico (padrão de todos os programas do doug: pré-manual em documento + passo a passo com balões). Claude, 01/12/2026.
Saída: PROGRAMA_V1\\MANUAL_LABORATORIO_ESOTERICO.docx (o botão "Abrir o manual" da tela Instrução abre este arquivo). Prints: docs\\prints e docs\\prints_tour."""
import os

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, ".."))
SAIDA = os.path.join(RAIZ, "MANUAL_LABORATORIO_ESOTERICO.docx")


def jpg(caminho, larg=1100):
    im = Image.open(caminho).convert("RGB")
    if im.height > 1500:
        im = im.crop((0, 0, im.width, 1500))
    im = im.resize((larg, int(im.height * larg / im.width)))
    dst = os.path.splitext(caminho)[0] + "_manual.jpg"
    im.save(dst, quality=82)
    return dst


def main():
    d = docx.Document()
    estilo = d.styles["Normal"]
    estilo.font.name = "Calibri"
    estilo.font.size = Pt(11)
    for s in d.sections:
        s.left_margin = s.right_margin = Cm(2.2)
        s.top_margin = s.bottom_margin = Cm(2)

    def foto(rel, legenda, cm=15.5):
        d.add_picture(jpg(os.path.join(AQUI, rel)), width=Cm(cm))
        d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(legenda)
        r.italic = True
        r.font.size = Pt(9.5)

    t = d.add_heading("Laboratório Esotérico: manual rápido", 0)
    d.add_paragraph("Versão 0.1, 01/12/2026. Escrito pelo Claude (infraestrutura minha; não é aprendizado do Nerael). Este manual é curto de propósito: para ver cada controle apontado, "
                    "use o botão \"Passo a passo\" no alto do programa.")

    d.add_heading("1. O que é", 1)
    d.add_paragraph("Um programa de treino de percepção de números e de contas simbólicas, focado na Mega-Sena. Você marca dezenas numa matriz; o programa tranca um jogo antes, compara depois e mostra "
                    "sempre quanto o acaso daria. Tem também técnicas anotadas, chutes selados para concursos futuros, condições do treino (cansaço, horário), um banco de contas numéricas, "
                    "módulos simbólicos (I Ching, runas, cabala, sigilos, geometria sagrada) e pausas para a vista.")

    d.add_heading("2. Antes de tudo", 1)
    p = d.add_paragraph()
    r = p.add_run("O resultado esperado, enquanto os dados não disserem o contrário, é igual ao acaso. O programa não prevê sorteio, não indica aposta e não promete nada. ")
    r.bold = True
    p.add_run("Esse aviso fica no alto de todas as telas, e todo número vem ao lado do que o acaso daria. Placar de poucos jogos não prova nada: a faixa cinza dos gráficos é onde cai 95% de quem só chuta.")

    d.add_heading("3. Primeiros passos", 1)
    passos = ["Abra o programa pelo atalho LAB.bat (abre numa janela própria, sem internet). O selo \"aprende em grafo\" no alto indica que ele está guardando o que aprende.",
              "Em cima, à direita, veja o perfil. O Doug grava tudo; o Visitante só olha.",
              "Na tela Início, em \"Novo bloco de dezenas\", escolha o tipo de sorteio (do programa, ou passado às cegas), quantas dezenas por jogo (padrão 10), quantos jogos (padrão 20) e como você está.",
              "Se tiver uma hipótese, escreva no campo antes de começar. Aperte \"Começar o bloco\".",
              "Na Mesa de marcação, clique nas dezenas (ou arraste por cima de várias) até marcar exatamente o número combinado. O contador mostra quantas faltam.",
              "Aperte \"Selar e revelar\". Depois de selado não dá para trocar. O programa mostra o jogo trancado, em verde o que você acertou, e o que o acaso daria.",
              "Repita até o fim do bloco. No fim, diga como está e feche o bloco: o resultado mostra seus acertos contra a faixa do acaso.",
              "Veja a tela Precisão (a série de cada tipo, com a linha do acaso) e, depois de alguns blocos, a tela Condições."]
    for s in passos:
        d.add_paragraph(s, style="List Number")
    foto("prints/01_inicio.png", "Início: novo bloco, o que o acaso diz e as séries até agora (dados de demonstração).")
    foto("prints/02_mesa_grade_tecnica.png", "Mesa de marcação: cores à esquerda, matriz no centro, painel lateral à direita.")

    d.add_heading("4. Cada tela em poucas linhas", 1)
    telas = [("Início", "Começa um bloco de treino e mostra o que o acaso daria, a quantidade de jogos necessária para ver um ganho de verdade e as séries até agora."),
             ("Mesa de marcação", "A tela original da Mega, melhorada: 19 formatos, 11 ordens, cores de marcação e de linha, técnica anotada, chutes selados e os 10 últimos jogos reais. O treino selado acontece aqui."),
             ("Zener e dado", "Cartas de Zener (1 em 5) e dado (1 em 6) virtuais, com o alvo trancado antes do seu palpite."),
             ("Precisão", "Uma curva por tipo de treino, cada uma contra o seu acaso, com a faixa de 95%. Séries com m diferente nunca se misturam."),
             ("Condições", "Mostra se o cansaço, o horário, o formato ou a ordem mudam seu acerto, já corrigindo por olhar muitos recortes. Só aparece sugestão quando passa nessa correção e se confirma em dados novos. Tem também pausas e exercícios para a vista."),
             ("Banco de contas", "Calculadora de numerologia, 99 técnicas medidas contra o acaso, \"Criar a minha técnica\" (cada técnica olhada conta no registro), numerologia completa do ASTRAL e a ligação com o MCR."),
             ("Símbolos", "I Ching, runas, cabala (gematria e Árvore da Vida), sigilos e geometria sagrada. São tradições simbólicas: o programa mostra a conta e não indica dezena."),
             ("Blocos feitos", "O resultado de cada bloco e o jogo a jogo."),
             ("Aprendizado", "Os grafos em que o programa guarda o que o seu uso mostrou e as ligações mais reforçadas ou enfraquecidas."),
             ("Instrução (F1)", "Este texto resumido, os passo a passo com balões e o botão para abrir este manual.")]
    for n, t_ in telas:
        p = d.add_paragraph(style="List Bullet")
        p.add_run(n + ": ").bold = True
        p.add_run(t_)
    foto("prints/08_treino_revelado.png", "Depois de selar: verde = acertou, tracejado dourado = saiu e você não marcou, rosado = marcou e não saiu.")
    foto("prints/11_precisao.png", "Precisão: a linha tracejada é o acaso e a sombra é a faixa onde cai 95% de quem só chuta.")

    d.add_heading("5. Passo a passo com balões", 1)
    d.add_paragraph("O botão \"Passo a passo\" (no alto, ao lado do selo) abre os primeiros passos: um balão aponta cada controle, na ordem de uso, dizendo o que fazer. "
                    "Na tela Instrução (F1) há quatro passo a passo: primeiros passos, a Mesa, Condições e Banco de contas, e Símbolos.")
    d.add_paragraph("Dentro do passo a passo: Próximo e Voltar andam; Esc sai; as setas e o Enter também andam. O fundo fica travado enquanto o balão está aberto, para nada mudar sem querer.")
    foto("prints_tour/tour_mesa_passo2.png", "Um balão apontando o controle MARCAÇÃO, no passo a passo da Mesa.")

    d.add_heading("6. Atalhos e dicas", 1)
    for s in ["F1 abre a Instrução. A+ aumenta a letra (duas vezes; a terceira volta ao normal).",
              "Na Mesa: LINHA liga o desenho de linhas retas (arraste); MARCAÇÃO e MATRIZ trocam as cores; LIMPAR tira tudo.",
              "Reproduzir mostra os 10 últimos jogos reais, devagar (nunca mais rápido que 0,4 s por troca).",
              "Chute selado: escolha o concurso, marque de 6 a 30 dezenas e sele. Depois de selado não edita nem apaga; quando o resultado entra (Atualizar da fonte, ou colar o resultado), o programa só confere.",
              "Pausa guiada de 20 segundos: aba Condições, botão \"Pausa guiada\"."]:
        d.add_paragraph(s, style="List Bullet")

    d.add_heading("7. Avisos importantes", 1)
    for s in ["Nada aqui prevê sorteio. A Mega-Sena é um sorteio desenhado para ser aleatório; o programa mede a sua leitura contra o acaso.",
              "Quem olha muitos recortes (formatos, ordens, horários, técnicas) sempre acha algo. Por isso o programa corrige por quantos recortes foram olhados e guarda o registro das técnicas que você criou.",
              "A data de nascimento digitada na numerologia não é guardada em lugar nenhum.",
              "Os textos de I Ching e runas (frase, pergunta, atenção e sombra) são escritos pelo Claude, não tradução de livro.",
              "As pausas para a vista são cuidados de conforto, não tratamento. Se o incômodo continuar, procure um oftalmologista.",
              "O programa não escreve na pasta da Mega, do MCR nem do Tarô, e não escreve no cérebro do Nerael."]:
        d.add_paragraph(s, style="List Bullet")

    d.add_heading("8. Onde ficam as coisas", 1)
    for s in ["Seus dados (blocos, chutes, técnicas): PROGRAMA_V1\\DADOS.",
              "Cópia dos resultados da Mega (com a origem e o sha256): PROGRAMA_V1\\DADOS\\mega_resultados.csv.",
              "Entrega para o MCR: PROGRAMA_V1\\SAIDA\\para_o_MCR.",
              "Grafos de aprendizado: E:\\NERAEL_GEP\\laboratorio.gep.sqlite e motor_treino.gep.sqlite."]:
        d.add_paragraph(s, style="List Bullet")

    d.add_heading("9. Se algo não aparecer", 1)
    for s in ["Selo \"grafo desligado\": o disco E: não está disponível. O programa funciona, só não guarda o aprendizado.",
              "\"Zener e dado indisponíveis\": o motor de treino do Tarô mudou ou não foi achado; o treino de dezenas continua funcionando.",
              "\"Numerologia do ASTRAL mudou\": o programa recusa calcular em vez de calcular errado; avise o Claude."]:
        d.add_paragraph(s, style="List Bullet")
    d.add_heading("10. No celular (melhor deitado)", 1)
    d.add_paragraph("O programa também abre no navegador do celular, pensado para o celular DEITADO (em pé também funciona, e o programa lembra de deitar). Os dados e as contas ficam no PC; o celular só mostra e toca. "
                    "O PC precisa estar ligado e o celular no mesmo Wi-Fi.")
    for s_ in ["No PC, abra INICIAR_CELULAR.bat (em vez de LAB.bat). Ele abre o programa com o acesso do celular ligado; a janela preta mostra o endereço e o PIN de 6 números. Fechar a janela preta desliga o acesso.",
               "Na primeira vez o Windows pergunta sobre a rede: marque \"Redes privadas\".",
               "No programa, na tela Instrução (F1), o painel \"Usar no celular\" mostra um QR e o endereço. Aponte a câmera do celular para o QR (ou digite o endereço) e digite o PIN, que aparece ali mesmo. O PIN muda toda vez que o programa abre; digitado uma vez, o celular fica lembrado até o programa fechar.",
               "Cinco PINs errados bloqueiam aquele aparelho por 5 minutos. Só aparelhos da rede de casa entram.",
               "No celular, as abas rolam de lado no alto; a Mesa mostra a matriz na altura da tela, e o toque marca a dezena (o dedo arrastado marca várias). O passo a passo com balões funciona igual.",
               "O que só faz sentido no PC não aparece ou não funciona no celular: abrir este manual no Word, a conferência pesada com o MCR e o painel do celular."]:
        d.add_paragraph(s_, style="List Number")
    foto("prints_celular/844x390_02_mesa.png", "No celular deitado: ferramentas à esquerda, matriz no meio, painel à direita.")
    foto("prints_celular/pc_usar_no_celular.png", "No PC: o painel \"Usar no celular\" (Instrução) com o QR, o endereço e o PIN.")
    d.add_paragraph("O endereço é HTTP puro, só para a rede de casa: não abra essa porta no roteador. Quem está na sua rede e souber o PIN entra.")

    d.add_heading("11. Sigilos e pontos riscados (aba nova)", 1)
    d.add_paragraph("Uma mesa para criar e estudar sigilos e pontos riscados. É estudo de composição e de tradição: o programa não mede nem promete efeito no mundo. O que ele mede é o que se pode medir no desenho.")
    for s_ in ["Criar: escolha uma das 16 intenções (calma, foco, memória, coragem, proteção, limites, sono, trabalho, dinheiro, relações, comunicação, criatividade, saúde, intuição, gratidão, recomeço) ou escreva a sua frase; escolha o método e aperte Desenhar.",
               "Quatro métodos: letras condensadas (Spare/Carroll), roda de letras, quadrado planetário (os 7 quadrados de Agrippa, conferidos por conta) e estudo de ponto riscado (formas citadas na literatura dentro de um círculo).",
               "A mesma frase com a mesma variação dá sempre o mesmo desenho. Letras e ponto riscado têm variação; roda e quadrado só dependem da frase.",
               "Padrões prontos: as 16 intenções desenhadas pelos 4 métodos (64 desenhos); clique num para levá-lo à mesa.",
               "Qual é melhor?: mede unicidade, sensibilidade a trocar uma letra, segmentos, cruzamentos, comprimento, se revela a frase e se é fácil refazer à mão. Não mede se \"funciona\".",
               "Minha biblioteca: guarda seus desenhos por perfil (o visitante só olha). Dá para esconder a frase. Baixa em SVG escuro ou para imprimir (fundo claro).",
               "De onde vem: a fonte e o grau de confiança de cada método, quadrado, linha e elemento. O ponto riscado aqui é estudo de desenho: na Umbanda o ponto é traçado pela entidade, e quem pratica segue o que o dirigente ensina."]:
        d.add_paragraph(s_, style="List Bullet")
    foto("prints_mesas/01_sigilos_criar.png", "Mesa de sigilos: criar com letras condensadas.")
    foto("prints_mesas/02_sigilos_ponto.png", "Estudo de ponto riscado com o que cada forma costuma significar na tradição.")
    foto("prints_mesas/04_sigilos_prontos.png", "Padrões prontos: 16 intenções por 4 métodos.")
    foto("prints_mesas/05_sigilos_comparar.png", "Qual método é melhor: só o que se pode medir.")

    d.add_heading("12. Pêndulo e gráficos de radiestesia (aba nova)", 1)
    d.add_paragraph("Prática tradicional tratada como tradição. Os estudos controlados mostram que o pêndulo responde a pequenos movimentos involuntários de quem o segura (efeito ideomotor) e a radiestesia não passa do acaso nos testes cegos. A mesa dá os gráficos e, se você quiser, mede o seu desempenho contra o acaso.")
    for s_ in ["Gráficos: 37 prontos em 9 grupos (entraram Corpo e Vida em 07/12, com o gráfico do corpo por regiões e o quadro da foto do consulente 3x4) (perguntas, medidas, tempo, lugar, símbolos, vibração), cada um com para quê, como usar, fonte e confiança da fonte. Mostra posições, acaso, bits, largura do setor e quantas tentativas um teste honesto precisaria. Baixa em SVG ou imprime em fundo claro.",
               "Montar o meu: escreva a lista de palavras (até 120, uma por linha ou separadas por vírgula; ou por regiões, \"Região: item, item\"), em meia-lua ou círculo inteiro, com quadro de foto opcional. \"Ver o desenho\" não guarda nada.",
               "Teste cego: o programa sorteia a posição certa de cada tentativa e a tranca; você só vê um selo (impressão digital, sha256) até selar o palpite. Depois o alvo aparece e o selo pode ser conferido. No fim o placar é comparado com o que o acaso daria (binomial exata, faixa de 95%).",
               "Qual é melhor?: compara posições, informação por resposta, largura do setor e tentativas necessárias. Não compara qual funciona, porque nenhum teste controlado mostrou efeito.",
               "Resultados: acumulado por gráfico e instrumento, e a lista dos testes feitos.",
               "Sobre e fontes: a lógica de construção de um gráfico (setores iguais, ponto de partida, rótulos) e a fonte de cada gráfico. As regras que os praticantes citam (tamanho mínimo, alinhamento norte-sul) ficam registradas como tradição, sem comprovação."]:
        d.add_paragraph(s_, style="List Bullet")
    foto("prints_mesas/11_pendulo_alfabeto.png", "Gráficos: o alfabeto, com os números do que se pode medir.")
    foto("prints_mesas/14_pendulo_teste_tentativa.png", "Teste cego: só o selo da tentativa; o alvo está trancado.")
    foto("prints_mesas/16_pendulo_resultado.png", "Resultado do teste contra o acaso exato.")
    foto("prints_mesas/c4_pendulo_graficos.png", "No celular deitado.")


    d.add_heading("13. Sigilos, motor 2.0 (07/12)", 1)
    d.add_paragraph("A aba Sigilos e pontos ganhou um motor novo, feito pelas receitas e regras que o doug mandou. A versão antiga continua no botão \"Versão antiga\".")
    for s_ in ["A frase é quebrada em conceitos: o núcleo (estado desejado), a ação e o qualificador. Palavras de ligação saem. Dá para escolher a segmentação literal, por conceito ou composta.",
               "Quatro colunas lado a lado: 01 letras condensadas (monograma, com fusão de traços parecidos), 02 roda de letras (um percurso por palavra), 03 quadrado planetário (as 7 matrizes conferidas por conta) e 04 composição integrada.",
               "A composição integrada monta 7 camadas: contorno (círculo ou onda suave pela frequência da frase), eixos, geometria sagrada, núcleo (a letra que representa a frase), módulos das palavras, conexões e terminações.",
               "Cinco níveis de complexidade, 12 moldes, 10 receitas de composição e de 5 a 10 candidatos avaliados pela nota Q menos a penalidade P; o escolhido é o de maior nota, sem cruzamento acidental e sem nada cortado pelo círculo.",
               "Em cada coluna: Ver receita (o passo a passo escrito), Ver camadas (liga e desliga cada camada), Animar a construção, Baixar colorido e Baixar para imprimir. Os módulos saem também em JSON com a origem de cada traço.",
               "Teste: bancada de 100 mil ciclos com as metas da especificação (matrizes 100%, sequência 100%, origem 100%, repetição 100%, nada cortado, nenhum cruzamento acidental)."]:
        d.add_paragraph(s_, style="List Bullet")
    foto("prints_07dez/ui_sig2_sono.png", "Motor 2.0: as quatro colunas para Sono e sonhos, complexo.")

    d.add_heading("14. Símbolos, versão 2 (07/12)", 1)
    for s_ in ["Desenhar a intenção: escreva o que quer; a soma das letras (A = 1 … Z = 26) vira a frequência simbólica, que escolhe a forma da geometria sagrada e as ondas do contorno. Cada palavra vira um anel; no centro, a letra que representa a frase.",
               "Sigilo de palavras: cada palavra principal vira um monograma; duas ou três palavras ficam sobrepostas no mesmo centro, giradas pela geometria da frase, e uma curva liga as pontas mais próximas.",
               "Cabala: escreva em português. O Lab passa para letras hebraicas (tradução quando a palavra está no dicionário pequeno; senão, pelo som), soma a gematria, marca as letras nos caminhos da Árvore da Vida e faz três desenhos: o traço do nome na Árvore, a rosa de 22 pétalas e o quadrado do planeta da sefirá. Embaixo, a ficha de cada sefirá (na vida, número, nome divino, arcanjo, anjos, planeta, dia, pedra, planta, metal, cor, sombra e caminhos) e a tabela dos 22 caminhos.",
               "Runas: até 3 palavras viram runas desenhadas por traços, com a letra embaixo de cada uma. Resumo: cada runa uma vez, maior quanto mais se repete, as outras em volta quase ligadas num polígono. Todas: as runas na ordem, ligadas por uma estrela regular. Embaixo, as 24 runas explicadas.",
               "I Ching: o que é e para que serve, em linguagem simples. Antes de cada jogada você chuta se a linha sai inteira ou partida; as 3 moedas aparecem com a conta; o placar compara com o acaso (50%). No fim, as duas figuras: agora e para onde caminha.",
               "Formas sagradas: a flor da vida e as outras formas de antes continuam."]:
        d.add_paragraph(s_, style="List Bullet")
    foto("prints_07dez/ui_simb_intencao.png", "Desenhar a intenção pela frequência.")
    foto("prints_07dez/ui_simb_cabala.png", "Cabala a partir do português, com a Árvore marcada.")
    foto("prints_07dez/ui_simb_runas.png", "Sigilo de runas e as 24 runas.")
    foto("prints_07dez/ui_simb_iching.png", "I Ching passo a passo com treino de chute.")

    d.save(SAIDA)
    print("manual:", SAIDA, "| imagens:", len(docx.Document(SAIDA).inline_shapes))


if __name__ == "__main__":
    main()
