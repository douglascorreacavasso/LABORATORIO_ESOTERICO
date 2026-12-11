"""LABORATÓRIO ESOTÉRICO · aba Símbolos, versão 2 (07/12/2026, Claude, a pedido do doug).

O que mudou em relação à versão 1 (simbolos.py continua inteiro e é reaproveitado):
  - Cabala: escreve em português → transliteração para letras hebraicas (convenção fonética explicada) e, quando a palavra está
    no dicionário pequeno do Lab, também a tradução em hebraico; letras marcadas nos 22 caminhos da Árvore da Vida; três desenhos
    que usam as duas tradições (traço na Árvore, rosa de 22 pétalas e quadrado do planeta da sefirá); fichas de cada sefirá e dos caminhos.
  - Runas: até 3 palavras em português → runas; modo resumo (cada runa uma vez, tamanho pelas repetições, as outras em volta
    quase ligadas num polígono) ou modo todas (as runas na ordem, ligadas por uma estrela regular); runas desenhadas por traços.
  - Sigilo de palavras sobrepostas: um monograma por palavra, sobrepostos no mesmo centro e ligados por uma curva.
  - I Ching: uma jogada de moedas por vez (para o treino de chute linha a linha).
Correspondências da Cabala: tradição hermética (Golden Dawn e as tabelas de correspondências que ela usou). Outras escolas divergem;
nada aqui é regra religiosa nem promete efeito.
"""
import math
import secrets

from . import simbolos as SB
from . import sigilos_v2 as SG
from . import padroes_sigilos as P

AVISO = "Tradição simbólica, calculada assim. Não indica dezena, não prevê nada e não promete efeito."


# ====================================================================== utilidades de SVG
def _svg_ini(w, h, rotulo):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{rotulo}">']


def _txt(x, y, t, tam=12, cor="#aeb9c6", peso=400, ancora="middle", fonte="Arial"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam:.1f}" font-weight="{peso}" text-anchor="{ancora}" dominant-baseline="central" '
            f'fill="{cor}" font-family="{fonte}">{t}</text>')


def _marcas_inicio_fim(pts, ini="#a9d6bd", fim="#e5b3b3"):
    out = [f'<circle cx="{pts[0][0]:.1f}" cy="{pts[0][1]:.1f}" r="5" fill="none" stroke="{ini}" stroke-width="2"/>']
    if len(pts) >= 2:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        dx, dy = x1 - x0, y1 - y0
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n * 6, dx / n * 6
        out.append(f'<line x1="{x1 - nx:.1f}" y1="{y1 - ny:.1f}" x2="{x1 + nx:.1f}" y2="{y1 + ny:.1f}" stroke="{fim}" stroke-width="2.4"/>')
    return out


def _poly(pts, cor, lw, extra=""):
    return f'<polyline fill="none" stroke="{cor}" stroke-width="{lw}" stroke-linejoin="round" stroke-linecap="round" {extra} points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}"/>'


def _percurso(pts):
    """percurso com laço quando a mesma posição se repete em seguida (letra dobrada)"""
    out, lacos = [], []
    for p in pts:
        if out and math.hypot(out[-1][0] - p[0], out[-1][1] - p[1]) < .5:
            lacos.append(p)
            continue
        out.append(p)
    return out, lacos


# ====================================================================== CABALA: português → hebraico
FINAL = {"כ": "ך", "מ": "ם", "נ": "ן", "פ": "ף", "צ": "ץ"}
CONS = {"b": "ב", "d": "ד", "f": "פ", "k": "כ", "l": "ל", "m": "מ", "n": "נ", "p": "פ", "q": "ק", "r": "ר", "s": "ס", "t": "ת", "v": "ו",
        "w": "ו", "x": "ש", "y": "י", "z": "ז", "j": "ז"}
DIGRAFOS = [("ch", "ש"), ("sh", "ש"), ("lh", "לי"), ("nh", "ני"), ("ss", "ס"), ("rr", "ר"), ("ph", "פ"), ("th", "ת"), ("tz", "צ"), ("sc", "ס")]
# dicionário pequeno do Lab (hebraico moderno, sem sinais de vogal)
DICIONARIO = {"amor": "אהבה", "paz": "שלום", "luz": "אור", "vida": "חיים", "sabedoria": "חכמה", "forca": "כוח", "beleza": "יופי", "cura": "ריפוי",
              "protecao": "הגנה", "alegria": "שמחה", "fe": "אמונה", "verdade": "אמת", "calma": "שקט", "sorte": "מזל", "coragem": "אומץ", "saude": "בריאות",
              "dinheiro": "כסף", "prosperidade": "שגשוג", "coracao": "לב", "familia": "משפחה", "casa": "בית", "caminho": "דרך", "foco": "ריכוז",
              "memoria": "זיכרון", "sono": "שינה", "gratidao": "תודה", "esperanca": "תקווה", "uniao": "אחדות", "vitoria": "ניצחון", "equilibrio": "איזון",
              "justica": "צדק", "bondade": "חסד", "misericordia": "חסד", "reino": "מלכות", "coroa": "כתר", "fundamento": "יסוד", "esplendor": "הוד",
              "entendimento": "בינה", "terra": "ארץ", "agua": "מים", "fogo": "אש", "ar": "אוויר", "ceu": "שמיים", "sol": "שמש", "lua": "ירח",
              "estrela": "כוכב", "trabalho": "עבודה", "sucesso": "הצלחה", "abundancia": "שפע", "limite": "גבול", "silencio": "שתיקה",
              "clareza": "בהירות", "estudo": "לימוד", "respiro": "נשימה", "mae": "אמא", "pai": "אבא", "filho": "בן", "filha": "בת", "amigo": "חבר"}
