# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · formatos de mesa (14) e ordens das dezenas (11). Claude, 01/12/2026 (infraestrutura minha).

Origem da ideia e dos nomes: a pré-tela do doug na Mega (Resultado\\WEB\\matriz.html, lida só em leitura). A matemática das posições foi
REESCRITA aqui (não copiada) para uma mesa ESTÁTICA em caixa 1,6 × 1,0: sem rotação, sem pulso, sem brilho (regra de conforto visual do doug).
Onde a forma original deixava as 60 bolinhas apertadas demais para clicar (espiral, onda, círculo, anéis…), uma repulsão determinística
afasta só os pontos que estão perto demais; a forma continua reconhecível. O programa mede o afastamento mínimo (testes).
Uma mesa é: formato (onde cada posição fica) + ordem (qual dezena ocupa cada posição). A mesma dezena marcada de jeitos diferentes."""
import math

LARGURA, ALTURA = 1.6, 1.0
PRIMOS = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59}
FIBO = [1, 2, 3, 5, 8, 13, 21, 34, 55]

FORMATOS = {
    "grade": "Grade 6×10 (cartela)",
    "hexagonal": "Colmeia hexagonal",
    "piramide": "Pirâmide",
    "piramide_inv": "Pirâmide invertida",
    "diamante": "Diamante (losango)",
    "triangulo": "Triângulo",
    "circulo": "Círculo (relógio)",
    "aneis": "Anéis concêntricos",
    "espiral": "Espiral",
    "fibo": "Fibonacci (áurea)",
    "cruz": "Cruz",
    "onda": "Onda senoidal",
    "ampulheta": "Ampulheta",
    "dispersao": "Dispersão orgânica",
    # formatos da primeira tela da Mega (laboratorio_esoterico.py, janela Tkinter) que não existiam na matriz web
    "retangulo": "Retângulo (6×10 esticado)",
    "circulo3": "Círculo em 3 anéis",
    "hexagono": "Hexágono (5-6-7-8-9-8-7-6-5)",
    "pentagono": "Pentágono (6-8-10-12-14-10)",
    "quadrado_fixo": "Quadrado fixo (8×8)",
}
# os 14 da matriz web e os 6 da tela Tkinter (grade = quadrado 6×10 dela); o desenho do doug pede para manter todos
FORMATOS_ORIGINAIS = ["grade", "retangulo", "circulo3", "hexagono", "pentagono", "quadrado_fixo"]
ORDENS = {
    "natural": "Natural (1→60)",
    "reversa": "Reversa (60→1)",
    "par_impar": "Pares primeiro, ímpares depois",
    "freq": "Por frequência (mais saídas primeiro)",
    "atraso": "Por atraso (mais tempo sem sair primeiro)",
    "zigzag": "Zigue-zague",
    "espelho": "Espelhada (do meio pra fora)",
    "primos": "Primos primeiro",
    "fibonacci": "Fibonacci primeiro",
    "terminacao": "Agrupada por terminação",
    "aleatoria": "Aleatória (embaralhada, com semente)",
}
# o cálculo das ordens por frequência e por atraso olha só jogos ANTERIORES ao ponto de treino (nunca o futuro)
JANELA_FREQ = 121


# ------------------------------------------------------------------ ordens
def ordem_dezenas(ordem, historico=None, semente=1):
    """lista com as 60 dezenas na ordem dos slots (0..59). `historico` = lista de (concurso, dezenas) anteriores ao ponto de treino."""
    arr = list(range(1, 61))
    historico = historico or []
    if ordem == "natural":
        return arr
    if ordem == "reversa":
        return arr[::-1]
    if ordem == "par_impar":
        return [n for n in arr if n % 2 == 0] + [n for n in arr if n % 2]
    if ordem == "freq":
        f = [0] * 61
        for _c, d in historico[-JANELA_FREQ:]:
            for n in d:
                f[n] += 1
        return sorted(arr, key=lambda n: -f[n])
    if ordem == "atraso":
        atraso = [float("inf")] * 61
        for dist, (_c, d) in enumerate(reversed(historico)):       # 0 = jogo mais recente
            for n in d:
                if atraso[n] == float("inf"):
                    atraso[n] = dist
        return sorted(arr, key=lambda n: -atraso[n])
    if ordem == "zigzag":
        z = []
        for l in range(6):
            lin = arr[l * 10:l * 10 + 10]
            z.extend(lin[::-1] if l % 2 else lin)
        return z
    if ordem == "espelho":
        m = []
        for k in range(30):
            m.append(30 - k)
            m.append(31 + k)
        return m
    if ordem == "primos":
        return [n for n in arr if n in PRIMOS] + [n for n in arr if n not in PRIMOS]
    if ordem == "fibonacci":
        return FIBO + [n for n in arr if n not in FIBO]
    if ordem == "terminacao":
        return [n for d in range(10) for n in arr if n % 10 == d]
    if ordem == "aleatoria":
        s = int(semente) % 233280 or 1
        for i in range(len(arr) - 1, 0, -1):
            s = (s * 9301 + 49297) % 233280
            j = int(s / 233280 * (i + 1))
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    raise ValueError("ordem desconhecida: " + str(ordem))


# ------------------------------------------------------------------ formatos (posição de cada slot)
def _por_linhas(contagens, cw, ch, cx, cy, deslocar_pares=False):
    pts, nlin = [], len(contagens)
    for lin, qtd in enumerate(contagens):
        larg = (qtd - 1) * cw
        for col in range(qtd):
            pts.append((cx - larg / 2 + col * cw, cy - (nlin - 1) * ch / 2 + lin * ch))
    return pts[:60]


def _base(formato, semente=1):
    cx, cy, R = LARGURA / 2, ALTURA / 2, 0.46
    pts = []
    if formato == "grade":
        w, h = R * 2.3, R * 1.35
        for i in range(60):
            col, lin = i % 10, i // 10
            pts.append((cx - w / 2 + w * (col + .5) / 10, cy - h / 2 + h * (lin + .5) / 6))
    elif formato == "hexagonal":
        pts = _por_linhas([7, 8, 9, 10, 9, 8, 9], R * .33, R * .27, cx, cy)
    elif formato in ("piramide", "piramide_inv"):
        # linhas 1,2,...,10 (55) e as 5 que sobram numa base de 5; a ponta fica no alto (ou embaixo, na invertida)
        cont = list(range(1, 11)) + [5]
        pts = _por_linhas(cont, R * .24, R * .17, cx, cy)
        if formato == "piramide_inv":
            pts = [(x, 2 * cy - y) for x, y in pts]
    elif formato == "diamante":
        pts = _por_linhas([3, 5, 7, 9, 10, 9, 7, 5, 3, 2], R * .24, R * .17, cx, cy)
    elif formato == "triangulo":
        # triângulo equilátero, 60 pontos a passos IGUAIS ao longo do contorno, começando no vértice de cima
        vs = [(cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))) for a in (-90, 30, 150)]
        per = 3 * math.dist(vs[0], vs[1])
        for i in range(60):
            t = i / 60 * per
            lado = int(t // (per / 3))
            f = (t - lado * per / 3) / (per / 3)
            (x1, y1), (x2, y2) = vs[lado], vs[(lado + 1) % 3]
            pts.append((x1 + (x2 - x1) * f, y1 + (y2 - y1) * f))
    elif formato == "circulo":
        for i in range(60):
            a = -math.pi / 2 + i / 60 * 2 * math.pi
            pts.append((cx + R * 1.5 * math.cos(a), cy + R * .96 * math.sin(a)))      # elipse: aproveita a largura da caixa para os cartões ficarem maiores
    elif formato == "aneis":
        for i in range(60):
            an, po = i // 12, i % 12
            a, r = po / 12 * 2 * math.pi + an * .26, R * (.3 + an * .17)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    elif formato == "espiral":
        # espiral de Arquimedes com os 60 pontos a passos IGUAIS de arco (a original espaçava por ângulo e apertava o centro)
        a_esp, r, th, ds = 0.0135, 0.09, 0.0, 0.072
        for i in range(60):
            pts.append((cx + r * math.cos(th), cy + r * math.sin(th)))
            dth = ds / math.hypot(r, a_esp)
            th += dth
            r = 0.09 + a_esp * th
    elif formato == "fibo":
        phi = math.pi * (3 - math.sqrt(5))
        for i in range(60):
            a, r = i * phi, R * math.sqrt((i + .5) / 60)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    elif formato == "cruz":
        # cruz grossa: centro 2×2 e quatro braços de 2 de largura por 7 de comprimento (4 + 4·14 = 60), do centro para fora
        c = 0.062
        pts_cel = [(0, 0), (1, 0), (0, 1), (1, 1)]
        for braco in range(4):
            for camada in range(7):
                for lado in range(2):
                    if braco == 0:
                        pts_cel.append((2 + camada, lado))
                    elif braco == 1:
                        pts_cel.append((lado, 2 + camada))
                    elif braco == 2:
                        pts_cel.append((-1 - camada, lado))
                    else:
                        pts_cel.append((lado, -1 - camada))
        pts = [(cx + (gx - 0.5) * c, cy + (gy - 0.5) * c) for gx, gy in pts_cel]
    elif formato == "onda":
        # três ondas senoidais paralelas (a original punha os 60 pontos numa linha só, apertados demais para clicar)
        for faixa in range(3):
            for i in range(20):
                fr = i / 19
                pts.append((cx - R * 1.45 + fr * R * 2.9, cy + (faixa - 1) * R * .5 + math.sin(fr * math.pi * 4 + faixa * .6) * R * .16))
    elif formato == "ampulheta":
        for i in range(60):
            cima = i < 30
            k = i if cima else i - 30
            larg = R * (1.5 - (k / 29) * 1.0) if cima else R * (.5 + (k / 29) * 1.0)
            col, lin = k % 6, k // 6
            y = cy - R * .85 + lin * R * .16 if cima else cy + R * .09 + lin * R * .16
            pts.append((cx - larg / 2 + (col / 5) * larg, y))
    elif formato == "retangulo":
        for i in range(60):
            pts.append((0.06 + (LARGURA - 0.12) * ((i % 10) + .5) / 10, 0.06 + (ALTURA - 0.12) * ((i // 10) + .5) / 6))
    elif formato == "quadrado_fixo":
        lado = ALTURA - 0.1
        for i in range(60):
            pts.append((cx - lado / 2 + lado * ((i % 8) + .5) / 8, cy - lado / 2 + lado * ((i // 8) + .5) / 8))
    elif formato == "hexagono":
        pts = _por_linhas([5, 6, 7, 8, 9, 8, 7, 6, 5], R * .21, R * .21 * .866, cx, cy)
    elif formato == "pentagono":
        pts = _por_linhas([6, 8, 10, 12, 14, 10], R * .21, R * .21, cx, cy)
    elif formato == "circulo3":
        a_max, b_max = LARGURA / 2 * .92, ALTURA / 2 * .92
        ra = [LARGURA / 2 * .30 + (a_max - LARGURA / 2 * .30) * k / 2 for k in range(3)]
        rb = [ALTURA / 2 * .30 + (b_max - ALTURA / 2 * .30) * k / 2 for k in range(3)]
        circ = [math.pi * (a + b) * (1 + 3 * ((a - b) / (a + b)) ** 2 / (10 + math.sqrt(4 - 3 * ((a - b) / (a + b)) ** 2))) for a, b in zip(ra, rb)]
        base = [max(1, round(60 * c / sum(circ))) for c in circ]
        ordem_an = sorted(range(3), key=lambda i: -circ[i])
        k = 0
        while sum(base) != 60:                           # acerta o total sem mudar o jeito do reparto
            i = ordem_an[k % 3]
            base[i] += 1 if sum(base) < 60 else -1
            k += 1
        for ri, (a, b, mm) in enumerate(zip(ra, rb, base)):
            t0 = math.pi / mm if ri % 2 else 0.0
            for j in range(mm):
                ang = t0 + j / mm * 2 * math.pi
                pts.append((cx + a * math.cos(ang), cy + b * math.sin(ang)))
    elif formato == "dispersao":
        for i in range(60):
            sd = math.sin(i * 127.1 + semente) * 43758.5
            a = (sd - math.floor(sd)) * math.pi * 2
            r = R * (.15 + (math.sin(i * 311.7 + semente) * .5 + .5) * .85)
            pts.append((cx + 1.15 * r * math.cos(a), cy + r * math.sin(a)))
    else:
        raise ValueError("formato desconhecido: " + str(formato))
    return pts


def _relaxar(pts, dmin, margem=0.045, voltas=400):
    """repulsão determinística: afasta só pares mais próximos que dmin e mantém tudo dentro da caixa."""
    p = [list(x) for x in pts]
    for _ in range(voltas):
        mexeu = False
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                dx, dy = p[j][0] - p[i][0], p[j][1] - p[i][1]
                d = math.hypot(dx, dy)
                if d < dmin:
                    if d < 1e-9:
                        dx, dy, d = math.cos(i * 2.399), math.sin(i * 2.399), 1.0
                    f = (dmin - d) / 2 / d
                    p[i][0] -= dx * f
                    p[i][1] -= dy * f
                    p[j][0] += dx * f
                    p[j][1] += dy * f
                    mexeu = True
        for q in p:
            q[0] = min(LARGURA - margem, max(margem, q[0]))
            q[1] = min(ALTURA - margem, max(margem, q[1]))
        if not mexeu:
            break
    return [tuple(q) for q in p]


def _enquadrar(pts, margem=0.06):
    """ajusta a forma para ocupar a caixa (sem deformar), com margem."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    k = min((LARGURA - 2 * margem) / w if w else 1e9, (ALTURA - 2 * margem) / h if h else 1e9)
    k = min(k, 1.35)                       # não esticar formas pequenas demais
    cx0, cy0 = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return [(LARGURA / 2 + (x - cx0) * k, ALTURA / 2 + (y - cy0) * k) for x, y in pts]


