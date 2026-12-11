# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · MESA DE PÊNDULO (gráficos de radiestesia). Claude, 06/12/2026 (pedido do doug).
 - catálogo de gráficos prontos (leque, rosa, régua) desenhados por fórmula, para ver, baixar (escuro ou claro, para imprimir) e usar;
 - "Montar o meu": gráfico próprio com 2 a 26 rótulos;
 - COMPARATIVO MEDIDO entre gráficos (quantas posições, chance do acaso, bits, abertura de cada setor, quantas tentativas para ver 10 pontos acima do acaso);
 - TESTE CEGO: o programa sorteia o alvo (setor do gráfico), TRANCA com uma impressão digital e só mostra depois do palpite; o placar é comparado com o acaso 1/N
   pela conta binomial exata (a mesma do Zener e do dado). Sem pêndulo também vale ("instrumento": pêndulo, varetas, intuição), para comparar.
Honestidade: ver padroes_pendulo.py (o que a ciência diz). O motor do Tarô não é tocado: esta mesa tem o seu próprio motor de teste cego."""
import hashlib
import math
import secrets
import threading
import time

from . import armazem
from . import estatistica as E
from . import padroes_pendulo as P

MIN_ROTULOS, MAX_ROTULOS = 2, 120   # 06/12: antes 26; acima de 32 o desenho usa anéis
POR_ANEL = 32
INSTRUMENTOS = {"pendulo": "pêndulo", "varetas": "varetas", "intuicao": "só intuição (sem instrumento)", "dedo": "dedo sobre o gráfico"}


# ============================================================================ catálogo
def _por_id(gid, personalizados=None):
    g = next((x for x in P.GRAFICOS if x["id"] == gid), None)
    if g is None and personalizados:
        g = next((x for x in personalizados if x["id"] == gid), None)
    if g is None:
        raise ValueError("Gráfico desconhecido: " + str(gid)[:30])
    return g


def info(g):
    """números do comparativo; N = posições, chance do acaso, bits por resposta, abertura do setor e quantas tentativas para ver 10 pontos acima do acaso"""
    n = len(g["rotulos"])
    p0 = 1.0 / n
    aneis = 1 if g.get("regioes") else max(1, -(-n // POR_ANEL))
    por_anel = n if aneis == 1 else -(-n // aneis)
    graus = (180.0 if g["forma"] == "leque" else 360.0) / por_anel if g["forma"] != "regua" else None
    p1 = min(0.999, p0 + 0.10)
    ten = E.tentativas_para_ver_taxa(p0, p1)
    p1b = min(0.999, 2 * p0)
    ten2 = E.tentativas_para_ver_taxa(p0, p1b) if p1b > p0 else None
    leg = "—" if graus is None else ("boa" if graus >= 20 else "média" if graus >= 10 else "difícil de ler (setores estreitos)")
    return {"posicoes": n, "aneis": aneis, "regioes": len(g["regioes"]) if g.get("regioes") else 0, "foto": bool(g.get("foto")), "acaso": round(p0, 4), "bits": round(math.log2(n), 2), "abertura_graus": None if graus is None else round(graus, 1), "leitura": leg,
            "tentativas_10_pontos": ten, "tentativas_dobro": ten2}


def catalogo():
    out = []
    for g in P.GRAFICOS:
        d = {k: v for k, v in g.items()}
        d["info"] = info(g)
        out.append(d)
    return {"graficos": out, "grupos": P.GRUPOS, "aviso": P.AVISO_PENDULO, "instrumentos": INSTRUMENTOS}


def comparar():
    linhas = []
    for g in P.GRAFICOS:
        i = info(g)
        linhas.append({"id": g["id"], "nome": g["nome"], "forma": g["forma"], "grupo": g["grupo"], "confianca": g["confianca"], **i})
    mais_bits = sorted(linhas, key=lambda x: -x["bits"])[:3]
    teste = sorted([x for x in linhas if x["posicoes"] >= 3 and x["tentativas_dobro"]], key=lambda x: x["tentativas_dobro"])[:3]
    leitura = ("Mediu-se por conta, em cada gráfico: POSIÇÕES (quantas respostas possíveis), ACASO (chance de acertar chutando = 1 sobre as posições), BITS (informação de uma resposta), "
               "ABERTURA (ângulo de cada setor: abaixo de 10 graus fica difícil de ler) e duas colunas de TENTATIVAS no teste cego, com 80% de poder: para o placar mostrar o DOBRO do acaso "
               "e para mostrar 10 PONTOS percentuais acima do acaso. Elas dão ordens diferentes de propósito: o dobro do acaso é detectado mais rápido nos gráficos de poucas posições "
               "(sim/não), enquanto 10 pontos acima é um efeito enorme para quem tem 26 posições (de 4% para 14%) e por isso bastam poucas tentativas. A escolha depende do efeito que "
               "você supõe. Para USAR no dia a dia: poucas posições e setores largos. Não existe 'o melhor' em tudo.")
    return {"graficos": linhas, "mais_bits": [x["id"] for x in mais_bits], "menos_tentativas": [x["id"] for x in teste], "leitura": leitura}


# ============================================================================ desenho
def _p(cx, cy, r, ang_graus):
    a = math.radians(ang_graus)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def _setor(cx, cy, r0, r1, a0, a1):
    x0, y0 = _p(cx, cy, r1, a0)
    x1, y1 = _p(cx, cy, r1, a1)
    x2, y2 = _p(cx, cy, r0, a1)
    x3, y3 = _p(cx, cy, r0, a0)
    grande = 1 if (a1 - a0) > 180 else 0
    return f"M{x0:.1f},{y0:.1f} A{r1},{r1} 0 {grande} 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{r0},{r0} 0 {grande} 0 {x3:.1f},{y3:.1f} Z"


def _esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg_grafico(g, claro=False, largura=480, destaque=None):
    """claro=True: linhas pretas em fundo branco, para imprimir. 'destaque' = índice do setor a realçar (resultado do teste)."""
    n = len(g["rotulos"])
    tinta = "#111" if claro else "#e4ebf2"
    linha = "#444" if claro else "#8497ab"
    cores = g.get("cores")
    forma = g["forma"]
    if forma == "regua":
        return _svg_regua(g, claro, largura)
    if g.get("regioes") or g.get("foto") or n > POR_ANEL:
        return _svg_composto(g, claro, largura, destaque)
    W, H = (400, 250) if forma == "leque" else (400, 400)
    cx, cy = (200, 225) if forma == "leque" else (200, 200)
    R, r0 = (185, 46) if forma == "leque" else (185, 42)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{largura}" height="{largura * H / W:.0f}" role="img" aria-label="{_esc(g["nome"])}">']
    if claro:
        out.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
    a_ini, a_total = (180.0, 180.0) if forma == "leque" else (-90.0, 360.0)
    paso = a_total / n
    for k in range(n):
        a0, a1 = a_ini + k * paso, a_ini + (k + 1) * paso
        if cores:
            fill = cores[k % len(cores)]
            op = ".38" if claro else ".30"
        else:
            fill = P.C_FRIAS[k % len(P.C_FRIAS)]
            op = ".18" if claro else ".16"
        if destaque is not None and k == destaque:
            fill, op = ("#1a7f4b", ".45") if claro else ("#a9d6bd", ".55")
        out.append(f'<path d="{_setor(cx, cy, r0, R, a0, a1)}" fill="{fill}" fill-opacity="{op}" stroke="{linha}" stroke-width="1"/>')
        am = (a0 + a1) / 2
        rx, ry = _p(cx, cy, (R + r0) / 2 + (R - r0) * .06, am)
        larg_arco = math.radians(paso) * ((R + r0) / 2)
        rot_rad = larg_arco < 30 and n > 12
        fs = max(6.5, min(15, larg_arco * .6 if not rot_rad else (R - r0) * .16))
        rot = ""
        if rot_rad:
            rot_ang = am if (am % 360) < 90 or (am % 360) > 270 else am - 180
            rot = f' transform="rotate({rot_ang:.1f} {rx:.1f} {ry:.1f})"'
        txt = g["rotulos"][k]
        if not rot_rad and len(txt) > 6:
            fs = min(fs, larg_arco * .22 + 3)
        out.append(f'<text x="{rx:.1f}" y="{ry:.1f}" font-size="{fs:.1f}" text-anchor="middle" dominant-baseline="central" fill="{tinta}" font-family="Arial"{rot}>{_esc(txt)}</text>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r0 - 12}" fill="none" stroke="{linha}" stroke-width="1"/><circle cx="{cx}" cy="{cy}" r="3" fill="{tinta}"/>')
    if forma == "leque":
        out.append(f'<line x1="{cx - R - 6}" y1="{cy}" x2="{cx + R + 6}" y2="{cy}" stroke="{linha}" stroke-width="1"/>')
    out.append("</svg>")
    return "".join(out)


CORES_REGIAO = ["#7fa7c9", "#8fbf9f", "#c9b27f", "#b78fa7", "#8fb3b3", "#c98f7f", "#9fa7d6", "#a9c97f", "#d6a0b8", "#7fc9c0", "#c9c27f", "#a58fc9"]


def _texto_setor(out, cx, cy, r_med, am, arco, rad_len, txt, tinta, fs_max=12.0, radial=True):
    """escreve um rótulo no meio de um setor; 'radial' = ao longo do raio (setores estreitos), senão na horizontal"""
    rx, ry = _p(cx, cy, r_med, am)
    fs = min(fs_max, arco * 0.62, rad_len / max(3.0, len(txt) * 0.56))
    fs = max(4.8, fs)
    rot = ""
    if radial:
        a = am % 360
        ang = am if (a < 90 or a > 270) else am - 180
        rot = f' transform="rotate({ang:.1f} {rx:.1f} {ry:.1f})"'
    out.append(f'<text x="{rx:.1f}" y="{ry:.1f}" font-size="{fs:.1f}" text-anchor="middle" dominant-baseline="central" fill="{tinta}" font-family="Arial"{rot}>{_esc(txt)}</text>')


def _svg_composto(g, claro, largura, destaque=None):
    """leque/rosa com ANÉIS (mais de 32 posições), REGIÕES (faixas com nome na borda) e FOTO 3x4 no centro.
    A ordem dos rótulos é a de g['rotulos'] (a mesma do teste cego); 'destaque' realça o setor sorteado."""
    n = len(g["rotulos"])
    tinta = "#111" if claro else "#e4ebf2"
    linha = "#444" if claro else "#8497ab"
    forma = g["forma"]
    leque = forma == "leque"
    regs = g.get("regioes")
    foto = bool(g.get("foto"))
    if regs:
        if leque:
            W, H, cx, cy = 580, 345, 290, 318
            r0 = 124 if foto else 62
        else:
            W, H, cx, cy = 600, 600, 300, 300
            r0 = 80 if foto else 42
        R_it, R_reg = 236, 272
        aneis = 1
    else:
        aneis = max(1, -(-n // POR_ANEL))
        if leque:
            W, H, cx, cy = 460, 270, 230, 245
            r0 = 124 if foto else 46
        else:
            W, H, cx, cy = 460, 460, 230, 230
            r0 = 80 if foto else 42
        R_it = R_reg = 212
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{largura}" height="{largura * H / W:.0f}" role="img" aria-label="{_esc(g["nome"])}">']
    if claro:
        out.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
    a_ini, a_total = (180.0, 180.0) if leque else (-90.0, 360.0)
    # --- posições dos itens: (anel, índice no anel, nº de setores do anel, região)
    reg_de = []
    if regs:
        for ri, r in enumerate(regs):
            reg_de += [ri] * len(r["itens"])
    else:
        reg_de = [None] * n
    por_anel = n if aneis == 1 else -(-n // aneis)
    larg_anel = (R_it - r0) / aneis
    for k in range(n):
        anel = k // por_anel if aneis > 1 else 0
        dentro = k - anel * por_anel
        total_anel = min(por_anel, n - anel * por_anel) if aneis > 1 else n
        paso = a_total / total_anel
        a0, a1 = a_ini + dentro * paso, a_ini + (dentro + 1) * paso
        rr1 = R_it - anel * larg_anel
        rr0 = rr1 - larg_anel
        ri = reg_de[k]
        if ri is not None:
            fill, op = CORES_REGIAO[ri % len(CORES_REGIAO)], (".40" if claro else ".30")
        else:
            fill, op = P.C_FRIAS[(k + anel) % len(P.C_FRIAS)], (".20" if claro else ".16")
        if destaque is not None and k == destaque:
            fill, op = ("#1a7f4b", ".5") if claro else ("#a9d6bd", ".6")
        out.append(f'<path d="{_setor(cx, cy, rr0, rr1, a0, a1)}" fill="{fill}" fill-opacity="{op}" stroke="{linha}" stroke-width=".8"/>')
        arco = math.radians(paso) * (rr0 + rr1) / 2
        _texto_setor(out, cx, cy, (rr0 + rr1) / 2, (a0 + a1) / 2, arco, rr1 - rr0 - 4 if aneis == 1 else (rr1 - rr0) - 3, g["rotulos"][k], tinta,
                     fs_max=11.5 if aneis == 1 else 10, radial=(aneis == 1 or arco < 26 or len(g["rotulos"][k]) > 5))
    # --- faixa das regiões, na borda
    if regs:
        k0 = 0
        paso = a_total / n
        for ri, r in enumerate(regs):
            k1 = k0 + len(r["itens"])
            a0, a1 = a_ini + k0 * paso, a_ini + k1 * paso
            cor = CORES_REGIAO[ri % len(CORES_REGIAO)]
            out.append(f'<path d="{_setor(cx, cy, R_it, R_reg, a0, a1)}" fill="{cor}" fill-opacity="{".75" if claro else ".5"}" stroke="{linha}" stroke-width="1.4"/>')
            out.append(f'<line x1="{_p(cx, cy, r0, a0)[0]:.1f}" y1="{_p(cx, cy, r0, a0)[1]:.1f}" x2="{_p(cx, cy, R_it, a0)[0]:.1f}" y2="{_p(cx, cy, R_it, a0)[1]:.1f}" stroke="{linha}" stroke-width="1.6"/>')
            am = (a0 + a1) / 2
            rx, ry = _p(cx, cy, (R_it + R_reg) / 2, am)
            arco = math.radians(a1 - a0) * (R_it + R_reg) / 2
            fs = max(5.5, min(11.5, arco / max(3.0, len(r["nome"]) * 0.62)))
            ang = (am + 90) % 360
            if 90 < ang < 270:
                ang -= 180
            out.append(f'<text x="{rx:.1f}" y="{ry:.1f}" font-size="{fs:.1f}" font-weight="bold" text-anchor="middle" dominant-baseline="central" fill="{tinta}" font-family="Arial" transform="rotate({ang:.1f} {rx:.1f} {ry:.1f})">{_esc(r["nome"])}</text>')
            k0 = k1
        # fecha a última divisa da faixa
        xa, ya = _p(cx, cy, r0, a_ini + a_total)
        xb, yb = _p(cx, cy, R_it, a_ini + a_total)
        if leque:
            out.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{linha}" stroke-width="1.6"/>')
    # --- centro
    if foto:
        fw, fh = 78, 104
        if leque:
            fx, fy = cx - fw / 2, cy - fh
        else:
            fx, fy = cx - fw / 2, cy - fh / 2
        out.append(f'<rect x="{fx:.1f}" y="{fy:.1f}" width="{fw}" height="{fh}" fill="{"#fff" if claro else "#0e1a26"}" stroke="{tinta}" stroke-width="1.2" stroke-dasharray="5 3"/>')
        for i, t in enumerate(("foto do", "consulente", "3 x 4")):
            out.append(f'<text x="{cx}" y="{fy + fh / 2 - 12 + i * 13:.1f}" font-size="9.5" text-anchor="middle" fill="{linha}" font-family="Arial">{t}</text>')
    else:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{max(8, r0 - 12)}" fill="none" stroke="{linha}" stroke-width="1"/><circle cx="{cx}" cy="{cy}" r="3" fill="{tinta}"/>')
    if leque:
        out.append(f'<line x1="{cx - (R_reg if regs else R_it) - 6}" y1="{cy}" x2="{cx + (R_reg if regs else R_it) + 6}" y2="{cy}" stroke="{linha}" stroke-width="1"/>')
    out.append("</svg>")
    return "".join(out)


def _svg_regua(g, claro, largura):
    tinta = "#111" if claro else "#e4ebf2"
    linha = "#444" if claro else "#8497ab"
    n = len(g["rotulos"])
    W, H = 440, 120
    x0, x1, y = 20, 420, 60
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{largura}" height="{largura * H / W:.0f}" role="img" aria-label="{_esc(g["nome"])}">']
    if claro:
        out.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
    out.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{tinta}" stroke-width="2"/>')
    for k, rot in enumerate(g["rotulos"]):
        x = x0 + (x1 - x0) * k / (n - 1)
        grande = k % 2 == 0
        out.append(f'<line x1="{x:.1f}" y1="{y - (12 if grande else 6)}" x2="{x:.1f}" y2="{y + (12 if grande else 6)}" stroke="{linha}" stroke-width="1"/>')
        if grande:
            out.append(f'<text x="{x:.1f}" y="{y + 26}" font-size="9" text-anchor="middle" fill="{tinta}" font-family="Arial">{_esc(rot)}</text>')
    if g.get("marca"):
        v = int(g["marca"])
        xm = x0 + (x1 - x0) * v / int(g["rotulos"][-1])
        out.append(f'<path d="M{xm - 6:.1f},{y - 28} L{xm + 6:.1f},{y - 28} L{xm:.1f},{y - 16} Z" fill="{"#1a7f4b" if claro else "#a9d6bd"}"/>'
                   f'<text x="{xm:.1f}" y="{y - 33}" font-size="9" text-anchor="middle" fill="{tinta}" font-family="Arial">{v} (referência citada)</text>')
    out.append("</svg>")
    return "".join(out)


def grafico(d, personalizados=None):
    """ação 'pen_grafico': {id, claro, largura} -> svg"""
    g = _por_id(str(d.get("id", "")), personalizados)
    largura = max(160, min(1200, int(d.get("largura") or 480)))
    return {"grafico": g, "info": info(g), "svg": svg_grafico(g, bool(d.get("claro")), largura), "aviso": P.AVISO_PENDULO}


def _lista(texto):
    """separa palavras por vírgula, ponto e vírgula ou linha"""
    for ch in (";", "\n", "\r", "\t"):
        texto = texto.replace(ch, ",")
    return [x.strip()[:24] for x in texto.split(",") if x.strip()]


def validar_proprio(d):
    """aceita: lista simples (separada por vírgula/linha) OU linhas 'Região: item, item' (gráfico por regiões); 'foto' põe o quadrado 3x4 no centro"""
    nome = str(d.get("nome") or "").strip()[:60]
    rot = d.get("rotulos")
    regioes = None
    if isinstance(rot, str):
        linhas = [x for x in rot.replace("\r", "\n").split("\n") if x.strip()]
        if sum(1 for x in linhas if ":" in x) >= 2:
            regioes = []
            for ln in linhas:
                if ":" not in ln:
                    raise ValueError("No modo por regiões, toda linha precisa ter o formato  Região: item, item, item.")
                nm, itens = ln.split(":", 1)
                itens = _lista(itens)
                if not nm.strip() or not itens:
                    raise ValueError("Cada região precisa de um nome e de ao menos um item.")
                regioes.append({"nome": nm.strip()[:20], "itens": itens})
            if len(regioes) > 12:
                raise ValueError("No máximo 12 regiões.")
            rot = [i for r in regioes for i in r["itens"]]
        else:
            rot = _lista(rot)
    if not isinstance(rot, list):
        raise ValueError("Mande os rótulos separados por vírgula.")
    rot = [str(x).strip()[:24] for x in rot if str(x).strip()]
    if not MIN_ROTULOS <= len(rot) <= MAX_ROTULOS:
        raise ValueError(f"Um gráfico precisa de {MIN_ROTULOS} a {MAX_ROTULOS} rótulos (veio com {len(rot)}).")
    vistos, repetidos = set(), []
    for x in rot:
        if x.lower() in vistos and x not in repetidos:
            repetidos.append(x)
        vistos.add(x.lower())
    if repetidos:
        raise ValueError("Os rótulos não podem se repetir. Repetidos: " + ", ".join(repetidos[:6]) + ("…" if len(repetidos) > 6 else "") + ".")
    forma = str(d.get("forma", "leque"))
    if forma not in ("leque", "rosa"):
        raise ValueError("A forma é leque ou rosa.")
    g = {"nome": nome or "Meu gráfico", "forma": forma, "rotulos": rot}
    if regioes:
        g["regioes"] = regioes
    if d.get("foto") in (True, 1, "1", "true", "sim"):
        g["foto"] = True
    return g


# ============================================================================ gráficos próprios + teste cego
def previa(d):
    """ação 'pen_previa': desenha o gráfico próprio SEM guardar nada"""
    g = validar_proprio(d)
    return {"svg": svg_grafico(g), "info": info(g)}


class MesaPendulo:
    def __init__(self, pasta_dados, perfil_ok):
        self.arq_graficos = f"{pasta_dados}/pendulo_graficos.json"
        self.arq_blocos = f"{pasta_dados}/pendulo_blocos.json"
        self.perfil_ok = perfil_ok
        self.trava = threading.RLock()

    # ---- meus gráficos
    def _proprios(self):
        return armazem.ler(self.arq_graficos, {"itens": []})["itens"]

    def proprios(self, perfil):
        return [i for i in self._proprios() if i["perfil"] == perfil and not i.get("arquivado")]

    def salvar_proprio(self, perfil, d):
        perfil = self.perfil_ok(perfil)
        g = validar_proprio(d)
        with self.trava:
            itens = self._proprios()
            if sum(1 for i in itens if i["perfil"] == perfil and not i.get("arquivado")) >= 100:
                raise ValueError("Você já tem 100 gráficos próprios. Arquive alguns.")
            item = {"id": "mg" + secrets.token_hex(12), "perfil": perfil, "criado": time.strftime("%Y-%m-%dT%H:%M:%S"), "grupo": "Meus gráficos", "confianca": "feito por você",
                    "para_que": "gráfico montado por você", "como_usar": "", "fonte": "montado pelo usuário", **g}
            itens.append(item)
            armazem.gravar(self.arq_graficos, {"itens": itens})
        return {"grafico": dict(item, info=info(item)), "svg": svg_grafico(item)}

    def arquivar_proprio(self, perfil, gid):
        perfil = self.perfil_ok(perfil)
        with self.trava:
            itens = self._proprios()
            ok = False
            for i in itens:
                if i["id"] == gid and i["perfil"] == perfil and not i.get("arquivado"):
                    i["arquivado"] = True
                    ok = True
            if ok:
                armazem.gravar(self.arq_graficos, {"itens": itens})
        return ok

    # ---- teste cego
    def _blocos(self):
        return armazem.ler(self.arq_blocos, {"sessoes": []})["sessoes"]

    def _salvar(self, bs):
        armazem.gravar(self.arq_blocos, {"sessoes": bs})

    def aberta(self, perfil):
        return next((s for s in reversed(self._blocos()) if s["perfil"] == perfil and s["estado"] == "aberta"), None)

    @staticmethod
    def _nova_tentativa(sessao, n):
        n_pos = len(sessao["grafico"]["rotulos"])
        alvo, sal = secrets.randbelow(n_pos), secrets.token_hex(24)
        imp = hashlib.sha256(f"{sessao['id']}|{n}|{alvo}|{sal}".encode()).hexdigest()[:16]
        return {"n": n, "alvo": alvo, "sal": sal, "impressao": imp, "selado": None, "palpite": None, "acertou": None, "confianca": None, "tempo_s": None}

    def vista(self, s):
        """o que a tela vê: NUNCA o alvo de uma tentativa ainda não selada"""
        if s is None:
            return None
        feitas = [t for t in s["tentativas"] if t["selado"]]
        atual = next((t for t in s["tentativas"] if not t["selado"]), None) if s["estado"] == "aberta" else None
        n, k = len(feitas), sum(1 for t in feitas if t["acertou"])
        p = 1.0 / len(s["grafico"]["rotulos"])
        return {"id": s["id"], "grafico": s["grafico"], "instrumento": s["instrumento"], "instrumento_nome": INSTRUMENTOS[s["instrumento"]], "tamanho": s["tamanho"], "estado": s["estado"],
                "feitas": n, "acertos": k, "acaso": round(p, 4), "esperado_ate_aqui": round(n * p, 2), "hipotese": s.get("hipotese", ""),
                "atual": None if atual is None else {"n": atual["n"], "impressao": atual["impressao"]},
                "ultima": None if not feitas else {k2: feitas[-1][k2] for k2 in ("n", "alvo", "palpite", "acertou", "sal", "impressao")}}

    def iniciar(self, perfil, d, personalizados_do_perfil=None):
        perfil = self.perfil_ok(perfil)
        g = _por_id(str(d.get("grafico", "")), personalizados_do_perfil)
        if len(g["rotulos"]) < 2:
            raise ValueError("O gráfico precisa de ao menos 2 posições.")
        inst = str(d.get("instrumento", "pendulo"))
        if inst not in INSTRUMENTOS:
            raise ValueError("Instrumento desconhecido.")
        tam = d.get("tamanho", 20)
        if isinstance(tam, bool) or not isinstance(tam, int) or not 5 <= tam <= 100:
            raise ValueError("O tamanho do bloco é de 5 a 100 tentativas.")
        with self.trava:
            if self.aberta(perfil):
                raise ValueError("Já existe um teste aberto. Termine ou feche como incompleto antes de começar outro.")
            s = {"id": "pd" + time.strftime("%Y%m%d%H%M%S") + secrets.token_hex(12), "perfil": perfil, "criado": time.strftime("%Y-%m-%dT%H:%M:%S"),
                 "grafico": {"id": g["id"], "nome": g["nome"], "forma": g["forma"], "rotulos": list(g["rotulos"])}, "instrumento": inst, "tamanho": tam, "estado": "aberta",
                 "hipotese": str(d.get("hipotese", ""))[:300], "tentativas": []}
            s["tentativas"].append(self._nova_tentativa(s, 1))
            bs = self._blocos() + [s]
            self._salvar(bs)
        return self.vista(s)

    def ver(self, perfil):
        perfil = self.perfil_ok(perfil, gravar=False)
        return None if perfil == "visitante" else self.vista(self.aberta(perfil))

    def selar(self, perfil, d):
        perfil = self.perfil_ok(perfil)
        with self.trava:
            bs = self._blocos()
            s = next((x for x in reversed(bs) if x["perfil"] == perfil and x["estado"] == "aberta"), None)
            if s is None:
                raise ValueError("Nenhum teste aberto.")
            t = next((x for x in s["tentativas"] if not x["selado"]), None)
            if t is None or isinstance(d.get("n"),bool) or d.get("n") != t["n"]:
                raise ValueError("Essa tentativa não é a atual (recarregue a tela).")
            pal = d.get("palpite")
            if isinstance(pal, bool) or not isinstance(pal, int) or not 0 <= pal < len(s["grafico"]["rotulos"]):
                raise ValueError("O palpite é a posição escolhida no gráfico.")
            conf = d.get("confianca")
            if conf is not None and (isinstance(conf, bool) or not isinstance(conf, int) or not 1 <= conf <= 5):
                raise ValueError("A confiança vai de 1 a 5.")
            tempo = d.get("tempo_s")
            t.update({"palpite": pal, "acertou": pal == t["alvo"], "confianca": conf, "selado": time.strftime("%Y-%m-%dT%H:%M:%S"),
                      "tempo_s": round(float(tempo), 1) if isinstance(tempo, (int, float)) and not isinstance(tempo, bool) and 0 <= tempo < 36000 else None})
            if t["n"] >= s["tamanho"]:
                s["estado"] = "completa"
            else:
                s["tentativas"].append(self._nova_tentativa(s, t["n"] + 1))
            self._salvar(bs)
            rev = {"n": t["n"], "alvo": t["alvo"], "alvo_nome": s["grafico"]["rotulos"][t["alvo"]], "palpite": pal, "palpite_nome": s["grafico"]["rotulos"][pal],
                   "acertou": t["acertou"], "sal": t["sal"], "impressao": t["impressao"]}
        return {"tentativa": rev, "sessao": self.vista(s)}

    def fechar(self, perfil):
        perfil = self.perfil_ok(perfil)
        with self.trava:
            bs = self._blocos()
            s = next((x for x in reversed(bs) if x["perfil"] == perfil and x["estado"] == "aberta"), None)
            if s is None:
                raise ValueError("Nenhum teste aberto.")
            s["estado"] = "incompleta"
            s["tentativas"] = [t for t in s["tentativas"] if t["selado"]]      # a tentativa sem palpite some, com o alvo (nunca é mostrada)
            self._salvar(bs)
        return self.resultado(s)

    def resultado(self, s):
        feitas = [t for t in s["tentativas"] if t["selado"]]
        n, k, p = len(feitas), sum(1 for t in feitas if t["acertou"]), 1.0 / len(s["grafico"]["rotulos"])
        pmf = E.pmf_binomial(n, p)
        frase, lo, hi, p_mais = E.leitura_do_placar(k, n, pmf)
        frase = frase.replace(f"{k}:", f"{k} de {n}:", 1)
        return {"id": s["id"], "grafico": s["grafico"], "instrumento": s["instrumento"], "instrumento_nome": INSTRUMENTOS[s["instrumento"]], "estado": s["estado"], "feitas": n,
                "tamanho": s["tamanho"], "acertos": k, "acaso": round(p, 4), "esperado": round(n * p, 2), "faixa95": [lo, hi], "p_valor": round(p_mais, 4), "frase": frase,
                "hipotese": s.get("hipotese", ""), "criado": s["criado"],
                "tentativas": [{k2: t[k2] for k2 in ("n", "alvo", "palpite", "acertou", "confianca", "tempo_s", "impressao", "sal")} for t in feitas]}

    def historico(self, perfil):
        perfil = self.perfil_ok(perfil, gravar=False)
        return [self.resultado(s) | {"tentativas": []} for s in self._blocos() if s["perfil"] == perfil and s["estado"] in ("completa", "incompleta") and
                any(t["selado"] for t in s["tentativas"])][::-1]

    def precisao(self, perfil):
        """acumulado por gráfico e instrumento, contra o acaso exato (1/N)"""
        perfil = self.perfil_ok(perfil, gravar=False)
        grupos = {}
        for s in self._blocos():
            if s["perfil"] != perfil or s["estado"] not in ("completa", "incompleta"):
                continue
            chave = (s["grafico"]["id"], s["instrumento"], len(s["grafico"]["rotulos"]))
            g = grupos.setdefault(chave, {"grafico": s["grafico"]["nome"], "grafico_id": s["grafico"]["id"], "instrumento": INSTRUMENTOS[s["instrumento"]],
                                          "posicoes": chave[2], "acaso": round(1 / chave[2], 4), "n": 0, "acertos": 0, "blocos": 0})
            g["blocos"] += 1
            for t in s["tentativas"]:
                if t["selado"]:
                    g["n"] += 1
                    g["acertos"] += 1 if t["acertou"] else 0
        out = []
        for g in grupos.values():
            if not g["n"]:
                continue
            pmf = E.pmf_binomial(g["n"], g["acaso"])
            lo, hi = E.faixa95(pmf)
            g.update({"esperado": round(g["n"] * g["acaso"], 2), "faixa95": [lo, hi], "p_valor": round(E.cauda_ao_menos(pmf, g["acertos"]), 4),
                      "leitura": ("acima da faixa de quem só chuta" if g["acertos"] > hi else "abaixo da faixa de quem só chuta" if g["acertos"] < lo else "dentro da faixa de quem só chuta (igual ao acaso)")})
            out.append(g)
        return sorted(out, key=lambda x: -x["n"])