STOP_CABALA = set("eu tu ele ela nos vos eles elas e o a os as um uma de do da dos das em no na nos nas com por para que se meu minha".split())


def _vog(c):
    return c in "aeiou"


def transliterar_palavra(p):
    """convenção fonética simplificada (a mesma de nomes estrangeiros escritos em hebraico moderno): consoantes pelo som;
    vogal no começo da palavra leva Aleph; no meio, A e E não se escrevem, I vira Yod e O/U viram Vav; no fim, A e E viram He;
    C antes de E/I vira Samekh, senão Kaf; G antes de E/I e J soam como Zayin; H mudo some; letra final ganha a forma final."""
    w = SG.sem_acento(p).lower() if hasattr(SG, "sem_acento") else SB.sem_acento(p).lower()
    w = "".join(c for c in w if "a" <= c <= "z")
    out, i, n = [], 0, len(w)
    passos = []
    while i < n:
        c = w[i]
        dig = next(((a, b) for a, b in DIGRAFOS if w.startswith(a, i)), None)
        if dig:
            out.append(dig[1])
            passos.append((dig[0], dig[1]))
            i += 2
            continue
        if c == "q" and w.startswith("qu", i) and i + 2 < n and w[i + 2] in "ei":
            out.append("ק"); passos.append(("qu", "ק")); i += 2; continue
        if c == "g" and w.startswith("gu", i) and i + 2 < n and w[i + 2] in "ei":
            out.append("ג"); passos.append(("gu", "ג")); i += 2; continue
        if c == "c":
            h = "ס" if i + 1 < n and w[i + 1] in "ei" else "כ"
        elif c == "g":
            h = "ז" if i + 1 < n and w[i + 1] in "ei" else "ג"
        elif c == "h":
            h = ""
        elif _vog(c):
            if i == 0:
                h = "א" + ("י" if c == "i" else "ו" if c in "ou" else "")
            elif i == n - 1:
                h = "ה" if c in "ae" else "י" if c == "i" else "ו"
            else:
                h = "י" if c == "i" else "ו" if c in "ou" else ""
                if h and out and out[-1].endswith(h):   # duas vogais iguais seguidas não dobram a letra
                    h = ""
        else:
            h = CONS.get(c, "")
        out.append(h)
        passos.append((c, h or "·"))
        i += 1
    s = "".join(out)
    if s and s[-1] in FINAL:
        s = s[:-1] + FINAL[s[-1]]
    return s, passos


def _base(ch):
    return SB.FINAIS[ch][0] if ch in SB.FINAIS else ch


# fichas das sefirot (tradição hermética; as listas divergem entre autores e escolas)
SEFIRA_FICHA = [
    {"vida": "a vontade mais alta e o propósito de fundo: o porquê que vem antes de qualquer plano", "numero": 1, "nome_divino": "Eheieh (אהיה)",
     "arcanjo": "Metatron", "anjos": "Chayot ha-Kodesh (Seres Viventes Sagrados)", "planeta": "Primeiro Movimento (acima dos sete planetas)", "dia": "nenhum (fica acima dos sete dias)",
     "pedra": "diamante", "planta": "amendoeira em flor", "metal": "nenhum na lista clássica", "cor": "branco brilhante",
     "sombra": "Thaumiel, os gêmeos em disputa (nas listas: Satan e Moloch)"},
    {"vida": "o lampejo: a ideia que chega inteira antes de ter forma, a força que começa", "numero": 2, "nome_divino": "Yah (יה)",
     "arcanjo": "Raziel", "anjos": "Ophanim (Rodas)", "planeta": "o Zodíaco inteiro", "dia": "nenhum",
     "pedra": "rubi-estrela e turquesa", "planta": "amaranto", "metal": "nenhum na lista clássica", "cor": "cinza",
     "sombra": "Ghagiel, os que obstruem (nas listas: Beelzebub)"},
    {"vida": "dar forma, limite e tempo à ideia; paciência, estrutura, o que gesta", "numero": 3, "nome_divino": "YHVH Elohim",
     "arcanjo": "Tzaphkiel", "anjos": "Aralim (Tronos)", "planeta": "Saturno", "dia": "sábado",
     "pedra": "pérola e safira-estrela", "planta": "cipreste e papoula", "metal": "chumbo", "cor": "preto",
     "sombra": "Satariel, os que escondem (nas listas: Lucifuge)"},
    {"vida": "generosidade e expansão; abundância que se partilha; o rei justo e bondoso", "numero": 4, "nome_divino": "El (אל)",
     "arcanjo": "Tzadkiel", "anjos": "Chashmalim (Brilhantes)", "planeta": "Júpiter", "dia": "quinta-feira",
     "pedra": "ametista e safira", "planta": "oliveira e trevo", "metal": "estanho", "cor": "azul",
     "sombra": "Gamchicoth, os que devoram (nas listas: Astaroth)"},
    {"vida": "disciplina e coragem de cortar o que sobra; limites claros e justiça", "numero": 5, "nome_divino": "Elohim Gibor",
     "arcanjo": "Kamael", "anjos": "Seraphim (Serafins)", "planeta": "Marte", "dia": "terça-feira",
     "pedra": "rubi", "planta": "carvalho e urtiga", "metal": "ferro", "cor": "vermelho",
     "sombra": "Golachab, os que incendeiam (nas listas: Asmodeus)"},
    {"vida": "o centro: equilíbrio entre dar e conter; o coração, a identidade verdadeira, a harmonia", "numero": 6, "nome_divino": "YHVH Eloah va-Daath",
     "arcanjo": "Raphael (algumas escolas trocam com Michael)", "anjos": "Malachim (Reis)", "planeta": "Sol", "dia": "domingo",
     "pedra": "topázio e diamante amarelo", "planta": "acácia, louro e videira", "metal": "ouro", "cor": "amarelo",
     "sombra": "Thagirion, os que disputam (nas listas: Belphegor)"},
    {"vida": "sentimentos, desejo, arte e persistência: o que nos move por gostar", "numero": 7, "nome_divino": "YHVH Tzabaoth",
     "arcanjo": "Haniel", "anjos": "Elohim (Deuses)", "planeta": "Vênus", "dia": "sexta-feira",
     "pedra": "esmeralda", "planta": "rosa", "metal": "cobre", "cor": "verde",
     "sombra": "A'arab Zaraq, os corvos da dispersão (nas listas: Baal)"},
    {"vida": "pensamento, linguagem, cálculo e comunicação; regras e rituais", "numero": 8, "nome_divino": "Elohim Tzabaoth",
     "arcanjo": "Michael (algumas escolas trocam com Raphael)", "anjos": "Beni Elohim (Filhos de Deus)", "planeta": "Mercúrio", "dia": "quarta-feira",
     "pedra": "opala-de-fogo", "planta": "moly (alho dourado)", "metal": "mercúrio", "cor": "laranja",
     "sombra": "Samael, o falso acusador (nas listas: Adrammelech)"},
    {"vida": "imaginação, sonhos, memória e inconsciente; a base que liga a ideia ao corpo", "numero": 9, "nome_divino": "Shaddai El Chai",
     "arcanjo": "Gabriel", "anjos": "Kerubim (Querubins)", "planeta": "Lua", "dia": "segunda-feira",
     "pedra": "quartzo", "planta": "mandrágora e damiana", "metal": "prata", "cor": "violeta",
     "sombra": "Gamaliel, os obscenos (nas listas: Lilith)"},
    {"vida": "o corpo, a casa, o dinheiro e a vida prática: onde tudo se realiza", "numero": 10, "nome_divino": "Adonai ha-Aretz",
     "arcanjo": "Sandalphon", "anjos": "Ishim (Almas de Fogo)", "planeta": "a Terra e os quatro elementos", "dia": "nenhum",
     "pedra": "cristal de rocha", "planta": "salgueiro, lírio e hera", "metal": "nenhum na lista clássica", "cor": "citrino, oliva, castanho e preto",
     "sombra": "Nahemoth, os sussurrantes (nas listas: Nahema)"}]
