# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · módulos simbólicos (M6): I Ching, runas, cabala (gematria e Árvore da Vida), sigilos e geometria sagrada. Claude, 01/12/2026.

Natureza (dita em toda tela): são tradições simbólicas e culturais. O programa mostra COMO a conta é feita e de onde ela vem; não afirma poder sobrenatural e não indica dezena
nem aposta. Tudo aqui foi escrito do zero (nenhum código de terceiros); as tabelas são fatos públicos (nomes e ordens tradicionais) conferidos por testes de estrutura;
os textos curtos de sentido são palavras minhas, não de livro com dono (Wilhelm-Baynes, Faubion e outros ficam de fora).
Pesquisa online de 01/12/2026 (links na seção 30 do documento de domingo): probabilidades das moedas e das varetas do I Ching, os 24 runas e as três ættir, valores da gematria
(método padrão e o das letras finais), os 22 caminhos da Árvore da Vida (atribuição Golden Dawn) e o método da letra de Spare."""
import math
import secrets
import unicodedata

from . import textos_simbolos as TX
from . import textos_simbolos2 as TX2

# ====================================================================== I CHING
# trigramas: linhas de BAIXO para CIMA (1 = yang, linha inteira; 0 = yin, linha partida)
TRIGRAMAS = {
    "qian": {"simbolo": "☰", "linhas": (1, 1, 1), "nome": "Qian", "imagem": "Céu"},
    "zhen": {"simbolo": "☳", "linhas": (1, 0, 0), "nome": "Zhen", "imagem": "Trovão"},
    "kan": {"simbolo": "☵", "linhas": (0, 1, 0), "nome": "Kan", "imagem": "Água"},
    "gen": {"simbolo": "☶", "linhas": (0, 0, 1), "nome": "Gen", "imagem": "Montanha"},
    "kun": {"simbolo": "☷", "linhas": (0, 0, 0), "nome": "Kun", "imagem": "Terra"},
    "xun": {"simbolo": "☴", "linhas": (0, 1, 1), "nome": "Xun", "imagem": "Vento"},
    "li": {"simbolo": "☲", "linhas": (1, 0, 1), "nome": "Li", "imagem": "Fogo"},
    "dui": {"simbolo": "☱", "linhas": (1, 1, 0), "nome": "Dui", "imagem": "Lago"},
}
ORDEM_TRI = ["qian", "zhen", "kan", "gen", "kun", "xun", "li", "dui"]
# sequência do Rei Wen: TABELA[trigrama de baixo][trigrama de cima] = número do hexagrama
_TAB = [
    [1, 34, 5, 26, 11, 9, 14, 43],
    [25, 51, 3, 27, 24, 42, 21, 17],
    [6, 40, 29, 4, 7, 59, 64, 47],
    [33, 62, 39, 52, 15, 53, 56, 31],
    [12, 16, 8, 23, 2, 20, 35, 45],
    [44, 32, 48, 18, 46, 57, 50, 28],
    [13, 55, 63, 22, 36, 37, 30, 49],
    [10, 54, 60, 41, 19, 61, 38, 58],
]
NOMES_HEX = [None, ("Qian", "O Criativo"), ("Kun", "O Receptivo"), ("Zhun", "Dificuldade inicial"), ("Meng", "Imaturidade"), ("Xu", "Espera"), ("Song", "Conflito"), ("Shi", "O exército"),
             ("Bi", "União"), ("Xiao Xu", "Pequena acumulação"), ("Lü", "Conduta"), ("Tai", "Paz"), ("Pi", "Estagnação"), ("Tong Ren", "Comunidade"), ("Da You", "Grande posse"),
             ("Qian", "Humildade"), ("Yu", "Entusiasmo"), ("Sui", "Seguir"), ("Gu", "Reparar o estragado"), ("Lin", "Aproximação"), ("Guan", "Contemplação"), ("Shi He", "Morder através"),
             ("Bi", "Ornamento"), ("Bo", "Desintegração"), ("Fu", "Retorno"), ("Wu Wang", "Inocência"), ("Da Xu", "Grande acumulação"), ("Yi", "Nutrição"), ("Da Guo", "Grande excesso"),
             ("Kan", "O Abismal"), ("Li", "Aderir"), ("Xian", "Influência"), ("Heng", "Duração"), ("Dun", "Retirada"), ("Da Zhuang", "Grande força"), ("Jin", "Progresso"),
             ("Ming Yi", "Luz que se apaga"), ("Jia Ren", "Família"), ("Kui", "Oposição"), ("Jian", "Obstáculo"), ("Jie", "Libertação"), ("Sun", "Diminuição"), ("Yi", "Aumento"),
             ("Guai", "Ruptura"), ("Gou", "Encontro"), ("Cui", "Reunião"), ("Sheng", "Ascensão"), ("Kun", "Exaustão"), ("Jing", "O poço"), ("Ge", "Mudança"), ("Ding", "O caldeirão"),
             ("Zhen", "O abalo"), ("Gen", "Aquietar"), ("Jian", "Desenvolvimento gradual"), ("Gui Mei", "A moça que se casa"), ("Feng", "Abundância"), ("Lü", "O viajante"),
             ("Xun", "O suave"), ("Dui", "A alegria"), ("Huan", "Dispersão"), ("Jie", "Limitação"), ("Zhong Fu", "Verdade interior"), ("Xiao Guo", "Pequeno excesso"),
             ("Ji Ji", "Depois da conclusão"), ("Wei Ji", "Antes da conclusão")]
# probabilidade de cada valor de linha: 6 = yin velha (muda), 7 = yang jovem, 8 = yin jovem, 9 = yang velho (muda)
PROB_LINHA = {"moedas": {6: 1 / 8, 7: 3 / 8, 8: 3 / 8, 9: 1 / 8}, "varetas": {6: 1 / 16, 7: 5 / 16, 8: 7 / 16, 9: 3 / 16}}


def _linhas_do_trigrama(nome):
    return TRIGRAMAS[nome]["linhas"]


def hexagrama_por_trigramas(baixo, cima):
    return _TAB[ORDEM_TRI.index(baixo)][ORDEM_TRI.index(cima)]


def trigramas_do_hexagrama(n):
    for i, b in enumerate(ORDEM_TRI):
        for j, c in enumerate(ORDEM_TRI):
            if _TAB[i][j] == n:
                return b, c
    raise ValueError("hexagrama de 1 a 64")


def linhas_do_hexagrama(n):
    """seis linhas (1 yang, 0 yin) de baixo para cima."""
    b, c = trigramas_do_hexagrama(n)
    return list(_linhas_do_trigrama(b)) + list(_linhas_do_trigrama(c))


def numero_por_linhas(linhas):
    """linhas yang/yin (1/0) de baixo para cima → número do hexagrama."""
    if len(linhas) != 6 or any(x not in (0, 1) for x in linhas):
        raise ValueError("Seis linhas, cada uma 0 ou 1.")
    inf = next(k for k, v in TRIGRAMAS.items() if v["linhas"] == tuple(linhas[:3]))
    sup = next(k for k, v in TRIGRAMAS.items() if v["linhas"] == tuple(linhas[3:]))
    return hexagrama_por_trigramas(inf, sup)


def ficha_hexagrama(n):
    b, c = trigramas_do_hexagrama(n)
    pin, pt = NOMES_HEX[n]
    texto, pergunta = TX.HEX[n]
    return {"numero": n, "pinyin": pin, "nome": pt, "texto": texto, "pergunta": pergunta, "cuidado": TX2.CUIDADO[n], "qualidade_baixo": TX2.TRIGRAMA_QUALIDADE[b], "qualidade_cima": TX2.TRIGRAMA_QUALIDADE[c], "baixo": TRIGRAMAS[b]["imagem"], "cima": TRIGRAMAS[c]["imagem"], "trigrama_baixo": b, "trigrama_cima": c,
            "simbolos": TRIGRAMAS[c]["simbolo"] + TRIGRAMAS[b]["simbolo"], "imagem": f"{TRIGRAMAS[c]['imagem']} sobre {TRIGRAMAS[b]['imagem']}", "linhas": linhas_do_hexagrama(n)}


def consulta_iching(valores):
    """valores: seis números 6/7/8/9 de baixo para cima → hexagrama, linhas mutáveis e hexagrama relacionado (as linhas mutáveis viram o oposto)."""
    if not isinstance(valores, (list, tuple)) or len(valores) != 6 or any(isinstance(v, bool) or v not in (6, 7, 8, 9) for v in valores):
        raise ValueError("Seis valores, cada um 6, 7, 8 ou 9.")
    prim = [1 if v in (7, 9) else 0 for v in valores]
    rel = [(1 - p) if v in (6, 9) else p for p, v in zip(prim, valores)]
    muda = [i + 1 for i, v in enumerate(valores) if v in (6, 9)]
    out = {"valores": list(valores), "primario": ficha_hexagrama(numero_por_linhas(prim)), "linhas_mutaveis": muda}
    out["relacionado"] = ficha_hexagrama(numero_por_linhas(rel)) if muda else None
    return out


def sortear_iching(metodo="moedas", rng=None):
    if metodo not in PROB_LINHA:
        raise ValueError("Método: moedas ou varetas.")
    rng = rng or secrets.SystemRandom()
    vals, probs = list(PROB_LINHA[metodo]), list(PROB_LINHA[metodo].values())
    linhas = [rng.choices(vals, weights=probs)[0] for _ in range(6)]
    r = consulta_iching(linhas)
    r["metodo"] = metodo
    return r


def explicacao_iching():
    return {"moedas": "Três moedas por linha (cara = 3, coroa = 2): somas 6, 7, 8 ou 9 com chances 1/8, 3/8, 3/8, 1/8.",
            "varetas": "Método das varetas de milefólio: 6, 7, 8 e 9 com chances 1/16, 5/16, 7/16, 3/16 (yin velha é mais rara que yang velho).",
            "nota": "Nos dois métodos a chance de a linha ser yin ou yang é 1/2, então cada um dos 64 hexagramas tem chance 1/64. Os métodos só diferem na frequência das linhas mutáveis.",
            "aviso": "Tradição chinesa de consulta. O programa mostra a estrutura (trigramas, linhas, hexagrama relacionado); não interpreta o futuro nem indica dezena."}


# ====================================================================== RUNAS (Elder Futhark)
RUNAS = [
    ("Fehu", "ᚠ", "f", "gado, riqueza que circula", 1), ("Uruz", "ᚢ", "u", "auroque, força bruta e saúde", 1), ("Thurisaz", "ᚦ", "th", "gigante ou espinho: limite, defesa", 1),
    ("Ansuz", "ᚨ", "a", "boca, palavra, sinal", 1), ("Raidho", "ᚱ", "r", "cavalgada, jornada, ritmo", 1), ("Kenaz", "ᚲ", "k", "tocha: luz que mostra o caminho", 1),
    ("Gebo", "ᚷ", "g", "presente, troca justa", 1), ("Wunjo", "ᚹ", "w", "alegria, bem-estar", 1),
    ("Hagalaz", "ᚺ", "h", "granizo: ruptura que vem de fora", 2), ("Nauthiz", "ᚾ", "n", "necessidade, atrito que ensina", 2), ("Isa", "ᛁ", "i", "gelo: pausa, imobilidade", 2),
    ("Jera", "ᛃ", "j", "ano, colheita no tempo certo", 2), ("Eihwaz", "ᛇ", "ei", "teixo: resistência, eixo entre mundos", 2), ("Perthro", "ᛈ", "p", "copo de dados ou sorte: o que está oculto", 2),
    ("Algiz", "ᛉ", "z", "alce: proteção, mão aberta", 2), ("Sowilo", "ᛊ", "s", "sol: energia, orientação", 2),
    ("Tiwaz", "ᛏ", "t", "o deus Tyr: justiça, sacrifício pelo certo", 3), ("Berkano", "ᛒ", "b", "bétula: crescimento, cuidado", 3), ("Ehwaz", "ᛖ", "e", "cavalo: parceria, confiança", 3),
    ("Mannaz", "ᛗ", "m", "pessoa: o humano e a comunidade", 3), ("Laguz", "ᛚ", "l", "água, lago: fluxo, intuição", 3), ("Ingwaz", "ᛜ", "ng", "o deus Ing: semente, fecundidade", 3),
    ("Dagaz", "ᛞ", "d", "dia: virada, amanhecer", 3), ("Othala", "ᛟ", "o", "herança, pertencimento", 3)]
AETTIR = {1: "primeira ætt (Fehu a Wunjo)", 2: "segunda ætt (Hagalaz a Sowilo)", 3: "terceira ætt (Tiwaz a Othala)"}
LETRA_RUNA = {"A": "ᚨ", "B": "ᛒ", "C": "ᚲ", "D": "ᛞ", "E": "ᛖ", "F": "ᚠ", "G": "ᚷ", "H": "ᚺ", "I": "ᛁ", "J": "ᛃ", "K": "ᚲ", "L": "ᛚ", "M": "ᛗ", "N": "ᚾ", "O": "ᛟ", "P": "ᛈ",
              "Q": "ᚲ", "R": "ᚱ", "S": "ᛊ", "T": "ᛏ", "U": "ᚢ", "V": "ᚢ", "W": "ᚹ", "X": "ᛉ", "Y": "ᛃ", "Z": "ᛉ"}


def tabela_runas():
    return [{"n": i + 1, "nome": n, "simbolo": s, "som": som, "sentido": sent, "reflexao": TX.RUNA_REFLEXAO[i], "sombra": TX2.SOMBRA[i], "aett": a, "aett_nome": AETTIR[a]} for i, (n, s, som, sent, a) in enumerate(RUNAS)]


def sortear_runas(quantas=3, rng=None):
    """sorteio sem repor de 1 a 24 runas, igualmente prováveis (cada uma 1/24)."""
    if isinstance(quantas, bool) or not isinstance(quantas, int) or not 1 <= quantas <= 24:
        raise ValueError("De 1 a 24 runas.")
    rng = rng or secrets.SystemRandom()
    t = tabela_runas()
    return {"runas": [t[i] for i in rng.sample(range(24), quantas)], "chance_de_cada": 1 / 24,
            "aviso": "Tradição simbólica. Os sentidos são palavras curtas minhas a partir dos nomes tradicionais; o programa não indica dezena nem prevê nada."}


def sem_acento(txt):
    return "".join(c for c in unicodedata.normalize("NFD", str(txt)) if unicodedata.category(c) != "Mn").upper()


def escrever_em_runas(texto):
    """transliteração simples (convenção moderna, não é grafia histórica): cada letra latina vira a runa mais usada para o som dela."""
    return "".join(LETRA_RUNA.get(c, c if c == " " else "") for c in sem_acento(texto))


# ====================================================================== CABALA
HEBRAICO = {"א": 1, "ב": 2, "ג": 3, "ד": 4, "ה": 5, "ו": 6, "ז": 7, "ח": 8, "ט": 9, "י": 10, "כ": 20, "ל": 30, "מ": 40, "נ": 50, "ס": 60, "ע": 70, "פ": 80, "צ": 90, "ק": 100,
            "ר": 200, "ש": 300, "ת": 400}
FINAIS = {"ך": ("כ", 500), "ם": ("מ", 600), "ן": ("נ", 700), "ף": ("פ", 800), "ץ": ("צ", 900)}
NOMES_LETRAS = {"א": "Aleph", "ב": "Bet", "ג": "Gimel", "ד": "Dalet", "ה": "He", "ו": "Vav", "ז": "Zayin", "ח": "Chet", "ט": "Tet", "י": "Yod", "כ": "Kaf", "ל": "Lamed", "מ": "Mem",
                "נ": "Nun", "ס": "Samekh", "ע": "Ayin", "פ": "Pe", "צ": "Tsadi", "ק": "Qof", "ר": "Resh", "ש": "Shin", "ת": "Tav"}
ORDEM_LETRAS = list(HEBRAICO)


def raiz_digital(n):
    n = abs(int(n))
    while n > 9:
        n = sum(int(c) for c in str(n))
    return n


def gematria(texto, metodo="padrao"):
    """padrao (Mispar Hechrachi): 1 a 400, letras finais valem como as normais. gadol: finais valem 500 a 900. ordinal: posição 1 a 22. reduzido (Mispar Katan): raiz digital de cada letra."""
    if metodo not in ("padrao", "gadol", "ordinal", "reduzido"):
        raise ValueError("Método: padrao, gadol, ordinal ou reduzido.")
    total, letras = 0, []
    for ch in str(texto):
        base, val = (FINAIS[ch][0], FINAIS[ch][1]) if ch in FINAIS else (ch, HEBRAICO.get(ch))
        if ch in FINAIS or ch in HEBRAICO:
            v = {"padrao": HEBRAICO[base], "gadol": val if ch in FINAIS else HEBRAICO[base], "ordinal": ORDEM_LETRAS.index(base) + 1, "reduzido": raiz_digital(HEBRAICO[base])}[metodo]
            total += v
            letras.append({"letra": ch, "nome": NOMES_LETRAS[base], "valor": v})
    return {"metodo": metodo, "total": total, "reduzido": raiz_digital(total), "letras": letras, "n_letras": len(letras)}


SEFIROT = [("Keter", "Coroa", 0.5, 0.06), ("Chokhmah", "Sabedoria", 0.82, 0.2), ("Binah", "Entendimento", 0.18, 0.2), ("Chesed", "Bondade", 0.82, 0.4), ("Gevurah", "Rigor", 0.18, 0.4),
           ("Tiferet", "Beleza", 0.5, 0.5), ("Netzach", "Vitória", 0.82, 0.68), ("Hod", "Esplendor", 0.18, 0.68), ("Yesod", "Fundamento", 0.5, 0.82), ("Malkhut", "Reino", 0.5, 0.95)]
# 22 caminhos, atribuição Golden Dawn (caminho 11 = Aleph, de Keter a Chokhmah, até o 32 = Tav)
CAMINHOS = [(1, 2, "א"), (1, 3, "ב"), (1, 6, "ג"), (2, 3, "ד"), (2, 6, "ה"), (2, 4, "ו"), (3, 6, "ז"), (3, 5, "ח"), (4, 5, "ט"), (4, 6, "י"), (4, 7, "כ"), (5, 6, "ל"), (5, 8, "מ"),
            (6, 7, "נ"), (6, 9, "ס"), (6, 8, "ע"), (7, 8, "פ"), (7, 9, "צ"), (7, 10, "ק"), (8, 9, "ר"), (8, 10, "ש"), (9, 10, "ת")]


def arvore_da_vida():
    return {"sefirot": [{"n": i + 1, "nome": n, "pt": pt, "x": x, "y": y} for i, (n, pt, x, y) in enumerate(SEFIROT)],
            "caminhos": [{"caminho": 11 + k, "de": a, "para": b, "letra": l, "letra_nome": NOMES_LETRAS[l], "valor": HEBRAICO[l]} for k, (a, b, l) in enumerate(CAMINHOS)],
            "nota": "Atribuição das letras aos 22 caminhos da tradição hermética (Golden Dawn). Outras escolas numeram diferente; confira a escola antes de comparar.",
            "aviso": "Diagrama simbólico próprio. Não indica dezena nem prevê nada."}


# ====================================================================== SIGILOS (método da letra)
def sigilo(frase, manter_vogais=False, tamanho=360):
    """frase de intenção → letras únicas (sem vogais, a menos que se peça) → caminho sobre a roda de 26 letras (A no topo, sentido horário). Retorna o SVG."""
    base = [c for c in sem_acento(frase) if "A" <= c <= "Z"]
    if not base:
        raise ValueError("Escreva uma frase com letras.")
    ficam, vistos = [], set()
    for c in base:
        if (not manter_vogais and c in "AEIOU") or c in vistos:
            continue
        vistos.add(c)
        ficam.append(c)
    if not ficam:
        ficam = [c for c in dict.fromkeys(base)]
    cx = cy = tamanho / 2
    R = tamanho * 0.40

    def pos(c, r=R):
        a = -math.pi / 2 + (ord(c) - 65) / 26 * 2 * math.pi
        return cx + r * math.cos(a), cy + r * math.sin(a)
    pts = [pos(c) for c in ficam]
    partes = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {tamanho} {tamanho}" width="{tamanho}" height="{tamanho}">', f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#6c7a89" stroke-width="1"/>']
    for k in range(26):
        c = chr(65 + k)
        x, y = pos(c, R + 16)
        usada = c in ficam
        partes.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="11" text-anchor="middle" dominant-baseline="central" fill="{"#d9c9a0" if usada else "#6c7a89"}" font-family="Arial">{c}</text>')
    if len(pts) > 1:
        partes.append('<polyline fill="none" stroke="#8fb3d9" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>')
    x0, y0 = pts[0]
    partes.append(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="6" fill="none" stroke="#a9d6bd" stroke-width="2"/>')
    x1, y1 = pts[-1]
    if len(pts) > 1:
        xa, ya = pts[-2]
        dx, dy = x1 - xa, y1 - ya
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n * 7, dx / n * 7
        partes.append(f'<line x1="{x1 - nx:.1f}" y1="{y1 - ny:.1f}" x2="{x1 + nx:.1f}" y2="{y1 + ny:.1f}" stroke="#e5b3b3" stroke-width="2.5"/>')
    partes.append("</svg>")
    return {"letras_da_frase": len(base), "letras_que_ficam": ficam, "svg": "".join(partes), "metodo": "letra: sem repetidas" + ("" if manter_vogais else " e sem vogais"),
            "aviso": "Método da letra, atribuído a Austin Osman Spare (The Book of Pleasure, 1913); os passos em circulação são reconstruções. O desenho é só símbolo: não indica dezena nem promete nada."}


# ====================================================================== GEOMETRIA SAGRADA (SVG gerado por fórmula)
def _svg(corpo, tam):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {tam} {tam}" width="{tam}" height="{tam}"><g fill="none" stroke="#d9c9a0" stroke-width="1.4">{corpo}</g></svg>'


def centros_flor(camadas):
    """centros da flor da vida (círculos de mesmo raio, cada um passando pelo centro dos vizinhos): rede hexagonal com 1, 7, 19 centros (0, 1, 2 camadas além do centro)."""
    out = {(0, 0)}
    for _ in range(camadas):
        for (q, r) in list(out):
            for dq, dr in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)):
                out.add((q + dq, r + dr))
    return sorted(out)


def geometria(forma, camadas=2, tam=420):
    c = tam / 2
    if forma in ("semente", "flor"):
        camadas = 1 if forma == "semente" else max(1, min(3, int(camadas)))
        r = tam / (2 * (2 * camadas + 1.6))
        pts = []
        for (q, rr) in centros_flor(camadas):
            if max(abs(q), abs(rr), abs(-q - rr)) <= camadas:
                pts.append((c + r * (q + rr / 2), c + r * (math.sqrt(3) / 2 * rr)))
        corpo = "".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}"/>' for x, y in pts)
        return {"forma": forma, "circulos": len(pts), "svg": _svg(corpo, tam), "regra": "círculos de mesmo raio centrados nos pontos de uma rede hexagonal; cada círculo passa pelo centro dos vizinhos"}
    if forma == "vesica":
        r = tam * 0.25
        corpo = f'<circle cx="{c - r / 2:.2f}" cy="{c:.2f}" r="{r:.2f}"/><circle cx="{c + r / 2:.2f}" cy="{c:.2f}" r="{r:.2f}"/>'
        return {"forma": forma, "circulos": 2, "razao_altura_largura": math.sqrt(3), "svg": _svg(corpo, tam), "regra": "dois círculos de mesmo raio, cada um passando pelo centro do outro; a lente tem altura √3 vezes a largura"}
    if forma == "metatron":
        r = tam * 0.07
        centros = [(c, c)] + [(c + 2 * r * math.cos(a), c + 2 * r * math.sin(a)) for a in [-math.pi / 2 + k * math.pi / 3 for k in range(6)]] + \
                  [(c + 4 * r * math.cos(a), c + 4 * r * math.sin(a)) for a in [-math.pi / 2 + k * math.pi / 3 for k in range(6)]]
        corpo = "".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}"/>' for x, y in centros)
        linhas = [(a, b) for i, a in enumerate(centros) for b in centros[i + 1:]]
        corpo += "".join(f'<line x1="{a[0]:.2f}" y1="{a[1]:.2f}" x2="{b[0]:.2f}" y2="{b[1]:.2f}" stroke="#8fb3d9" stroke-width=".8" opacity=".6"/>' for a, b in linhas)
        return {"forma": forma, "circulos": 13, "linhas": len(linhas), "svg": _svg(corpo, tam), "regra": "13 círculos (1 central, 6 em volta, 6 na ponta dos raios) e uma linha entre cada par de centros: C(13,2) = 78"}
    if forma == "espiral":
        phi = (1 + math.sqrt(5)) / 2
        corpo, x, y, lado, ang = "", c, c, tam * 0.012, 0.0
        pts = []
        for k in range(12):                              # quartos de círculo cujo raio cresce por phi a cada quarto de volta
            r = lado * phi ** k
            for s in range(0, 21):
                a = ang + s / 20 * math.pi / 2
                pts.append((c + r * math.cos(a) * 0.5 ** 0 * 1.0, c + r * math.sin(a) * 1.0))
            ang += math.pi / 2
        escala = (tam * 0.46) / max(max(abs(px - c), abs(py - c)) for px, py in pts)
        corpo = '<polyline points="' + " ".join(f"{c + (px - c) * escala:.1f},{c + (py - c) * escala:.1f}" for px, py in pts) + '"/>'
        return {"forma": forma, "pontos": len(pts), "razao": phi, "svg": _svg(corpo, tam), "regra": "espiral logarítmica: o raio cresce pela razão áurea a cada quarto de volta"}
    raise ValueError("Forma: semente, flor, vesica, metatron ou espiral.")
