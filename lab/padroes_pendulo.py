# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · DADOS da Mesa de pêndulo (gráficos de radiestesia). Claude, 06/12/2026 (pedido do doug).
Só dados. Cada gráfico: forma (leque = meio círculo, rosa = círculo inteiro, regua = escala em linha), rótulos, para que serve, como usar e a FONTE.

FONTES CONSULTADAS (pesquisa na internet em 06/12/2026):
 - Tipos de gráfico de pêndulo (sim/não, porcentagem 0 a 100, alfabeto e números, cores, chakras, linha do tempo, emoções): guias de pêndulo em inglês
   (Elements of Pendulum Dowsing, Leanpub; "Advanced Pendulum Charts", Mystic Ryst) e o artigo "O que são gráficos de radiestesia" (TNH1). Qualidade: guias de
   divulgação, não científicos (confiança: média-baixa). O gráfico de porcentagem em leque e o "contar de 10 em 10 até o pêndulo dizer sim" aparecem num caderno de radiestesia.
 - Radiestesia: descrita como prática, com gráficos "representações geométricas" usadas por radiestesistas e radiônicos; fluxo comum: o pêndulo escolhe o gráfico e o
   testemunho (amostra ou intenção escrita) fica sobre ele. Pêndulo de Chaumery-Bélizal citado como pêndulo técnico "de formas" (lojas e livros de radiestesia).
 - Biômetro/escala de Bovis: aparece como régua numérica de vibração em lojas de radiestesia. Os números (0 a 10 000; 6 500 como referência) vêm do que se repete na literatura
   radiestésica; NÃO consegui confirmá-los numa fonte que eu pudesse abrir (confiança: baixa). Outro "biômetro" (o de Baraduc) é um instrumento diferente, de agulha.
 - "Rosa de Mager": procurei e não achei nenhuma fonte; por isso NÃO está no catálogo.
 - O QUE A CIÊNCIA DIZ (para não esconder): os movimentos do pêndulo são explicados pelo efeito ideomotor, pequenos movimentos involuntários de quem o segura
   (Britannica; Neuroscience of Consciousness, 2017, PMC5858027; McGill OSS; Univ. de Illinois). Os testes controlados de radiestesia não passam do acaso. Por isso a
   Mesa tem o TESTE CEGO: o programa sorteia o alvo, tranca, e só mostra depois do seu palpite; o resultado é comparado com o acaso (conta exata)."""

AVISO_PENDULO = ("Prática tradicional, tratada aqui como tradição. Os estudos controlados mostram que o pêndulo responde por pequenos movimentos involuntários de quem o segura "
                 "(efeito ideomotor), e a radiestesia não passa do acaso nos testes cegos. O que o Laboratório faz: dá os gráficos e, se você quiser, mede o seu desempenho contra o acaso.")

C_FRIAS = ["#7fa7c9", "#8fbf9f", "#c9b27f", "#b78fa7", "#8fb3b3", "#b7a98f"]

# forma: leque (meio círculo, 180°) | rosa (círculo inteiro) | regua (escala em linha); cores: opcional, uma por rótulo
GRAFICOS = [
    {"id": "sim_nao", "nome": "Sim, reformule ou não", "forma": "leque", "rotulos": ["SIM", "REFORMULE", "NÃO"], "grupo": "Perguntas",
     "para_que": "responder perguntas fechadas; o do meio serve quando a pergunta está mal feita",
     "como_usar": "Pergunta curta, que só admita sim ou não. Segure o pêndulo sobre o ponto central, em baixo, e deixe-o parado antes de perguntar.",
     "fonte": "guias de pêndulo (gráfico mais comum); acréscimo 'reformule' é uso corrente", "confianca": "média"},
    {"id": "sim_nao_4", "nome": "Sim, não, reformule, agora não", "forma": "rosa", "rotulos": ["SIM", "NÃO", "REFORMULE", "AGORA NÃO"], "grupo": "Perguntas",
     "para_que": "como o anterior, com o 'agora não' para perguntas de momento", "como_usar": "Igual ao anterior; 'agora não' = a resposta existe, mas não é a hora.",
     "fonte": "guias de pêndulo (sim/não com 'talvez' ou 'agora não')", "confianca": "média"},
    {"id": "porcentagem", "nome": "Porcentagem (0 a 100)", "forma": "leque", "rotulos": [str(x) for x in range(0, 101, 10)], "grupo": "Medidas",
     "para_que": "dizer o quanto algo é verdadeiro, completo ou provável", "como_usar": "Pergunte 'em que porcentagem…?'. Variante: contar 10, 20, 30… até o pêndulo dizer sim.",
     "fonte": "guias de pêndulo e caderno de radiestesia (leque de porcentagem, contagem de 10 em 10)", "confianca": "média"},
    {"id": "escala_0a10", "nome": "Escala de 0 a 10", "forma": "leque", "rotulos": [str(x) for x in range(0, 11)], "grupo": "Medidas",
     "para_que": "notas de 0 a 10 (intensidade, urgência, conforto)", "como_usar": "Pergunte pela nota; leia onde o pêndulo se inclina.", "fonte": "variação do gráfico de porcentagem",
     "confianca": "média-baixa"},
    {"id": "numeros_0a9", "nome": "Números de 0 a 9", "forma": "leque", "rotulos": [str(x) for x in range(10)], "grupo": "Medidas",
     "para_que": "formar números dígito a dígito", "como_usar": "Um dígito por vez, anotando. Bom para datas e quantidades pequenas.",
     "fonte": "guias de pêndulo (gráfico de números)", "confianca": "média"},
    {"id": "alfabeto", "nome": "Alfabeto (A a Z)", "forma": "leque", "rotulos": [chr(65 + i) for i in range(26)], "grupo": "Medidas",
     "para_que": "soletrar palavras ou nomes letra a letra", "como_usar": "Uma letra por vez, anotando. As letras são estreitas: use um gráfico grande, impresso.",
     "fonte": "guias de pêndulo (gráfico de alfabeto)", "confianca": "média"},
    {"id": "relogio_12", "nome": "Relógio (1 a 12)", "forma": "rosa", "rotulos": [str(x) for x in range(1, 13)], "grupo": "Tempo",
     "para_que": "horas, meses ou prazos em 12 partes", "como_usar": "Defina antes se o gráfico vale para horas ou meses.", "fonte": "guias de pêndulo (gráficos de linha do tempo)",
     "confianca": "média-baixa"},
    {"id": "dias_semana", "nome": "Dias da semana", "forma": "leque", "rotulos": ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"], "grupo": "Tempo",
     "para_que": "escolher um dia da semana", "como_usar": "Pergunta aberta sobre o melhor dia.", "fonte": "montagem do Laboratório a partir dos gráficos de tempo", "confianca": "baixa"},
    {"id": "meses", "nome": "Meses do ano", "forma": "rosa", "rotulos": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"], "grupo": "Tempo",
     "para_que": "escolher um mês", "como_usar": "Pergunta aberta sobre o mês.", "fonte": "montagem do Laboratório a partir dos gráficos de tempo", "confianca": "baixa"},
    {"id": "turno", "nome": "Turno do dia", "forma": "rosa", "rotulos": ["Madrugada", "Manhã", "Tarde", "Noite"], "grupo": "Tempo",
     "para_que": "escolher a parte do dia", "como_usar": "Pergunta aberta sobre o melhor turno.", "fonte": "montagem do Laboratório", "confianca": "baixa"},
    {"id": "fases_lua", "nome": "Fases da Lua", "forma": "rosa", "rotulos": ["Nova", "Crescente", "Quarto cresc.", "Gibosa cresc.", "Cheia", "Gibosa ming.", "Quarto ming.", "Minguante"], "grupo": "Tempo",
     "para_que": "escolher uma fase da Lua", "como_usar": "Pergunta aberta sobre a fase.", "fonte": "montagem do Laboratório (as 8 fases são astronômicas)", "confianca": "média"},
    {"id": "direcoes", "nome": "Direções (rosa dos ventos)", "forma": "rosa", "rotulos": ["N", "NE", "L", "SE", "S", "SO", "O", "NO"], "grupo": "Lugar",
     "para_que": "escolher uma direção (para onde ir, onde procurar, onde colocar a cama)", "como_usar": "Alinhe o gráfico com o norte real, com uma bússola.",
     "fonte": "gráfico clássico de radiestesia de procura", "confianca": "média-baixa"},
    {"id": "cores", "nome": "Cores do arco-íris", "forma": "leque", "rotulos": ["Vermelho", "Laranja", "Amarelo", "Verde", "Azul", "Anil", "Violeta"], "grupo": "Símbolos",
     "cores": ["#c98a8a", "#cfa07a", "#cfc27a", "#8fbf9f", "#7fa7c9", "#8f93c9", "#b78fc9"],
     "para_que": "escolher uma cor", "como_usar": "Pergunta aberta sobre a cor. As cores aqui são suaves de propósito.", "fonte": "guias de pêndulo (gráfico de cores)", "confianca": "média"},
    {"id": "chakras", "nome": "Os sete chakras", "forma": "leque", "rotulos": ["Raiz", "Sacral", "Plexo solar", "Cardíaco", "Laríngeo", "Frontal", "Coronário"], "grupo": "Símbolos",
     "cores": ["#c98a8a", "#cfa07a", "#cfc27a", "#8fbf9f", "#7fa7c9", "#8f93c9", "#b78fc9"],
     "para_que": "tradição dos chakras como mapa simbólico do corpo e da atenção", "como_usar": "Pergunta aberta; é leitura simbólica, não diagnóstico.",
     "fonte": "guias de pêndulo (gráfico de chakras); cores tradicionais", "confianca": "média"},
    {"id": "elementos", "nome": "Quatro elementos", "forma": "rosa", "rotulos": ["Terra", "Água", "Fogo", "Ar"], "grupo": "Símbolos",
     "para_que": "escolher um elemento simbólico", "como_usar": "Pergunta aberta.", "fonte": "tradição dos quatro elementos; montagem do Laboratório", "confianca": "média-baixa"},
    {"id": "humor", "nome": "Estado de ânimo", "forma": "rosa", "rotulos": ["Calma", "Alegria", "Tristeza", "Raiva", "Medo", "Cansaço", "Ansiedade", "Confiança"], "grupo": "Símbolos",
     "para_que": "dar nome ao que você sente; vale como exercício de atenção", "como_usar": "Use para se perguntar o que sente. Não substitui conversar com alguém nem cuidado profissional.",
     "fonte": "guias de pêndulo (gráfico de emoções)", "confianca": "média-baixa"},
    {"id": "vibracao_3", "nome": "Vibração: baixa, média ou alta", "forma": "leque", "rotulos": ["Baixa", "Média", "Alta"], "grupo": "Vibração",
     "cores": ["#7fa7c9", "#8fbf9f", "#c9b27f"], "para_que": "o 'gráfico de vibração' em três níveis, o mais simples", "como_usar": "Pergunta: 'a vibração disto é…?'. Leitura simbólica.",
     "fonte": "montagem do Laboratório a partir dos gráficos de radiestesia", "confianca": "baixa"},
    {"id": "polaridade", "nome": "Polaridade (+, 0, −)", "forma": "leque", "rotulos": ["+ positivo", "0 neutro", "− negativo"], "grupo": "Vibração",
     "para_que": "indicar se algo soa favorável, neutro ou desfavorável", "como_usar": "Pergunta: 'isto é favorável?'. Leitura simbólica.",
     "fonte": "montagem do Laboratório a partir dos gráficos de radiestesia", "confianca": "baixa"},
    {"id": "bovis", "nome": "Escala de Bovis (0 a 10 000)", "forma": "regua", "rotulos": [str(x) for x in range(0, 10001, 500)], "grupo": "Vibração", "marca": "6500",
     "para_que": "régua de vibração da radiestesia: mede 'o quanto' em unidades Bovis", "como_usar": "Passe o pêndulo ou o dedo ao longo da régua e leia onde ele reage; 6 500 é o ponto de referência que a literatura radiestésica costuma citar.",
     "fonte": "lojas e livros de radiestesia; números NÃO confirmados em fonte aberta (confiança baixa)", "confianca": "baixa",
     "nota": "Os valores 0 a 10 000 e 6 500 vêm do que se repete na literatura de radiestesia. Não consegui confirmá-los numa fonte que eu pudesse abrir. É tradição, não medida."},
]
GRUPOS = ["Perguntas", "Medidas", "Tempo", "Lugar", "Símbolos", "Vibração"]

# 06/12/2026: gráficos extras (regiões, foto 3x4 e mais variações) ficam em padroes_pendulo_extra.py
from .padroes_pendulo_extra import GRAFICOS_EXTRA, GRUPOS_EXTRA  # noqa: E402
GRAFICOS.extend(GRAFICOS_EXTRA)
GRUPOS.extend(g for g in GRUPOS_EXTRA if g not in GRUPOS)