CAMINHO_ASTRO = ["Ar", "Mercúrio", "Lua", "Vênus", "Áries", "Touro", "Gêmeos", "Câncer", "Leão", "Virgem", "Júpiter", "Libra", "Água", "Escorpião",
                 "Sagitário", "Capricórnio", "Marte", "Aquário", "Peixes", "Sol", "Fogo", "Saturno"]
CAMINHO_TARO = ["O Louco", "O Mago", "A Sacerdotisa", "A Imperatriz", "O Imperador", "O Hierofante", "Os Enamorados", "O Carro", "A Força",
                "O Eremita", "A Roda da Fortuna", "A Justiça", "O Enforcado", "A Morte", "A Temperança", "O Diabo", "A Torre", "A Estrela",
                "A Lua", "O Sol", "O Julgamento", "O Mundo"]
PLANETA_SEFIRA = {3: "saturno", 4: "jupiter", 5: "marte", 6: "sol", 7: "venus", 8: "mercurio", 9: "lua"}
MAES, DUPLAS, SIMPLES = list("אמש"), list("בגדכפרת"), list("הוזחטילנסעצק")


def sefirot_fichas():
    out = []
    for i, (n, pt, x, y) in enumerate(SB.SEFIROT):
        caminhos = [11 + k for k, (a, b, l) in enumerate(SB.CAMINHOS) if i + 1 in (a, b)]
        out.append(dict(SEFIRA_FICHA[i], n=i + 1, nome=n, pt=pt, caminhos=caminhos))
    return out


def caminhos_fichas():
    return [{"caminho": 11 + k, "letra": l, "letra_nome": SB.NOMES_LETRAS[l], "valor": SB.HEBRAICO[l], "de": SB.SEFIROT[a - 1][0], "para": SB.SEFIROT[b - 1][0],
             "astro": CAMINHO_ASTRO[k], "taro": CAMINHO_TARO[k],
             "tipo": "mãe" if l in MAES else "dupla" if l in DUPLAS else "simples"} for k, (a, b, l) in enumerate(SB.CAMINHOS)]


