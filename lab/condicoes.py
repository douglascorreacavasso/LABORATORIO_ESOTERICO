# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · condições do treino (cansaço, horário, estado, formato, ordem, posição no bloco) e sugestões HONESTAS. Claude, 01/12/2026.

O doug pediu: quantas vezes fez, quanto demorou para cansar, em que formato acerta mais, em que horário, se estava cansado ou estressado.
O perigo: olhar muitos recortes e anunciar o que "deu certo". Defesas deste módulo (todas testadas com dados simulados):
- cada recorte (célula) é medido contra o acaso EXATO da sua série (m e modo nunca se misturam);
- recorte com menos de 30 jogos é só descrição ("cedo para dizer"), nunca "acima do acaso";
- o número de recortes olhados entra na correção de Benjamini–Hochberg;
- uma sugestão só aparece se o recorte passou na correção nos dados mais ANTIGOS (2/3) E se confirmou nos dados mais NOVOS (1/3);
- sem dados suficientes, a resposta é "nenhuma diferença detectável" (que é um resultado válido).
Sugestões de descanso e pausa não são previsão: são cuidado e saem sem teste."""
import datetime
import math
from statistics import NormalDist

from . import estatistica as E

MIN_CELULA = 30            # menos que isso: só descrição
MIN_TOTAL_PARA_CONFIRMAR = 90
FRACAO_DESCOBERTA = 2 / 3
MIN_CONFIRMACAO = 15
LIMITE_EXATO = 300         # até este n a soma usa convolução exata; acima, aproximação normal com correção de continuidade
DIMENSOES = ("formato", "ordem", "cansaco", "hora", "estresse", "posicao")
_CACHE_PMF = {}


def faixa_posicao(n):
    return "1 a 5" if n <= 5 else "6 a 10" if n <= 10 else "11 a 20" if n <= 20 else "21 ou mais"


def _pmf(m, n):
    k = (m, n)
    if k not in _CACHE_PMF:
        if len(_CACHE_PMF) > 400:
            _CACHE_PMF.clear()
        _CACHE_PMF[k] = E.pmf_soma(E.pmf_jogo(m), n)
    return _CACHE_PMF[k]


def p_celula(m, n, S):
    """(p de cima, p de baixo): chance de acertar S ou mais / S ou menos só chutando, em n jogos com m marcadas."""
    if n <= 0:
        return 1.0, 1.0
    if n <= LIMITE_EXATO:
        pmf = _pmf(m, n)
        return E.cauda_ao_menos(pmf, S), E.cauda_ate(pmf, S)
    mu, sd = n * E.esperado_jogo(m), math.sqrt(n * E.variancia_jogo(m))
    nd = NormalDist(mu, sd)
    return 1 - nd.cdf(S - 0.5), nd.cdf(S + 0.5)


def p_bilateral(m, n, S):
    cima, baixo = p_celula(m, n, S)
    return min(1.0, 2 * min(cima, baixo)), ("acima" if cima < baixo else "abaixo")


def _valor(linha, dim):
    if dim == "posicao":
        return None if linha.get("posicao") is None else faixa_posicao(int(linha["posicao"]))
    v = linha.get(dim)
    return None if v in (None, "", 0) else str(v)


def _celulas(linhas, m, dims=DIMENSOES):
    cel = {}
    for L in linhas:
        for d in dims:
            v = _valor(L, d)
            if v is None:
                continue
            c = cel.setdefault((d, v), {"dim": d, "valor": v, "n": 0, "acertos": 0})
            c["n"] += 1
            c["acertos"] += L["acertos"]
    for c in cel.values():
        c["esperado"] = round(c["n"] * E.esperado_jogo(m), 2)
        c["media_por_jogo"] = round(c["acertos"] / c["n"], 3)
        c["excesso_por_jogo"] = round(c["acertos"] / c["n"] - E.esperado_jogo(m), 3)
        c["p"], c["direcao"] = p_bilateral(m, c["n"], c["acertos"])
    return cel


def analisar_serie(linhas, m, nivel=0.05):
    """linhas de UMA série (mesmo m e mesmo modo), em ordem de tempo."""
    linhas = sorted(linhas, key=lambda L: (L["quando"], L.get("posicao") or 0))
    n_tot = len(linhas)
    cel = _celulas(linhas, m)
    todas = list(cel.values())
    ps = [c["p"] for c in todas]
    qs = E.p_ajustado_bh(ps) if ps else []
    for c, q in zip(todas, qs):
        c["p_ajustado"] = round(q, 4)
        c["p"] = round(c["p"], 4)
        c["descritivo"] = c["n"] < MIN_CELULA
    out = {"m": m, "n": n_tot, "esperado_por_jogo": E.esperado_jogo(m), "recortes_olhados": len(todas), "celulas": sorted(todas, key=lambda c: (c["dim"], c["valor"])),
           "sugestoes": [], "motivo_sem_sugestao": ""}
    if n_tot < MIN_TOTAL_PARA_CONFIRMAR:
        out["motivo_sem_sugestao"] = f"Só {n_tot} jogos nesta série: para separar o que é sorte do que é padrão e ainda confirmar em dados novos, são necessários pelo menos {MIN_TOTAL_PARA_CONFIRMAR}."
        return out
    corte = int(n_tot * FRACAO_DESCOBERTA)
    antigos, novos = linhas[:corte], linhas[corte:]
    ca = _celulas(antigos, m)
    ks = [k for k, c in ca.items() if c["n"] >= MIN_CELULA]
    if not ks:
        out["motivo_sem_sugestao"] = "Nenhum recorte tem 30 jogos nos dados mais antigos."
        return out
    qa = dict(zip(list(ca.keys()), E.p_ajustado_bh([c["p"] for c in ca.values()])))      # correção sobre TODOS os recortes olhados
    cn = _celulas(novos, m)
    candidatos = [k for k in ks if qa[k] <= nivel]
    for k in candidatos:
        a = ca[k]
        n_ = cn.get(k)
        if n_ is None or n_["n"] < MIN_CONFIRMACAO:
            continue
        cima, baixo = p_celula(m, n_["n"], n_["acertos"])
        mesma = (cima if a["direcao"] == "acima" else baixo)
        if mesma <= nivel:
            out["sugestoes"].append({"dim": k[0], "valor": k[1], "direcao": a["direcao"], "n_antigo": a["n"], "excesso_antigo": a["excesso_por_jogo"], "p_ajustado_antigo": round(qa[k], 4),
                                     "n_novo": n_["n"], "excesso_novo": n_["excesso_por_jogo"], "p_novo": round(mesma, 4)})
    if not out["sugestoes"]:
        out["motivo_sem_sugestao"] = ("Nenhuma diferença detectável entre os recortes depois da correção e da confirmação em dados novos. "
                                      "Isso é um resultado válido: por enquanto, nenhum formato, ordem ou condição se destaca do acaso.")
    return out


def tempo_ate_cansar(linhas):
    """tempo médio por jogo por faixa de posição no bloco (descrição). Só diz 'foi ficando mais lento' se a diferença passar de 20% com n suficiente."""
    por = {}
    for L in linhas:
        if L.get("tempo_s") is not None and L.get("posicao") is not None:
            por.setdefault(faixa_posicao(int(L["posicao"])), []).append(float(L["tempo_s"]))
    ordem = ["1 a 5", "6 a 10", "11 a 20", "21 ou mais"]
    faixas = [{"faixa": f, "n": len(por[f]), "tempo_medio_s": round(sum(por[f]) / len(por[f]), 1)} for f in ordem if f in por]
    leitura = "Poucos dados de tempo."
    if len(faixas) >= 2 and faixas[0]["n"] >= 30 and faixas[-1]["n"] >= 30:
        ini, fim = faixas[0]["tempo_medio_s"], faixas[-1]["tempo_medio_s"]
        if ini > 0 and (fim - ini) / ini > 0.2:
            leitura = "O tempo por jogo sobe ao longo do bloco: pode ser cansaço. Pausas mais cedo podem ajudar (isto é cuidado, não previsão de acerto)."
        else:
            leitura = "O tempo por jogo fica estável ao longo do bloco."
    return {"faixas": faixas, "leitura": leitura}


def treinos_por_semana(linhas):
    sem = {}
    for L in linhas:
        d = datetime.datetime.strptime(L["quando"][:10], "%Y-%m-%d").date()
        iso = d.isocalendar()
        k = f"{iso[0]}-S{iso[1]:02d}"
        s = sem.setdefault(k, {"semana": k, "jogos": 0, "blocos": set(), "minutos": 0.0})
        s["jogos"] += 1
        s["blocos"].add(L.get("bloco"))
        s["minutos"] += (L.get("tempo_s") or 0) / 60
    return [{"semana": s["semana"], "jogos": s["jogos"], "blocos": len(s["blocos"]), "minutos": round(s["minutos"], 1)} for s in sorted(sem.values(), key=lambda x: x["semana"])]


def cuidados(linhas, hoje=None, limite_min=20):
    """cuidados com a visão e o ritmo (não dependem de teste: não são previsão)."""
    hoje = (hoje or datetime.date.today()).isoformat()
    do_dia = [L for L in linhas if L["quando"][:10] == hoje]
    minutos = sum((L.get("tempo_s") or 0) for L in do_dia) / 60
    out = []
    if minutos > limite_min:
        out.append(f"Hoje já são cerca de {minutos:.0f} minutos de treino: faça uma pausa para descansar a vista.")
    if any(L.get("cansaco") in ("cansado", "exausto") for L in do_dia):
        out.append("Você declarou cansaço hoje: treinar cansado não ajuda e cansa a vista.")
    out.append("A cada 20 minutos, olhe para longe por 20 segundos. O programa não bloqueia; só avisa.")
    return out


def analisar(linhas, nivel=0.05):
    """linhas de várias séries misturadas: separa por série (modo + m) e analisa cada uma sozinha."""
    series = {}
    for L in linhas:
        series.setdefault(L["serie"], []).append(L)
    out = []
    for chave, ls in sorted(series.items()):
        m = ls[0]["m"]
        a = analisar_serie(ls, m, nivel)
        a["serie"] = chave
        out.append(a)
    return {"series": out, "semana": treinos_por_semana(linhas), "tempo": tempo_ate_cansar(linhas), "cuidados": cuidados(linhas),
            "regras": {"minimo_por_recorte": MIN_CELULA, "minimo_total_para_confirmar": MIN_TOTAL_PARA_CONFIRMAR, "nivel": nivel,
                       "correcao": "Benjamini–Hochberg sobre todos os recortes olhados; confirmação nos 1/3 mais novos"}}
