# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · DADOS da Mesa de sigilos e pontos riscados. Claude, 06/12/2026 (a pedido do doug).
Aqui ficam só os dados (alfabeto de traços, quadrados planetários, finalidades prontas, elementos e linhas dos pontos riscados) e as FONTES da pesquisa.
Nada daqui é aprendizado do Nerael; o código é infraestrutura minha. Toda tradição aparece como tradição: o programa não promete efeito.

FONTES CONSULTADAS (pesquisa na internet em 06/12/2026; a qualidade de cada uma está dita):
 - Letras condensadas: Austin Osman Spare, The Book of Pleasure (1913), e a sistematização de Peter J. Carroll, Liber Null & Psychonaut (1987). Passos em circulação são
   resumos de blogs e reconstruções; as datas variam de um site para outro (confiança: média).
 - Roda de letras: variante A–Z da "Rosa-Cruz" da Golden Dawn (liga as letras da frase em ordem sobre um diagrama). O original usa 22 letras hebraicas; aqui o alfabeto é o
   latino. Origem do método é discutida (confiança: média-baixa).
 - Quadrados planetários (kameas): Agrippa, De Occulta Philosophia, livro II. Ordem Saturno 3, Júpiter 4, Marte 5, Sol 6, Vênus 7, Mercúrio 8, Lua 9; constantes mágicas
   15, 34, 65, 111, 175, 260, 369 (conferidas aqui por conta; confiança: alta para os quadrados, média para o modo de traçar, que é prática moderna).
 - Pontos riscados (Umbanda): artigos acadêmicos (UFRN, Mneme; PUC-SP, tese de G. E. A. Isaac sobre Rubens Saraceni; UFC; USP) e páginas de divulgação. O que se acha
   com segurança: o ponto riscado é um conjunto de símbolos, geralmente dentro de um círculo, traçado com pemba (giz) pela ENTIDADE incorporada no médium, em momentos
   específicos do culto; o significado de cada ponto é dado pela casa/entidade. Símbolos básicos citados (Lody): cruz, seta, estrela, machado, espadim, medalhas.
   Associações citadas em página de divulgação: Iemanjá (estrela, âncora, ondas), Oxum (lua, coração), Oxóssi (flecha e arco). Isso é leitura popular, não regra.
   Por isso a Mesa chama o desenho de ESTUDO DE COMPOSIÇÃO e nunca de "ponto riscado de verdade" (confiança nas fontes: média; as acadêmicas são boas, as de divulgação não)."""

# ---------------------------------------------------------------------------- alfabeto de traços (cada letra: lista de linhas no quadrado 0..1, y para baixo)
_P = lambda *a: [tuple(a[i:i + 2]) for i in range(0, len(a), 2)]
TRACOS = {
    "A": [_P(0, 1, .5, 0, 1, 1), _P(.2, .65, .8, .65)],
    "B": [_P(0, 0, 0, 1, .65, 1, .95, .8, .95, .7, .65, .5, 0, .5), _P(0, 0, .6, 0, .9, .15, .9, .35, .6, .5)],
    "C": [_P(1, .15, .7, 0, .2, 0, 0, .25, 0, .75, .2, 1, .7, 1, 1, .85)],
    "D": [_P(0, 0, 0, 1, .6, 1, 1, .7, 1, .3, .6, 0, 0, 0)],
    "E": [_P(1, 0, 0, 0, 0, 1, 1, 1), _P(0, .5, .7, .5)],
    "F": [_P(1, 0, 0, 0, 0, 1), _P(0, .5, .7, .5)],
    "G": [_P(1, .2, .7, 0, .2, 0, 0, .25, 0, .75, .2, 1, .8, 1, 1, .75, 1, .5, .55, .5)],
    "H": [_P(0, 0, 0, 1), _P(1, 0, 1, 1), _P(0, .5, 1, .5)],
    "I": [_P(.5, 0, .5, 1), _P(.2, 0, .8, 0), _P(.2, 1, .8, 1)],
    "J": [_P(1, 0, 1, .75, .75, 1, .25, 1, 0, .75)],
    "K": [_P(0, 0, 0, 1), _P(1, 0, 0, .55), _P(.3, .4, 1, 1)],
    "L": [_P(0, 0, 0, 1, 1, 1)],
    "M": [_P(0, 1, 0, 0, .5, .6, 1, 0, 1, 1)],
    "N": [_P(0, 1, 0, 0, 1, 1, 1, 0)],
    "O": [_P(.3, 0, .7, 0, 1, .3, 1, .7, .7, 1, .3, 1, 0, .7, 0, .3, .3, 0)],
    "P": [_P(0, 1, 0, 0, .7, 0, 1, .2, 1, .4, .7, .6, 0, .6)],
    "Q": [_P(.3, 0, .7, 0, 1, .3, 1, .7, .7, 1, .3, 1, 0, .7, 0, .3, .3, 0), _P(.6, .7, 1, 1.1)],
    "R": [_P(0, 1, 0, 0, .7, 0, 1, .2, 1, .4, .7, .6, 0, .6), _P(.5, .6, 1, 1)],
    "S": [_P(1, .15, .7, 0, .3, 0, 0, .2, .2, .45, .8, .55, 1, .8, .7, 1, .3, 1, 0, .85)],
    "T": [_P(0, 0, 1, 0), _P(.5, 0, .5, 1)],
    "U": [_P(0, 0, 0, .75, .25, 1, .75, 1, 1, .75, 1, 0)],
    "V": [_P(0, 0, .5, 1, 1, 0)],
    "W": [_P(0, 0, .25, 1, .5, .4, .75, 1, 1, 0)],
    "X": [_P(0, 0, 1, 1), _P(1, 0, 0, 1)],
    "Y": [_P(0, 0, .5, .5, 1, 0), _P(.5, .5, .5, 1)],
    "Z": [_P(0, 0, 1, 0, 0, 1, 1, 1)],
}

# ---------------------------------------------------------------------------- quadrados planetários de Agrippa (linhas de cima para baixo)
PLANETAS = [
    {"id": "saturno", "nome": "Saturno", "ordem": 3, "constante": 15, "para": "limites, estrutura, proteção, paciência"},
    {"id": "jupiter", "nome": "Júpiter", "ordem": 4, "constante": 34, "para": "crescimento, trabalho, generosidade, prosperidade"},
    {"id": "marte", "nome": "Marte", "ordem": 5, "constante": 65, "para": "coragem, energia, disposição, firmeza"},
    {"id": "sol", "nome": "Sol", "ordem": 6, "constante": 111, "para": "clareza, vitalidade, foco, reconhecimento"},
    {"id": "venus", "nome": "Vênus", "ordem": 7, "constante": 175, "para": "afeto, harmonia, beleza, criatividade"},
    {"id": "mercurio", "nome": "Mercúrio", "ordem": 8, "constante": 260, "para": "comunicação, estudo, memória, raciocínio"},
    {"id": "lua", "nome": "Lua", "ordem": 9, "constante": 369, "para": "intuição, sono e sonhos, ciclos, calma"},
]
QUADRADOS = {
    "saturno": [[4, 9, 2], [3, 5, 7], [8, 1, 6]],
    "jupiter": [[4, 14, 15, 1], [9, 7, 6, 12], [5, 11, 10, 8], [16, 2, 3, 13]],
    "marte": [[11, 24, 7, 20, 3], [4, 12, 25, 8, 16], [17, 5, 13, 21, 9], [10, 18, 1, 14, 22], [23, 6, 19, 2, 15]],
    "sol": [[6, 32, 3, 34, 35, 1], [7, 11, 27, 28, 8, 30], [19, 14, 16, 15, 23, 24], [18, 20, 22, 21, 17, 13], [25, 29, 10, 9, 26, 12], [36, 5, 33, 4, 2, 31]],
    "venus": [[22, 47, 16, 41, 10, 35, 4], [5, 23, 48, 17, 42, 11, 29], [30, 6, 24, 49, 18, 36, 12], [13, 31, 7, 25, 43, 19, 37],
              [38, 14, 32, 1, 26, 44, 20], [21, 39, 8, 33, 2, 27, 45], [46, 15, 40, 9, 34, 3, 28]],
    "mercurio": [[8, 58, 59, 5, 4, 62, 63, 1], [49, 15, 14, 52, 53, 11, 10, 56], [41, 23, 22, 44, 45, 19, 18, 48], [32, 34, 35, 29, 28, 38, 39, 25],
                 [40, 26, 27, 37, 36, 30, 31, 33], [17, 47, 46, 20, 21, 43, 42, 24], [9, 55, 54, 12, 13, 51, 50, 16], [64, 2, 3, 61, 60, 6, 7, 57]],
    "lua": [[37, 78, 29, 70, 21, 62, 13, 54, 5], [6, 38, 79, 30, 71, 22, 63, 14, 46], [47, 7, 39, 80, 31, 72, 23, 55, 15], [16, 48, 8, 40, 81, 32, 64, 24, 56],
            [57, 17, 49, 9, 41, 73, 33, 65, 25], [26, 58, 18, 50, 1, 42, 74, 34, 66], [67, 27, 59, 10, 51, 2, 43, 75, 35], [36, 68, 19, 60, 11, 52, 3, 44, 76],
            [77, 28, 69, 20, 61, 12, 53, 4, 45]],
}

# ---------------------------------------------------------------------------- finalidades prontas (frase na primeira pessoa, no presente, em positivo: o jeito mais repetido nas fontes)
FINALIDADES = [
    {"id": "calma", "nome": "Calma", "frase": "Eu estou calmo e respiro com tranquilidade", "planeta": "lua", "linha": "universo"},
    {"id": "foco", "nome": "Foco no estudo", "frase": "Eu estudo com foco e entendo com clareza", "planeta": "sol", "linha": "luz"},
    {"id": "memoria", "nome": "Memória", "frase": "Eu lembro com facilidade o que aprendo", "planeta": "mercurio", "linha": "luz"},
    {"id": "coragem", "nome": "Coragem", "frase": "Eu ajo com coragem e firmeza", "planeta": "marte", "linha": "basico"},
    {"id": "protecao", "nome": "Proteção e segurança", "frase": "Eu estou protegido e em segurança", "planeta": "saturno", "linha": "protecao"},
    {"id": "limites", "nome": "Limites", "frase": "Eu sei dizer não com firmeza e gentileza", "planeta": "saturno", "linha": "protecao"},
    {"id": "sono", "nome": "Sono e sonhos", "frase": "Eu durmo profundamente e acordo descansado", "planeta": "lua", "linha": "lua_amor"},
    {"id": "trabalho", "nome": "Trabalho com constância", "frase": "Meu trabalho avança com ordem e constância", "planeta": "jupiter", "linha": "basico"},
    {"id": "dinheiro", "nome": "Cuidar do dinheiro", "frase": "Eu cuido bem do meu dinheiro e ele cresce com constância", "planeta": "jupiter", "linha": "mata"},
    {"id": "relacoes", "nome": "Relações", "frase": "Eu me relaciono com respeito, afeto e verdade", "planeta": "venus", "linha": "lua_amor"},
    {"id": "comunicacao", "nome": "Falar e escutar", "frase": "Eu falo com clareza e escuto com atenção", "planeta": "mercurio", "linha": "basico"},
    {"id": "criatividade", "nome": "Criatividade", "frase": "Minhas ideias surgem livres e eu as realizo", "planeta": "venus", "linha": "cura"},
    {"id": "saude", "nome": "Disposição e saúde", "frase": "Eu cuido do meu corpo e tenho disposição", "planeta": "sol", "linha": "cura"},
    {"id": "intuicao", "nome": "Intuição", "frase": "Eu escuto minha intuição e decido com serenidade", "planeta": "lua", "linha": "mar"},
    {"id": "gratidao", "nome": "Gratidão", "frase": "Eu reconheço o que tenho com gratidão", "planeta": "jupiter", "linha": "mar"},
    {"id": "recomeco", "nome": "Recomeço", "frase": "Eu começo de novo com leveza e confiança", "planeta": "sol", "linha": "mata"},
]

# ---------------------------------------------------------------------------- elementos do estudo de ponto riscado (desenho em código) e linhas
ELEMENTOS = {
    "circulo": {"nome": "Círculo", "leitura": "o conjunto dos símbolos costuma vir dentro de um círculo, que a literatura lê como o universo que reúne os seres (artigo da UFRN)", "base": True},
    "cruz": {"nome": "Cruz", "leitura": "símbolo básico citado na literatura (Lody); páginas de divulgação a leem como os quatro elementos (leitura popular, não acadêmica)"},
    "seta": {"nome": "Seta", "leitura": "símbolo básico citado na literatura (Lody); direção, caminho"},
    "flecha_arco": {"nome": "Flecha e arco", "leitura": "associada a Oxóssi em página de divulgação; a leitura depende da casa"},
    "estrela5": {"nome": "Estrela de cinco pontas", "leitura": "a estrela é símbolo básico citado (Lody); associada a Iemanjá em divulgação. A leitura da estrela de cinco pontas varia muito de casa para casa"},
    "estrela6": {"nome": "Estrela de seis pontas", "leitura": "dois triângulos entrelaçados; leitura varia conforme a casa (não achei fonte acadêmica com um sentido único)"},
    "ancora": {"nome": "Âncora", "leitura": "associada a Iemanjá em página de divulgação"},
    "ondas": {"nome": "Ondas", "leitura": "associadas a Iemanjá em página de divulgação"},
    "lua": {"nome": "Lua crescente", "leitura": "associada a Oxum em página de divulgação"},
    "coracao": {"nome": "Coração", "leitura": "associado a Oxum em página de divulgação"},
    "machado": {"nome": "Machado", "leitura": "símbolo básico citado na literatura (Lody)"},
    "espadim": {"nome": "Espadim", "leitura": "símbolo básico citado na literatura (Lody)"},
    "triangulo": {"nome": "Triângulo", "leitura": "forma básica de composição; sem leitura única nas fontes"},
    "tridente": {"nome": "Tridente", "leitura": "forma de composição; as fontes que li não dão um sentido único, e a leitura é da casa"},
    "raio": {"nome": "Raio", "leitura": "forma de composição; sem leitura única nas fontes"},
    "folha": {"nome": "Folha", "leitura": "forma de composição (mata, cura); sem leitura única nas fontes"},
    "sol": {"nome": "Sol", "leitura": "forma de composição (luz); sem leitura única nas fontes"},
    "espiral": {"nome": "Espiral", "leitura": "forma de composição (ciclo, caminho); sem leitura única nas fontes"},
}
LINHAS = [
    {"id": "basico", "nome": "Símbolos básicos da literatura", "elementos": ["cruz", "seta", "estrela5", "machado", "espadim"], "origem": "lista de símbolos básicos citada por Lody em fontes acadêmicas"},
    {"id": "mar", "nome": "Águas do mar (como citado em divulgação)", "elementos": ["estrela5", "ancora", "ondas"], "origem": "página de divulgação associa estes símbolos a Iemanjá"},
    {"id": "lua_amor", "nome": "Lua e coração (como citado em divulgação)", "elementos": ["lua", "coracao", "estrela5"], "origem": "página de divulgação associa lua e coração a Oxum"},
    {"id": "mata", "nome": "Mata e caminho (como citado em divulgação)", "elementos": ["flecha_arco", "folha", "seta"], "origem": "página de divulgação associa flecha e arco a Oxóssi; a folha é composição livre"},
    {"id": "universo", "nome": "Círculo e ciclo (composição livre)", "elementos": ["espiral", "lua", "estrela6"], "origem": "composição livre do Laboratório; sem atribuição a casa ou entidade"},
    {"id": "luz", "nome": "Luz e clareza (composição livre)", "elementos": ["sol", "estrela6", "seta"], "origem": "composição livre do Laboratório; sem atribuição a casa ou entidade"},
    {"id": "protecao", "nome": "Limite e proteção (composição livre)", "elementos": ["cruz", "triangulo", "estrela5"], "origem": "composição livre do Laboratório; sem atribuição a casa ou entidade"},
    {"id": "cura", "nome": "Crescer e cuidar (composição livre)", "elementos": ["folha", "espiral", "sol"], "origem": "composição livre do Laboratório; sem atribuição a casa ou entidade"},
]

AVISO_PONTO = ("Estudo de desenho, não é ponto riscado de verdade. Na Umbanda o ponto riscado é traçado com pemba pela entidade incorporada, em momentos do culto, e o "
               "significado é dado pela casa. Aqui só se combinam formas citadas na literatura. Se você pratica, vale o que o seu dirigente ensina.")
AVISO_SIGILO = ("Sigilo é um exercício de intenção e atenção. O Laboratório não mede nem promete efeito no mundo: o que se mede aqui é só o que se pode medir "
                "(quanto o desenho muda quando a frase muda, quão simples é de refazer).")