def _svg_arvore(letras, W=360, H=560):
    """Árvore da Vida com os caminhos das letras marcados em ordem e o traço do nome passando pelo meio de cada caminho"""
    pos = [(x * W, y * H) for (_, _, x, y) in SB.SEFIROT]
    por_letra = {l: k for k, (a, b, l) in enumerate(SB.CAMINHOS)}
    usados = [por_letra[_base(c)] for c in letras if _base(c) in por_letra]
    toc = set()
    for k in usados:
        a, b, _ = SB.CAMINHOS[k]
        toc |= {a, b}
    o = _svg_ini(W, H, "Árvore da Vida com as letras marcadas")
    for k, (a, b, l) in enumerate(SB.CAMINHOS):
        on = k in usados
        o.append(f'<line x1="{pos[a-1][0]:.1f}" y1="{pos[a-1][1]:.1f}" x2="{pos[b-1][0]:.1f}" y2="{pos[b-1][1]:.1f}" stroke="{"#e8c77a" if on else "#4a5a6b"}" stroke-width="{4 if on else 1.3}" opacity="{1 if on else .8}"/>')
    meio = lambda k: ((pos[SB.CAMINHOS[k][0] - 1][0] + pos[SB.CAMINHOS[k][1] - 1][0]) / 2, (pos[SB.CAMINHOS[k][0] - 1][1] + pos[SB.CAMINHOS[k][1] - 1][1]) / 2)
    trilha, lacos = _percurso([meio(k) for k in usados])
    if len(trilha) >= 2:
        o.append(_poly(trilha, "#e5b3b3", 2.2, 'stroke-dasharray="7 4"'))
    for x, y in lacos:
        o.append(f'<circle cx="{x + 7:.1f}" cy="{y - 7:.1f}" r="6" fill="none" stroke="#e5b3b3" stroke-width="1.8"/>')
    if trilha:
        o += _marcas_inicio_fim(trilha)
    for i, (x, y) in enumerate(pos):
        on = i + 1 in toc
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="30" fill="{"#3a3424" if on else "#232b35"}" stroke="{"#e8c77a" if on else "#8497ab"}" stroke-width="{2.2 if on else 1.3}"/>')
        o.append(_txt(x, y - 5, SB.SEFIROT[i][0], 10, "#eef2f6", 700))
        o.append(_txt(x, y + 9, SB.SEFIROT[i][1], 8.5, "#aeb9c6"))
    vistos = {}
    for ordem, k in enumerate(usados, 1):
        vistos.setdefault(k, []).append(str(ordem))
    for k, (a, b, l) in enumerate(SB.CAMINHOS):
        x, y = meio(k)
        on = k in vistos
        o.append(_txt(x, y, l, 17 if on else 13, "#ffe6a8" if on else "#8fa3b8", 700 if on else 400, fonte="Arial") .replace("<text", '<text style="paint-order:stroke;stroke:#1c2127;stroke-width:5px"', 1))
        if on:
            o.append(_txt(x + 13, y - 12, ",".join(vistos[k]), 9.5, "#e5b3b3", 700))
    o.append("</svg>")
    return "".join(o), sorted(toc), usados


def _svg_rosa(letras, tam=420):
    """rosa de 22 pétalas (3 mães no centro, 7 duplas no meio, 12 simples fora): o nome traçado de letra em letra, método hermético de sigilo"""
    c = tam / 2
    aneis = [(MAES, tam * .12), (DUPLAS, tam * .25), (SIMPLES, tam * .39)]
    onde = {}
    o = _svg_ini(tam, tam, "rosa de 22 pétalas com o traço do nome")
    for k, (grupo, r) in enumerate(aneis):
        o.append(f'<circle cx="{c}" cy="{c}" r="{r + tam * .065:.1f}" fill="none" stroke="#4a5a6b" stroke-width="1"/>')
        for i, l in enumerate(grupo):
            a = -math.pi / 2 + 2 * math.pi * i / len(grupo)
            x, y = c + r * math.cos(a), c + r * math.sin(a)
            onde[l] = (x, y)
    usadas = [_base(ch) for ch in letras if _base(ch) in onde]
    for l, (x, y) in onde.items():
        on = l in usadas
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{tam * .042:.1f}" fill="{"#3a3424" if on else "#232b35"}" stroke="{"#e8c77a" if on else "#5c6d80"}" stroke-width="1.3"/>')
        o.append(_txt(x, y, l, tam * .042, "#ffe6a8" if on else "#8fa3b8", 700 if on else 400))
    trilha, lacos = _percurso([onde[l] for l in usadas])
    if len(trilha) >= 2:
        o.append(_poly(trilha, "#e5b3b3", 2.6))
    for x, y in lacos:
        o.append(f'<circle cx="{x + 8:.1f}" cy="{y - 8:.1f}" r="7" fill="none" stroke="#e5b3b3" stroke-width="2"/>')
    if trilha:
        o += _marcas_inicio_fim(trilha)
    o.append("</svg>")
    return "".join(o)


def _aiq_bekar(v, cap):
    """se o valor cabe no quadrado, usa o valor; senão reduz pela 'cabala das nove câmaras' (Aiq Bekar: 10→1, 200→2, …)"""
    if v <= cap:
        return v
    while v >= 10:
        v //= 10
    return v


def _svg_kamea(letras, planeta, tam=360):
    m = P.QUADRADOS[planeta]
    n = len(m)
    lado = tam * .86 / n
    x0 = y0 = tam * .07
    onde = {m[i][j]: (x0 + (j + .5) * lado, y0 + (i + .5) * lado) for i in range(n) for j in range(n)}
    vals = [_aiq_bekar(SB.HEBRAICO[_base(ch)], n * n) for ch in letras if _base(ch) in SB.HEBRAICO]
    o = _svg_ini(tam, tam, "quadrado planetário com o traço do nome")
    o.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{lado * n:.1f}" height="{lado * n:.1f}" fill="none" stroke="#4a5a6b"/>')
    for k in range(1, n):
        o.append(f'<line x1="{x0 + k * lado:.1f}" y1="{y0:.1f}" x2="{x0 + k * lado:.1f}" y2="{y0 + n * lado:.1f}" stroke="#34414e"/>'
                 f'<line x1="{x0:.1f}" y1="{y0 + k * lado:.1f}" x2="{x0 + n * lado:.1f}" y2="{y0 + k * lado:.1f}" stroke="#34414e"/>')
    for v, (x, y) in onde.items():
        o.append(_txt(x, y, v, max(7, lado * .3), "#e8c77a" if v in vals else "#5c6d80", 700 if v in vals else 400))
    trilha, lacos = _percurso([onde[v] for v in vals])
    if len(trilha) >= 2:
        o.append(_poly(trilha, "#e5b3b3", 2.6))
    for x, y in lacos:
        o.append(f'<circle cx="{x + 7:.1f}" cy="{y - 7:.1f}" r="6" fill="none" stroke="#e5b3b3" stroke-width="2"/>')
    if trilha:
        o += _marcas_inicio_fim(trilha)
    o.append("</svg>")
    return "".join(o), vals