_CACHE = {}


def posicoes(formato, semente=1):
    """60 pontos (x, y) na caixa 1,6 × 1,0, um por slot, e o raio de cada bolinha (o mesmo para todas)."""
    chave = (formato, semente if formato == "dispersao" else 0)
    if chave in _CACHE:
        return _CACHE[chave]
    base = _base(formato, semente)
    if formato in ("retangulo", "quadrado_fixo"):
        pts = base
    elif formato == "dispersao":
        pts = _enquadrar(base)
        pts = _relaxar(pts, 0.13, voltas=800)          # só a dispersão precisa de repulsão para ficar espalhada por igual
        pts = _enquadrar(pts, margem=0.07)
    else:
        pts = _enquadrar(base, margem=0.07)
    dmin = min(math.hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(pts) for b in pts[i + 1:])
    cheb = min(max(abs(a[0] - b[0]), abs(a[1] - b[1])) for i, a in enumerate(pts) for b in pts[i + 1:])
    if formato == "retangulo":
        hw, hh = (LARGURA - 0.12) / 10 * .47, (ALTURA - 0.12) / 6 * .47
    else:
        hw = hh = min(0.065, cheb * 0.47)
    r = round(min(hw, hh), 4)
    if len(_CACHE) >= 128: _CACHE.pop(next(iter(_CACHE)))
    _CACHE[chave] = {"formato": formato, "pontos": [(round(x, 4), round(y, 4)) for x, y in pts], "raio": r, "meio_largura": round(hw, 4), "meio_altura": round(hh, 4),
                     "afastamento_minimo": round(dmin, 4), "cheb_minimo": round(cheb, 4)}
    return _CACHE[chave]


def mesa(formato, ordem, historico=None, semente=1):
    """tudo o que a tela precisa para desenhar a mesa: onde cada dezena fica."""
    pos = posicoes(formato, semente)
    arr = ordem_dezenas(ordem, historico, semente)
    return {"formato": formato, "ordem": ordem, "raio": pos["raio"], "hw": pos["meio_largura"], "hh": pos["meio_altura"], "largura": LARGURA, "altura": ALTURA,
            "dezenas": [{"n": n, "x": pos["pontos"][slot][0], "y": pos["pontos"][slot][1], "slot": slot} for slot, n in enumerate(arr)]}


def contrato():
    """conteúdo do formatos_mesa.json (nome, 60 posições e raio de cada formato; nome de cada ordem)."""
    return {"versao": "formatos_mesa v1", "caixa": [LARGURA, ALTURA],
            "origem": "nomes e ideia: pré-tela do doug (Mega, matriz.html); posições reescritas pelo Claude em 01/12/2026, mesa estática",
            "formatos": {k: {"nome": v, **{kk: vv for kk, vv in posicoes(k).items() if kk != "formato"}} for k, v in FORMATOS.items()},
            "ordens": ORDENS}
