# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · gráficos de pêndulo EXTRAS (06/12/2026, pedido do doug).
Dois tipos novos de desenho, além do leque/rosa/régua:
 - REGIÕES: o gráfico tem faixas por assunto (ex.: Cabeça, Tórax, Abdômen...), com o nome da região na borda e os itens dentro;
 - FOTO: um retângulo 3x4 no centro (proporção de foto 3 por 4) para o consulente colar ou apoiar a foto.
Honestidade: são gráficos de organização. Os de corpo NÃO diagnosticam nada e não substituem médico: apontam uma região para você conversar com um profissional.
Cada gráfico traz em 'fonte' de onde vem. Os que são montagem do Laboratório dizem isso."""

AVISO_CORPO = ("Gráfico de organização, de uso tradicional na radiestesia. Não diagnostica nem substitui consulta: o pêndulo não detecta doença "
               "(os testes cegos não passam do acaso). Sintoma de verdade pede médico.")


def _plano(regioes):
    return [i for r in regioes for i in r["itens"]]


def _g(id_, nome, forma, grupo, para_que, como_usar, fonte, confianca="baixa", rotulos=None, regioes=None, foto=False, nota=None):
    g = {"id": id_, "nome": nome, "forma": forma, "grupo": grupo, "para_que": para_que, "como_usar": como_usar, "fonte": fonte, "confianca": confianca}
    if regioes:
        g["regioes"] = regioes
        g["rotulos"] = _plano(regioes)
    else:
        g["rotulos"] = rotulos
    if foto:
        g["foto"] = True
    if nota:
        g["nota"] = nota
    return g


CORPO = [
    {"nome": "Cabeça", "itens": ["Enxaqueca", "Sinusite", "Tensão", "Visão", "Audição", "Dentes"]},
    {"nome": "Pescoço", "itens": ["Garganta", "Tireoide", "Cervical"]},
    {"nome": "Tórax", "itens": ["Coração", "Pulmão", "Pressão", "Costelas"]},
    {"nome": "Abdômen", "itens": ["Estômago", "Fígado", "Vesícula", "Intestino", "Pâncreas"]},
    {"nome": "Pelve", "itens": ["Rins", "Bexiga", "Quadril", "Ginecológico", "Próstata"]},
    {"nome": "Coluna", "itens": ["Lombar", "Dorsal", "Ciático"]},
    {"nome": "Braços", "itens": ["Ombro", "Cotovelo", "Punho e mão"]},
    {"nome": "Pernas", "itens": ["Joelho", "Tornozelo", "Pé", "Circulação"]},
    {"nome": "Geral", "itens": ["Imunidade", "Sono", "Estresse", "Hormônios", "Pele"]},
]

SISTEMAS = [
    {"nome": "Movimento", "itens": ["Ossos", "Músculos", "Articulações", "Coluna"]},
    {"nome": "Circulação", "itens": ["Coração", "Veias", "Sangue", "Linfa"]},
    {"nome": "Respiração", "itens": ["Pulmões", "Vias aéreas"]},
    {"nome": "Digestão", "itens": ["Estômago", "Intestino fino", "Intestino grosso", "Fígado", "Pâncreas"]},
    {"nome": "Controle", "itens": ["Cérebro", "Nervos", "Hormônios", "Olhos"]},
    {"nome": "Defesa", "itens": ["Pele", "Imunidade", "Rins"]},
]

VITAMINAS = [
    {"nome": "Vitaminas", "itens": ["A", "B1", "B2", "B3", "B6", "B9", "B12", "C", "D", "E", "K"]},
    {"nome": "Minerais", "itens": ["Ferro", "Cálcio", "Magnésio", "Zinco", "Potássio", "Sódio", "Selênio", "Iodo"]},
]

VIDA = [
    {"nome": "Corpo", "itens": ["Saúde", "Energia", "Sono", "Alimentação"]},
    {"nome": "Mente", "itens": ["Foco", "Memória", "Estudo", "Decisões"]},
    {"nome": "Relações", "itens": ["Família", "Amor", "Amigos", "Colegas"]},
    {"nome": "Recursos", "itens": ["Dinheiro", "Casa", "Carreira", "Projetos"]},
]

GRAFICOS_EXTRA = [
    _g("corpo_regioes", "Corpo por regiões (meia-lua com foto)", "leque", "Corpo",
       "apontar a região do corpo sobre a qual o consulente quer conversar; a foto 3x4 dele fica no centro",
       "Cole ou apoie a foto 3x4 do consulente no quadrado central. Pergunta: 'qual região pede atenção?'. Depois passe para o gráfico de sistemas ou leve a um profissional de saúde.",
       "montagem do Laboratório: divisão anatômica convencional do corpo; a ideia de 'foto no centro' é de uso corrente em mesas radiestésicas", "baixa",
       regioes=CORPO, foto=True, nota=AVISO_CORPO),
    _g("corpo_regioes_rosa", "Corpo por regiões (círculo com foto)", "rosa", "Corpo",
       "o mesmo mapa do corpo em círculo inteiro, com a foto 3x4 do consulente no meio",
       "Igual ao anterior. O círculo dá setores um pouco mais largos.",
       "montagem do Laboratório (mesma divisão do corpo em círculo)", "baixa", regioes=CORPO, foto=True, nota=AVISO_CORPO),
    _g("corpo_sistemas", "Corpo por sistemas", "rosa", "Corpo",
       "organizar a conversa por sistemas do corpo (movimento, circulação, respiração, digestão, controle, defesa)",
       "Pergunta: 'qual sistema pede atenção?'.",
       "montagem do Laboratório: classificação escolar dos sistemas do corpo", "baixa", regioes=SISTEMAS, foto=False, nota=AVISO_CORPO),
    _g("vitaminas_minerais", "Vitaminas e minerais", "leque", "Corpo",
       "apontar um nutriente para ler sobre ele ou conversar com nutricionista",
       "Pergunta: 'sobre qual nutriente devo me informar?'. É só um sorteio de assunto; não indica falta nem excesso.",
       "montagem do Laboratório: lista de vitaminas e minerais mais citados", "baixa", regioes=VITAMINAS, nota=AVISO_CORPO),
    _g("areas_vida", "Áreas da vida por grupos", "rosa", "Vida",
       "escolher qual área da vida olhar agora, organizada em quatro grupos",
       "Pergunta: 'em qual área devo pôr atenção hoje?'.",
       "montagem do Laboratório", "baixa", regioes=VIDA),
    _g("certeza_5", "Certeza em cinco graus", "leque", "Perguntas",
       "dar nuance ao sim/não: sim forte, sim, neutro, não, não forte",
       "Pergunta fechada; leia a posição e o 'peso'.", "montagem do Laboratório a partir do gráfico de sim/não", "baixa",
       rotulos=["SIM forte", "sim", "neutro", "não", "NÃO forte"]),
    _g("passado_futuro", "Passado, presente e futuro", "leque", "Tempo",
       "dizer a que tempo uma questão pertence", "Pergunta: 'isto vem de onde, do tempo?'.", "montagem do Laboratório", "baixa",
       rotulos=["Passado", "Presente", "Futuro"]),
    _g("origem_4", "Origem: física, emocional, mental ou espiritual", "rosa", "Símbolos",
       "classificar de onde parece vir um incômodo ou uma questão (divisão em quatro planos usada em várias tradições)",
       "Pergunta: 'de qual plano vem?'.", "tradições esotéricas ocidentais (quatro planos); montagem do Laboratório", "baixa",
       rotulos=["Física", "Emocional", "Mental", "Espiritual"]),
    _g("estacoes", "Estações do ano", "rosa", "Tempo", "dizer a estação de um evento ou de um pedido", "Pergunta: 'em que estação?'.",
       "calendário", "média", rotulos=["Primavera", "Verão", "Outono", "Inverno"]),
    _g("horas_24", "Horas do dia (0 a 23)", "rosa", "Tempo", "dizer a hora do dia de um evento", "Pergunta: 'a que horas?'.",
       "relógio de 24 horas; montagem do Laboratório", "média", rotulos=[str(x) for x in range(24)]),
    _g("dias_mes", "Dias do mês (1 a 31)", "rosa", "Tempo", "dizer o dia do mês de um evento", "Pergunta: 'em que dia do mês?'.",
       "calendário", "média", rotulos=[str(x) for x in range(1, 32)]),
    _g("dezenas", "Dezenas (0 a 90)", "leque", "Medidas", "primeiro dígito de um número de dois dígitos (use junto com o gráfico de 0 a 9)",
       "Primeiro a dezena, depois a unidade.", "montagem do Laboratório", "baixa", rotulos=[str(x) for x in range(0, 100, 10)]),
    _g("signos", "Os doze signos", "rosa", "Símbolos", "apontar um signo (tema, período ou perfil de conversa)",
       "Pergunta: 'qual signo fala desta questão?'. Leitura simbólica.", "zodíaco tropical (nomes e ordem)", "média",
       rotulos=["Áries", "Touro", "Gêmeos", "Câncer", "Leão", "Virgem", "Libra", "Escorpião", "Sagitário", "Capricórnio", "Aquário", "Peixes"]),
    _g("planetas", "Os sete planetas clássicos", "leque", "Símbolos", "apontar um dos sete 'planetas' da tradição antiga",
       "Pergunta: 'qual influência simbólica aparece?'.", "astrologia tradicional (Sol, Lua e os cinco planetas visíveis)", "média",
       rotulos=["Sol", "Lua", "Mercúrio", "Vênus", "Marte", "Júpiter", "Saturno"]),
    _g("notas", "Notas musicais", "leque", "Símbolos", "apontar uma nota (para escolher um tom, um som ou uma melodia)", "Pergunta: 'qual nota?'.",
       "escala diatônica de dó", "média", rotulos=["Dó", "Ré", "Mi", "Fá", "Sol", "Lá", "Si"]),
    _g("direcoes_16", "Direções em 16 pontos", "rosa", "Lugar", "indicar a direção com mais precisão que a rosa dos ventos de 8",
       "Pergunta: 'em que direção?'.", "rosa dos ventos de 16 pontos", "média",
       rotulos=["N", "NNE", "NE", "ENE", "L", "ESE", "SE", "SSE", "S", "SSO", "SO", "OSO", "O", "ONO", "NO", "NNO"]),
    _g("comodos", "Cômodos da casa", "rosa", "Lugar", "indicar onde procurar algo dentro de casa ou onde um assunto 'mora'",
       "Pergunta: 'em que cômodo?'.", "montagem do Laboratório", "baixa",
       rotulos=["Sala", "Cozinha", "Quarto", "Banheiro", "Corredor", "Escritório", "Garagem", "Quintal", "Varanda", "Despensa"]),
    _g("prioridade", "Prioridade", "leque", "Perguntas", "ordenar o que fazer primeiro", "Pergunta: 'qual a prioridade disto?'.",
       "montagem do Laboratório", "baixa", rotulos=["Urgente", "Hoje", "Esta semana", "Este mês", "Depois", "Deixe"]),
]

GRUPOS_EXTRA = ["Corpo", "Vida"]