def cabala(d):
    """ação 'cabala_pt': texto em português → hebraico, gematria, Árvore marcada e três desenhos"""
    texto = str(d.get("texto") or "").strip()[:120]
    palavras = [w for w in texto.replace(",", " ").split() if w]
    if not palavras:
        raise ValueError("Escreva uma palavra ou uma frase curta em português.")
    usar_traducao = d.get("traducao", True) is not False
    linhas, hebr = [], []
    for w in palavras:
        chave = SB.sem_acento(w).lower()
        if chave in STOP_CABALA and len(palavras) > 1:
            continue
        tr, passos = transliterar_palavra(w)
        trad = DICIONARIO.get(chave)
        escolhida = trad if (trad and usar_traducao) else tr
        if not escolhida:
            continue
        linhas.append({"palavra": w, "transliteracao": tr, "passos": [{"de": a, "para": b} for a, b in passos], "traducao": trad,
                       "usada": "tradução" if (trad and usar_traducao) else "transliteração", "hebraico": escolhida,
                       "gematria": SB.gematria(escolhida)["total"]})
        hebr.append(escolhida)
    if not hebr:
        raise ValueError("Não sobrou nenhuma palavra com letras (só palavras de ligação).")
    junto = "".join(hebr)
    gm = SB.gematria(junto)
    reduzido = gm["reduzido"] or 9
    sefira = reduzido if reduzido in range(1, 10) else 9
    if gm["total"] % 10 == 0 and gm["total"] > 0 and reduzido == 1:
        sefira = 10   # múltiplos de 10 que reduzem a 1 ganham também a leitura de Malkhut
    svg_arv, tocadas, usados = _svg_arvore(junto)
    planeta = PLANETA_SEFIRA.get(sefira, "sol")
    svg_kam, vals = _svg_kamea(junto, planeta)
    conta = {}
    for s in tocadas:
        conta[s] = sum(1 for k in usados if s in SB.CAMINHOS[k][:2])
    centro = max(conta, key=lambda s: (conta[s], -s)) if conta else sefira
    fichas = sefirot_fichas()
    letras_info = [{"letra": ch, "nome": SB.NOMES_LETRAS[_base(ch)], "valor": SB.HEBRAICO[_base(ch)],
                    "caminho": 11 + next(k for k, c in enumerate(SB.CAMINHOS) if c[2] == _base(ch)),
                    "liga": " – ".join(SB.SEFIROT[x - 1][0] for x in next(c for c in SB.CAMINHOS if c[2] == _base(ch))[:2]),
                    "taro": CAMINHO_TARO[next(k for k, c in enumerate(SB.CAMINHOS) if c[2] == _base(ch))]} for ch in junto if _base(ch) in SB.HEBRAICO]
    nome_planeta = next(p["nome"] for p in P.PLANETAS if p["id"] == planeta)
    return {"texto": texto, "palavras": linhas, "hebraico": " ".join(hebr), "letras": letras_info, "gematria": gm,
            "sefira_numero": fichas[sefira - 1], "sefira_centro": fichas[centro - 1], "sefirot_tocadas": [fichas[s - 1]["nome"] for s in tocadas],
            "svg_arvore": svg_arv, "svg_rosa": _svg_rosa(junto), "svg_quadrado": svg_kam, "planeta": nome_planeta, "valores_no_quadrado": vals,
            "explicacao": [
                "Português → hebraico: quando a palavra está no dicionário pequeno do Lab, usa a tradução (hebraico moderno); senão, transliteração pelo som (a convenção está no quadro de cada palavra). Dá para desligar a tradução.",
                f"Gematria (valor de cada letra somado): {gm['total']} → reduzido {gm['reduzido']} → sefirá número {sefira}: {fichas[sefira - 1]['nome']} ({fichas[sefira - 1]['pt']}).",
                f"Na Árvore, cada letra é um dos 22 caminhos; o traço tracejado passa pelo meio de cada caminho na ordem das letras. A sefirá mais tocada pelos caminhos é {fichas[centro - 1]['nome']}.",
                "Rosa de 22 pétalas: as 3 letras mães no centro, as 7 duplas no meio e as 12 simples fora; o nome é traçado de pétala em pétala (método hermético de sigilo).",
                f"Quadrado de {nome_planeta} (o planeta da sefirá {fichas[sefira - 1]['nome']}): cada letra vai para a casa do seu valor; valor maior que o quadrado é reduzido pela regra das nove câmaras (200 → 2)."],
            "aviso": AVISO + " Correspondências da tradição hermética; outras escolas divergem."}


