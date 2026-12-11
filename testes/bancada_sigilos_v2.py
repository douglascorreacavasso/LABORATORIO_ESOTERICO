# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · BANCADA DE 100 MIL TESTES DO MOTOR 2.0 DE SIGILOS (Claude, 07/12/2026).
Plano da seção 17 da especificação: 15 mil fusão de letras, 10 mil monogramas com várias palavras, 15 mil roda, 10 mil conexões, 15 mil quadrados,
15 mil composições avançadas, 15 mil integrações dos quatro motores e 5 mil exportação/reconstrução = 100 mil.
Critérios: matrizes 100% válidas; sequência preservada 100%; origem dos dados preservada 100%; cruzamentos acidentais no modo otimizado = 0;
elementos cortados = 0; mesma configuração = mesmo desenho 100%; traços redundantes não justificados = 0; reconstrução pelo passo a passo 100%;
atribuições religiosas inventadas = 0. O que não bater é CONTADO e mostrado, não escondido.
Uso: python -X utf8 testes/bancada_sigilos_v2.py [fração]   (fração 0.01 = 1% dos ciclos, para conferência rápida)"""
import json
import math
import os
import random
import sys
import time
import copy
import xml.etree.ElementTree as ET

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
from lab import sigilos_v2 as S  # noqa: E402
from lab import padroes_sigilos as P  # noqa: E402

FRACAO = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
PLANO = {"fusao_letras": 15000, "monogramas_varias_palavras": 10000, "roda_letras": 15000, "conexoes": 10000, "quadrados_planetarios": 15000,
         "pontos_avancados": 15000, "integracao_quatro_motores": 15000, "exportacao_reconstrucao": 5000}
PROIBIDAS = ["exu", "ogum", "iemanj", "oxum", "oxossi", "oxóssi", "xango", "xangô", "iansa", "iansã", "omulu", "obaluai", "oxala", "oxalá", "pomba gira", "pombagira",
             "preto velho", "caboclo", "erê", "orixá", "orixa", "entidade traçou", "ponto de verdade"]
PALAVRAS = [f["frase"] for f in P.FINALIDADES] + ["paz amor e luz", "eu venço o medo", "estudo matemática todo dia", "minha casa é calma", "saúde forte",
                                                  "eu falo inglês com clareza", "dinheiro chega fácil", "dormir bem", "coragem", "foco total agora"]
rng = random.Random(20261207)
LETRAS = [chr(65 + i) for i in range(26)]


def palavra_aleatoria(n=None):
    n = n or rng.randint(1, 12)
    return "".join(rng.choice("abcdefghijklmnopqrstuvwxyzáéíóúãõç") for _ in range(n))


def frase_aleatoria():
    if rng.random() < .5:
        return rng.choice(PALAVRAS)
    return " ".join(palavra_aleatoria() for _ in range(rng.randint(1, 6)))


def conceito(txt, tv=True):
    return {"texto": txt, "papel": rng.choice(["estado", "acao", "qualificador", "complemento"]), "peso": rng.choice([1.0, .8, .7, .6]),
            "letras": S.letras_do_conceito(txt, tv)}


R = {k: {"ciclos": 0, "falhas": 0, "exemplos": []} for k in PLANO}
CRIT = {"matrizes_validas": [0, 0], "sequencia_preservada": [0, 0], "origem_preservada": [0, 0], "cruzamentos_acidentais_otimizado": 0, "elementos_cortados": 0,
        "repetibilidade": [0, 0], "tracos_redundantes": 0, "reconstrucao": [0, 0], "atribuicoes_religiosas": 0}


def falha(cat, msg):
    R[cat]["falhas"] += 1
    if len(R[cat]["exemplos"]) < 8:
        R[cat]["exemplos"].append(msg[:300])


def texto_tem_proibida(*txts, frase=""):
    """procura as palavras proibidas como PALAVRA inteira (não dentro de outra) e ignora o que veio da própria frase digitada:
    só conta atribuição que o programa escreveu por conta própria. (100 mil ciclos de 07/12: 4 alarmes eram 'exu' dentro de palavra da frase.)"""
    import re as _re
    import unicodedata as _u
    norm = lambda x: "".join(c for c in _u.normalize("NFD", str(x).lower()) if _u.category(c) != "Mn")
    t = norm(" ".join(str(x) for x in txts))
    for w in _re.findall(r"[a-z]+", norm(frase)):
        t = _re.sub(r"\b" + w + r"\b", " ", t)
    return [p for p in PROIBIDAS if _re.search(r"\b" + _re.escape(norm(p)) + r"\b", t)]


def ciclo_fusao():
    txt = palavra_aleatoria(rng.randint(2, 9))
    c = conceito(txt, rng.random() < .7)
    m = S.gerar_monograma(c, True)
    tem = {t["letra"] for t in m["geometria_original"]}
    cederam = {f["letra_que_cedeu"] for f in m["fusoes"]}
    CRIT["origem_preservada"][1] += 1
    perdidas = [x for x in c["letras"] if x not in tem and x not in cederam]
    if perdidas:
        return f"{txt}: letras sem registro {perdidas}"
    CRIT["origem_preservada"][0] += 1
    # traços redundantes: rodar a fusão de novo no resultado não pode achar mais nada
    tr = [{"pts": [(x + .5, y + .5) for x, y in t["pts"]], "letra": t["letra"]} for t in m["geometria_original"]]
    _, f2 = S._fundir(tr)
    if f2:
        CRIT["tracos_redundantes"] += len(f2)
        return f"{txt}: sobrou traço redundante ({len(f2)})"
    for t in m["geometria_original"]:
        for x, y in t["pts"]:
            if abs(x) > .56 or abs(y) > .56:
                return f"{txt}: monograma fora da caixa ({x:.2f},{y:.2f})"
    return None


def ciclo_monogramas():
    fr = frase_aleatoria()
    ctx = S.interpretar(fr, None, rng.choice(["semantico", "literal", "composto"]))
    mods = {c["texto"].upper(): S.gerar_monograma(c) for c in ctx["conceitos"]}
    r1 = S.compor_motor(ctx, "letras_condensadas", mods)
    r2 = S.compor_motor(ctx, "letras_condensadas", {c["texto"].upper(): S.gerar_monograma(c) for c in ctx["conceitos"]})
    CRIT["repetibilidade"][1] += 1
    a1 = S.assinatura({"tracos": r1["tracos"]})
    if a1 != S.assinatura({"tracos": r2["tracos"]}):
        return f"{fr}: mesma configuração deu desenho diferente"
    CRIT["repetibilidade"][0] += 1
    ET.fromstring(S.svg({"tracos": r1["tracos"], "marcas": r1["marcas"], "pontos": []}))
    if len(ctx["conceitos"]) > 1 and len({t.get("modulo") for t in r1["tracos"] if t["camada"] == "secundario"}) < len({c["texto"].upper() for c in ctx["conceitos"]}):
        return f"{fr}: faltou monograma de alguma palavra"
    return None


def ciclo_roda():
    txt = palavra_aleatoria(rng.randint(1, 14))
    c = conceito(txt, rng.random() < .5)
    m = S.gerar_roda(c)
    letras = S._letras(txt)
    if c["letras"] and all(x not in "AEIOU" for x in c["letras"]) and any(x not in "AEIOU" for x in letras):
        letras = [x for x in letras if x not in "AEIOU"]
    esperado = [x for k, x in enumerate(letras) if k == 0 or letras[k - 1] != x]
    CRIT["sequencia_preservada"][1] += 1
    if m["sequencia"] != esperado:
        return f"{txt}: sequência {m['sequencia']} ≠ {esperado}"
    CRIT["sequencia_preservada"][0] += 1
    pts = m["geometria_original"][0]["pts"]
    if len(esperado) >= 2:
        for ch, (x, y) in zip(esperado, pts):
            ex, ey = S._pos_roda(ch)
            if abs(ex - x) > 1e-9 or abs(ey - y) > 1e-9:
                return f"{txt}: letra {ch} fora do lugar da roda"
    return None


def ciclo_conexoes():
    a = S.gerar_roda(conceito(palavra_aleatoria(rng.randint(2, 8))))
    b = S.gerar_monograma(conceito(palavra_aleatoria(rng.randint(2, 8))))
    ta, ma, aa, _ = S._colocar(a, rng.uniform(80, 150), rng.uniform(80, 320), rng.uniform(50, 110), rng.uniform(-3, 3))
    tb, mb, ab, _ = S._colocar(b, rng.uniform(250, 320), rng.uniform(80, 320), rng.uniform(50, 110), 0.0)
    cx = {a["id"]: S._caixa(ta), b["id"]: S._caixa(tb)}
    con = S.conectar(aa, ab, ta + tb, cx, rng.choice(["curva", "reto"]), "ligação direta")
    if not con:
        return "sem conector"
    fim = con["pts"][-1]
    if not any(abs(fim[0] - x["x"]) < 1e-6 and abs(fim[1] - x["y"]) < 1e-6 for x in ab):
        return "conector não termina numa âncora válida"
    ini = con["pts"][0]
    if not any(abs(ini[0] - x["x"]) < 1e-6 and abs(ini[1] - x["y"]) < 1e-6 for x in aa):
        return "conector não começa numa âncora válida"
    return None


def ciclo_quadrados():
    pl = rng.choice([p["id"] for p in P.PLANETAS])
    orig = copy.deepcopy(P.QUADRADOS[pl])
    cod = rng.choice(["capacidade", "reducao"])
    txt = palavra_aleatoria(rng.randint(1, 10))
    c = conceito(txt)
    m = S.gerar_quadrado(c, pl, cod)
    CRIT["matrizes_validas"][1] += 1
    v = S.validar_matrizes()[pl]
    if not v["valida"] or P.QUADRADOS[pl] != orig:
        return f"{pl}: matriz mudou ou ficou inválida"
    CRIT["matrizes_validas"][0] += 1
    n = len(orig)
    for k, ch in enumerate(c["letras"]):
        i = ord(ch) - 64
        esp = 1 + ((i - 1) % (n * n)) if cod == "capacidade" else 1 + ((i - 1) % 9)
        if m["numeros"][k] != esp:
            return f"{txt}/{pl}: número da letra {ch} errado"
    rep = {}
    for k, x in enumerate(m["numeros"]):
        rep.setdefault(x, 0)
        rep[x] += 1
    if sum(1 for x in rep.values() if x > 1) != len(m["celulas_compartilhadas"]):
        return f"{txt}/{pl}: célula repetida sem registro"
    return None


def _cfg_aleatoria():
    d = {"receita": rng.choice(list(S.RECEITAS_INT)), "molde": rng.choice(S.MOLDES), "complexidade": rng.choice(list(S.COMPLEXIDADE)),
         "contorno": rng.choice(["circulo", "onda"]), "nucleo": rng.choice(["auto", "letra", "monograma"]), "geometria": rng.choice(["intencao", "frequencia"]),
         "variacoes": rng.choice([1, 3, 5, 10]), "codificacao": rng.choice(["capacidade", "reducao"])}
    if rng.random() < .3:
        d["planeta"] = rng.choice([p["id"] for p in P.PLANETAS])
    return d


def ciclo_pontos():
    fr = frase_aleatoria()
    ctx = S.interpretar(fr, None, rng.choice(["semantico", "literal", "composto"]))
    d = _cfg_aleatoria()
    if d["receita"] == "INT-10":
        d["receita"] = "INT-01"
    cfg = S.configurar(d, ctx)
    cfg["_mods"] = S._modulos_base(ctx, cfg["planeta"], cfg["codificacao"], True)
    des = S.compor_integrado(ctx, cfg, rng.randint(0, 9))
    n = des["nota"]
    if n["pontos_fora"]:
        CRIT["elementos_cortados"] += 1
        return f"{fr} {d}: {n['pontos_fora']} ponto(s) fora do contorno"
    ET.fromstring(S.svg(des))
    proib = texto_tem_proibida(des["receita_txt"], frase=fr)
    if proib:
        CRIT["atribuicoes_religiosas"] += 1
        return f"palavra proibida no texto: {proib}"
    return None


def ciclo_integracao():
    fr = frase_aleatoria()
    d = _cfg_aleatoria()
    d["frase"] = fr
    d["tam"] = 200
    if rng.random() < .5:
        d["intencao"] = rng.choice(list(S.PERFIS))
    r = S.gerar_conjunto(d)
    c4 = r["colunas"]["composicao_integrada"]
    if c4["nota"]["intersecoes"]:
        CRIT["cruzamentos_acidentais_otimizado"] += 1
        return f"{fr} {d['receita']}: {c4['nota']['intersecoes']} cruzamento(s) acidental(is) no escolhido"
    if c4["nota"]["R"] != 1.0:
        return f"{fr}: candidato escolhido não se repetiu"
    for k in ("letras_condensadas", "roda_de_letras", "quadrado_planetario", "composicao_integrada"):
        ET.fromstring(r["colunas"][k]["svg"])
    proib = texto_tem_proibida(json.dumps(r["colunas"], ensure_ascii=False), r["interpretacao"]["estrutura"], frase=fr)
    if proib:
        CRIT["atribuicoes_religiosas"] += 1
        return f"palavra proibida: {proib}"
    return None


def ciclo_exportacao():
    fr = frase_aleatoria()
    d = _cfg_aleatoria()
    d["frase"] = fr
    d["variacoes"] = 1
    d["tam"] = 160
    r1 = S.gerar_conjunto(d)
    js = json.dumps({"config": r1["config"], "interpretacao": r1["interpretacao"], "modulos": r1["modulos"]}, ensure_ascii=False)
    back = json.loads(js)
    d2 = dict(back["config"], frase=back["interpretacao"]["frase"], modo=back["interpretacao"]["modo"], tam=160)
    d2["intencao"] = back["interpretacao"]["intencao"] if back["interpretacao"]["intencao"] in S.PERFIS else None
    d2.pop("lados", None)
    if d.get("intencao") is None and d2["intencao"] is not None:
        d2["intencao"] = d.get("intencao")
    r2 = S.gerar_conjunto(d2)
    CRIT["reconstrucao"][1] += 1
    a = [r1["colunas"][k]["assinatura"] for k in ("letras_condensadas", "roda_de_letras", "quadrado_planetario", "composicao_integrada")]
    b = [r2["colunas"][k]["assinatura"] for k in ("letras_condensadas", "roda_de_letras", "quadrado_planetario", "composicao_integrada")]
    if a != b:
        return f"{fr}: refazer pela receita exportada deu outro desenho"
    CRIT["reconstrucao"][0] += 1
    return None


FUNCS = {"fusao_letras": ciclo_fusao, "monogramas_varias_palavras": ciclo_monogramas, "roda_letras": ciclo_roda, "conexoes": ciclo_conexoes,
         "quadrados_planetarios": ciclo_quadrados, "pontos_avancados": ciclo_pontos, "integracao_quatro_motores": ciclo_integracao, "exportacao_reconstrucao": ciclo_exportacao}


def main():
    t0 = time.time()
    saida = os.path.join(AQUI, "resultado_bancada_sigilos_v2.json")
    for cat, n in PLANO.items():
        n = max(1, int(n * FRACAO))
        tc = time.time()
        for i in range(n):
            try:
                msg = FUNCS[cat]()
            except Exception as e:  # erro de execução também é falha contada
                msg = f"erro: {type(e).__name__}: {e}"
            R[cat]["ciclos"] += 1
            if msg:
                falha(cat, msg)
        R[cat]["segundos"] = round(time.time() - tc, 1)
        print(f"{cat}: {R[cat]['ciclos']} ciclos, {R[cat]['falhas']} falhas, {R[cat]['segundos']} s", flush=True)
        json.dump({"parcial": True, "categorias": R, "criterios": CRIT}, open(saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    tot = sum(r["ciclos"] for r in R.values())
    fal = sum(r["falhas"] for r in R.values())
    pct = lambda a: round(100 * a[0] / a[1], 3) if a[1] else None
    crit = {"matrizes_validas_pct": pct(CRIT["matrizes_validas"]), "sequencia_preservada_pct": pct(CRIT["sequencia_preservada"]),
            "origem_preservada_pct": pct(CRIT["origem_preservada"]), "cruzamentos_acidentais_no_otimizado": CRIT["cruzamentos_acidentais_otimizado"],
            "elementos_cortados": CRIT["elementos_cortados"], "repetibilidade_pct": pct(CRIT["repetibilidade"]), "tracos_redundantes": CRIT["tracos_redundantes"],
            "reconstrucao_pct": pct(CRIT["reconstrucao"]), "atribuicoes_religiosas_inventadas": CRIT["atribuicoes_religiosas"]}
    res = {"quando": time.strftime("%Y-%m-%d %H:%M"), "fracao": FRACAO, "total_ciclos": tot, "total_falhas": fal, "minutos": round((time.time() - t0) / 60, 1),
           "categorias": R, "criterios": crit}
    json.dump(res, open(saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({"total_ciclos": tot, "total_falhas": fal, "criterios": crit}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