# ====================================================================== RUNAS desenhadas por traços (caixa 0..1 × 0..1, y para baixo)
TRACOS_RUNA = {
    "Fehu": [[(.3, 0), (.3, 1)], [(.3, .35), (.75, .05)], [(.3, .62), (.75, .32)]],
    "Uruz": [[(.25, 1), (.25, 0), (.75, .3), (.75, 1)]],
    "Thurisaz": [[(.3, 0), (.3, 1)], [(.3, .25), (.72, .5), (.3, .75)]],
    "Ansuz": [[(.3, 0), (.3, 1)], [(.3, .05), (.75, .35)], [(.3, .35), (.75, .65)]],
    "Raidho": [[(.3, 1), (.3, 0), (.72, .25), (.3, .5), (.72, 1)]],
    "Kenaz": [[(.72, .15), (.3, .5), (.72, .85)]],
    "Gebo": [[(.2, 0), (.8, 1)], [(.8, 0), (.2, 1)]],
    "Wunjo": [[(.3, 1), (.3, 0), (.72, .25), (.3, .5)]],
    "Hagalaz": [[(.25, 0), (.25, 1)], [(.75, 0), (.75, 1)], [(.25, .35), (.75, .65)]],
    "Nauthiz": [[(.5, 0), (.5, 1)], [(.22, .35), (.78, .65)]],
    "Isa": [[(.5, 0), (.5, 1)]],
    "Jera": [[(.48, .08), (.22, .33), (.48, .58)], [(.52, .42), (.78, .67), (.52, .92)]],
    "Eihwaz": [[(.5, 0), (.5, 1)], [(.5, 0), (.78, .22)], [(.5, 1), (.22, .78)]],
    "Perthro": [[(.28, 0), (.28, 1)], [(.28, 0), (.55, .28), (.8, .05)], [(.28, 1), (.55, .72), (.8, .95)]],
    "Algiz": [[(.5, 1), (.5, 0)], [(.5, .42), (.2, .08)], [(.5, .42), (.8, .08)]],
    "Sowilo": [[(.72, 0), (.28, .42), (.72, .58), (.28, 1)]],
    "Tiwaz": [[(.5, 0), (.5, 1)], [(.18, .32), (.5, 0), (.82, .32)]],
    "Berkano": [[(.3, 0), (.3, 1)], [(.3, 0), (.72, .25), (.3, .5), (.72, .75), (.3, 1)]],
    "Ehwaz": [[(.22, 1), (.22, 0), (.5, .32), (.78, 0), (.78, 1)]],
    "Mannaz": [[(.22, 1), (.22, 0), (.78, .5)], [(.78, 1), (.78, 0), (.22, .5)]],
    "Laguz": [[(.35, 1), (.35, 0), (.72, .32)]],
    "Ingwaz": [[(.5, .18), (.82, .5), (.5, .82), (.18, .5), (.5, .18)]],
    "Dagaz": [[(.18, 0), (.18, 1), (.82, 0), (.82, 1), (.18, 0)]],
    "Othala": [[(.5, 0), (.8, .34), (.22, 1)], [(.5, 0), (.2, .34), (.78, 1)]]}
NOME_POR_SIMBOLO = {s: n for (n, s, _, _, _) in SB.RUNAS}
# português → runa pelo som (convenção moderna; o Futhark antigo não tem C, Q, V, X, Y)
RUNA_PT = {"a": "Ansuz", "b": "Berkano", "d": "Dagaz", "e": "Ehwaz", "f": "Fehu", "g": "Gebo", "h": "Hagalaz", "i": "Isa", "j": "Jera", "k": "Kenaz",
           "l": "Laguz", "m": "Mannaz", "n": "Nauthiz", "o": "Othala", "p": "Perthro", "q": "Kenaz", "r": "Raidho", "s": "Sowilo", "t": "Tiwaz",
           "u": "Uruz", "v": "Wunjo", "w": "Wunjo", "x": "Sowilo", "y": "Isa", "z": "Algiz", "c": "Kenaz"}


def runas_de(texto):
    """devolve [(letras_pt, nome_da_runa)] na ordem; TH → Thurisaz, NG → Ingwaz, C antes de E/I → Sowilo, CH/SH/X → Sowilo, LH/NH → L/N + Isa"""
    w = "".join(c for c in SB.sem_acento(texto).lower() if "a" <= c <= "z" or c == " ")
    out, i = [], 0
    while i < len(w):
        c = w[i]
        if c == " ":
            i += 1
            continue
        dois = w[i:i + 2]
        if dois == "th":
            out.append(("TH", "Thurisaz")); i += 2; continue
        if dois == "ng":
            out.append(("NG", "Ingwaz")); i += 2; continue
        if dois in ("ch", "sh"):
            out.append((dois.upper(), "Sowilo")); i += 2; continue
        if dois in ("lh", "nh"):
            out.append((dois[0].upper(), RUNA_PT[dois[0]])); out.append(("H", "Isa")); i += 2; continue
        if dois == "qu":
            out.append(("QU", "Kenaz")); i += 2; continue
        if c == "c" and i + 1 < len(w) and w[i + 1] in "ei":
            out.append(("C", "Sowilo")); i += 1; continue
        if c == "h":
            i += 1
            continue
        out.append((c.upper(), RUNA_PT[c]))
        i += 1
    return out


def _desenhar_runa(nome, cx, cy, alt, cor, lw):
    larg = alt * .62
    out = []
    for tr in TRACOS_RUNA[nome]:
        out.append(_poly([(cx + (x - .5) * larg, cy + (y - .5) * alt) for x, y in tr], cor, lw))
    return out


def _encurtar(p, q, folga_p, folga_q):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy) or 1
    if n <= folga_p + folga_q + 4:
        return None
    return (p[0] + dx / n * folga_p, p[1] + dy / n * folga_p), (q[0] - dx / n * folga_q, q[1] - dy / n * folga_q)


def runas_sigilo(d):
    """ação 'runas_sigilo': modo 'resumo' (cada runa uma vez, tamanho pela repetição, as outras em volta quase ligadas)
    ou 'todas' (todas na ordem, ligadas por uma estrela regular)"""
    texto = str(d.get("texto") or "").strip()[:80]
    palavras = texto.split()
    if not palavras:
        raise ValueError("Escreva até 3 palavras em português.")
    if len(palavras) > 3:
        palavras = palavras[:3]
    modo = d.get("modo") if d.get("modo") in ("resumo", "todas") else "resumo"
    seq = runas_de(" ".join(palavras))
    if not seq:
        raise ValueError("As palavras não têm letras.")
    tab = {r["nome"]: r for r in SB.tabela_runas()}
    T = 460
    c = T / 2
    R = T * .36
    o = _svg_ini(T, T, "sigilo de runas")
    o.append(f'<circle cx="{c}" cy="{c}" r="{T * .47:.1f}" fill="none" stroke="#cfe0f2" stroke-width="2"/>')
    conta, letras_da = {}, {}
    for letra, nome in seq:
        conta[nome] = conta.get(nome, 0) + 1
        letras_da.setdefault(nome, [])
        if letra not in letras_da[nome]:
            letras_da[nome].append(letra)
    if modo == "resumo":
        ordem = sorted(conta, key=lambda n: (-conta[n], [s[1] for s in seq].index(n)))
        centro, volta = ordem[0], ordem[1:]
        mx = conta[centro]
        k = len(volta)
        alt_c = T * (.2 + .12 * (conta[centro] / mx))
        pos = []
        for i, nome in enumerate(volta):
            a = -math.pi / 2 + 2 * math.pi * i / max(1, k)
            alt = T * (.075 + .085 * (conta[nome] / mx))
            pos.append((nome, c + R * math.cos(a), c + R * math.sin(a), alt))
        if k >= 3:   # polígono regular ligando as runas de volta, com folga para não encostar (quase ligadas)
            for i in range(k):
                _, x1, y1, a1 = pos[i]
                _, x2, y2, a2 = pos[(i + 1) % k]
                s = _encurtar((x1, y1), (x2, y2), a1 * .62, a2 * .62)
                if s:
                    o.append(_poly(list(s), "#93acc9", 1.4))
            if k >= 5:
                passo = 2
                for i in range(k):
                    _, x1, y1, a1 = pos[i]
                    _, x2, y2, a2 = pos[(i + passo) % k]
                    s = _encurtar((x1, y1), (x2, y2), a1 * .62, a2 * .62)
                    if s:
                        o.append(_poly(list(s), "#4a6a8f", .9, 'stroke-dasharray="3 4"'))
        for nome, x, y, alt in pos:   # raios do centro até cada runa, também sem encostar
            s = _encurtar((c, c), (x, y), alt_c * .62, alt * .62)
            if s:
                o.append(_poly(list(s), "#8497ab", 1.1))
        o += _desenhar_runa(centro, c, c, alt_c, "#f0d9a8", 5.5)
        o.append(_txt(c, c + alt_c * .5 + 14, f"{'/'.join(letras_da[centro])} ×{conta[centro]}", 12, "#d6c98f", 700))
        for nome, x, y, alt in pos:
            o += _desenhar_runa(nome, x, y, alt, "#a9d6bd", 3.4)
            o.append(_txt(x, y + alt * .5 + 11, f"{'/'.join(letras_da[nome])}{' ×' + str(conta[nome]) if conta[nome] > 1 else ''}", 10.5, "#aeb9c6", 700))
    else:
        n = len(seq)
        alt = T * max(.055, min(.13, .9 / max(n, 1)))
        pts = []
        for i, (letra, nome) in enumerate(seq):
            a = -math.pi / 2 + 2 * math.pi * i / n
            pts.append((c + R * math.cos(a), c + R * math.sin(a)))
        passo = 1
        for p in range(n // 2, 0, -1):   # estrela regular {n/p}: o maior passo que não divide n
            if math.gcd(n, p) == 1 and p > 1:
                passo = p
                break
        if n >= 3:
            for i in range(n):
                s = _encurtar(pts[i], pts[(i + 1) % n], alt * .55, alt * .55)
                if s:
                    o.append(_poly(list(s), "#4a6a8f", 1))
            if passo > 1:
                for i in range(n):
                    s = _encurtar(pts[i], pts[(i + passo) % n], alt * .55, alt * .55)
                    if s:
                        o.append(_poly(list(s), "#93acc9", 1.3))
        for i, (letra, nome) in enumerate(seq):
            x, y = pts[i]
            o += _desenhar_runa(nome, x, y, alt, "#a9d6bd" if i else "#f0d9a8", 3)
            o.append(_txt(x, y + alt * .5 + 10, letra, 10, "#aeb9c6", 700))
    o.append("</svg>")
    usadas = [{"runa": n, "simbolo": tab[n]["simbolo"], "letras": letras_da[n], "vezes": conta[n], "sentido": tab[n]["sentido"], "reflexao": tab[n]["reflexao"]}
              for n in sorted(conta, key=lambda n: (-conta[n], [s[1] for s in seq].index(n)))]
    return {"texto": " ".join(palavras), "modo": modo, "svg": "".join(o), "sequencia": [{"letra": l, "runa": n, "simbolo": tab[n]["simbolo"]} for l, n in seq],
            "usadas": usadas, "escrita": "".join(tab[n]["simbolo"] for _, n in seq),
            "explicacao": ("Cada runa aparece uma vez; o tamanho cresce com o número de vezes que a letra apareceu; a mais repetida fica no centro e as outras em volta, "
                           "num polígono regular, quase encostando. O rótulo embaixo de cada runa é a letra do português que ela representa."
                           if modo == "resumo" else
                           "Todas as runas na ordem das letras, em volta do círculo, ligadas por uma estrela regular (o maior passo que não divide o número de runas)."),
            "aviso": "Transliteração pelo som (convenção moderna); o Futhark antigo não tem C, Q, V, X, Y. " + AVISO}


def runas_fichas():
    t = SB.tabela_runas()
    for r in t:
        r["svg"] = "".join(_svg_ini(60, 80, r["nome"]) + _desenhar_runa(r["nome"], 30, 40, 66, "#f0d9a8", 4) + ["</svg>"])
        r["letras_pt"] = sorted(k.upper() for k, v in RUNA_PT.items() if v == r["nome"]) + (["TH"] if r["nome"] == "Thurisaz" else ["NG"] if r["nome"] == "Ingwaz" else [])
    return t


# ====================================================================== sigilo de palavras sobrepostas
def sobreposto(d):
    """ação 'sigilo_sobreposto': um monograma por palavra principal (até 3), sobrepostos no mesmo centro, girados pela geometria
    da frequência e ligados por uma curva entre as pontas mais próximas"""
    frase = str(d.get("frase") or "").strip()[:200]
    ctx = SG.interpretar(frase, None, "semantico", True)
    conc = [c for c in ctx["conceitos"] if not c.get("da_intencao")][:3] or ctx["conceitos"][:1]
    if not conc:
        raise ValueError("Escreva uma frase com pelo menos uma palavra.")
    freq = ctx["frequencia"]
    raiz = freq["raiz"]
    onda = d.get("forma") != "circulo"
    tracos = SG.contorno({"onda": .018 if onda else 0, "duplo": False}, freq, "onda" if onda else "circulo")
    lados = raiz if raiz >= 3 else 6
    for t in SG.geometria_sagrada(lados, SG.R0 * .98):
        t["camada"] = "eixos"
        tracos.append(t)
    marcas, pontos, ancs = [], [], []
    n = len(conc)
    tam = 200 if n == 1 else 178
    giro_passo = 2 * math.pi / lados
    for i, c in enumerate(conc):
        mod = SG.gerar_monograma(c, True)
        tr, mk, an, _ = SG._colocar(mod, SG.CX, SG.CY, tam, giro_passo * i)
        for t in tr:
            t["concept_idx"] = i
        tracos += tr
        marcas += mk
        ancs.append(an)
    ligacoes = []
    for i in range(n - 1):
        best = None
        for a in ancs[i]:
            for b in ancs[i + 1]:
                dd = math.hypot(a["x"] - b["x"], a["y"] - b["y"])
                if dd > 14 and (best is None or dd < best[0]):
                    best = (dd, a, b)
        if best:
            pts = SG._desenhar_con(best[1], best[2], "curva")
            tracos.append({"pts": pts, "camada": "conexao", "motor": "conector", "modulo": "CON"})
            for p in (pts[0], pts[-1]):
                pontos.append({"x": p[0], "y": p[1], "r": 3.2, "camada": "nucleo"})
            ligacoes.append(f"{conc[i]['texto']} → {conc[i + 1]['texto']}")
    comuns = sorted(set(conc[0]["letras"]).intersection(*[set(c["letras"]) for c in conc[1:]])) if n > 1 else []
    des = {"tracos": tracos, "marcas": marcas, "pontos": pontos}
    return {"svg": SG.svg(des, False, bool(d.get("mono")), 440), "svg_claro": SG.svg(des, True, False, 900),
            "palavras": [{"palavra": c["texto"], "letras": "".join(c["letras"]), "cor": SG.CORES_CONCEITO[i % len(SG.CORES_CONCEITO)]} for i, c in enumerate(conc)],
            "frequencia": freq, "lados": lados, "letras_comuns": comuns, "ligacoes": ligacoes,
            "explicacao": [f"Cada palavra principal virou um monograma (as letras fundidas numa figura só), cada uma de uma cor.",
                           f"Os monogramas ficam sobrepostos no mesmo centro; cada um é girado {360 / lados:.0f}° em relação ao anterior, o ângulo do polígono de {lados} lados que a frequência da frase escolheu (raiz {raiz}).",
                           "Uma curva liga as pontas mais próximas de palavras vizinhas (bolinhas nas duas pontas)." if ligacoes else "Uma palavra só: o monograma fica sozinho no centro.",
                           f"Letras que as palavras têm em comum: {', '.join(comuns)}." if comuns else "As palavras não têm letra em comum."],
            "aviso": "Estudo gráfico; o programa não promete efeito."}


# ====================================================================== I Ching: uma jogada de três moedas
def iching_moedas():
    m = [secrets.choice((2, 3)) for _ in range(3)]
    s = sum(m)
    return {"moedas": m, "soma": s, "yang": s in (7, 9), "muda": s in (6, 9),
            "nome": {6: "partida que muda (yin velha)", 7: "inteira parada (yang jovem)", 8: "partida parada (yin jovem)", 9: "inteira que muda (yang velho)"}[s]}
