# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · bancada de HONESTIDADE (defesa estatística), com milhares de cenários simulados. Claude, 01/12/2026.
Pergunta: se a pessoa só CHUTA, o programa vai dizer "acima do acaso"? E se houver um ganho de verdade, ele enxerga?
Cada cenário usa sorteios reais de 6 em 60 e marcações reais de m em 60 (random.sample), não atalho de fórmula, salvo onde está dito.
Resultado em JSON ao lado. Dado simulado é origem 'simulacao_propria': nunca vira treino do doug.
Rodar:  .venv\\Scripts\\python.exe -I testes\\bancada_honestidade.py [--rapido]"""
import json
import os
import random
import sys
import tempfile
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..")))
os.environ.setdefault("LAB_TARO_DADOS", os.path.join(tempfile.gettempdir(), "lab_sem_taro"))
from lab import dados_mega, estatistica as E, treino_lab as TL  # noqa: E402

RAPIDO = "--rapido" in sys.argv
MILHAO = "--milhao" in sys.argv        # versão grande: 1 milhão de blocos de chute puro e dezenas de milhares dos demais cenários baratos
RES = {"gerado_em": time.strftime("%Y-%m-%d %H:%M:%S"), "origem_dos_dados": "simulacao_propria", "cenarios": {}}
DEZ = list(range(1, 61))


def jogo(rnd, m):
    """um jogo de chute puro: o sistema sorteia 6, o jogador marca m. Devolve os acertos."""
    return len(set(rnd.sample(DEZ, 6)) & set(rnd.sample(DEZ, m)))


def cenario(nome, fn):
    t = time.time()
    r = fn()
    r["segundos"] = round(time.time() - t, 1)
    RES["cenarios"][nome] = r
    print(f"[{nome}] {json.dumps(r, ensure_ascii=False)}", flush=True)
    return r


# 1) blocos de chute puro: quantos o programa chamaria de "acima do acaso"? (≤ 2,5% por cauda; ≤ 5% nos dois lados)
def chute_puro():
    n_blocos = 1_000_000 if MILHAO else 2000 if RAPIDO else 10000
    jogos, m = 20, 10
    pmf = E.pmf_soma(E.pmf_jogo(m), jogos)
    lo, hi = E.faixa95(pmf)
    rnd = random.Random(20261201)
    acima = abaixo = p05 = 0
    soma = 0
    for _ in range(n_blocos):
        S = sum(jogo(rnd, m) for _ in range(jogos))
        soma += S
        acima += S > hi
        abaixo += S < lo
        p05 += E.cauda_ao_menos(pmf, S) <= 0.05
    return {"blocos": n_blocos, "jogos_por_bloco": jogos, "m": m, "faixa95": [lo, hi], "media_de_acertos": round(soma / n_blocos, 3), "esperado": jogos * 1.0,
            "fracao_acima_da_faixa": round(acima / n_blocos, 4), "fracao_abaixo_da_faixa": round(abaixo / n_blocos, 4), "fracao_p_ate_5pct": round(p05 / n_blocos, 4),
            "criterio": "fracao_acima_da_faixa <= 0,05", "passou": acima / n_blocos <= 0.05}


# 2) o perigo dos recortes: 14 formatos olhados, cada um com 30 jogos de chute puro. Sem correção × com Benjamini–Hochberg
def recortes():
    sessoes = 100_000 if MILHAO else 1500 if RAPIDO else 6000
    n_recortes, jogos, m = 14, 30, 10
    pmf = E.pmf_soma(E.pmf_jogo(m), jogos)
    rnd = random.Random(7)
    sem = com = 0
    for _ in range(sessoes):
        ps = [E.cauda_ao_menos(pmf, sum(jogo(rnd, m) for _ in range(jogos))) for _ in range(n_recortes)]
        sem += any(p <= 0.05 for p in ps)
        com += any(E.benjamini_hochberg(ps, 0.05))
    return {"sessoes": sessoes, "recortes_por_sessao": n_recortes, "jogos_por_recorte": jogos,
            "achou_algo_especial_sem_correcao": round(sem / sessoes, 4), "achou_algo_especial_com_BH": round(com / sessoes, 4),
            "teoria_sem_correcao_se_continuo": round(E.prob_algum_falso(n_recortes), 4),
            "criterio": "com BH <= 0,05; sem correção deve mostrar o perigo (bem acima de 0,05)", "passou": com / sessoes <= 0.05 and sem / sessoes > 0.2}


# 3) efeito injetado: +0,3 acerto por jogo, 100 jogos. O programa enxerga?
def efeito_injetado():
    reps = 100_000 if MILHAO else 300 if RAPIDO else 1000
    jogos, m, q = 100, 10, 0.3
    pmf = E.pmf_soma(E.pmf_jogo(m), jogos)
    lo, hi = E.faixa95(pmf)
    rnd = random.Random(99)
    flag = 0
    total_hits = 0
    for _ in range(reps):
        S = 0
        for _ in range(jogos):
            alvo = set(rnd.sample(DEZ, 6))
            marc = rnd.sample(DEZ, m)
            if rnd.random() < q:                       # "visão" injetada: troca uma marca errada por uma dezena do alvo que ainda não estava marcada
                faltam = [x for x in alvo if x not in marc]
                erradas = [i for i, x in enumerate(marc) if x not in alvo]
                if faltam and erradas:
                    marc[rnd.choice(erradas)] = rnd.choice(faltam)
            S += len(set(marc) & alvo)
        total_hits += S
        flag += S > hi
    media = total_hits / reps / jogos
    return {"repeticoes": reps, "jogos": jogos, "m": m, "efeito_medido_por_jogo": round(media - 1.0, 3), "faixa95": [lo, hi],
            "detectado": round(flag / reps, 4), "criterio": "detectado >= 0,80", "passou": flag / reps >= 0.80}


# 4) ataque: parar assim que "melhorar" (espiar a cada jogo). O programa trava n no contrato; sem isso, o erro dispara
def espiar_e_parar():
    reps = 20_000 if MILHAO else 400 if RAPIDO else 1500
    maxj, m, minimo = 200, 10, 30
    # tabela de limites (cauda 5%) por n, para olhar a cada jogo
    pmfs = {}
    rnd = random.Random(5)
    espiou = fixo = 0
    for _ in range(reps):
        S = 0
        achou = False
        for n in range(1, maxj + 1):
            S += jogo(rnd, m)
            if n >= minimo:
                if n not in pmfs:
                    pmfs[n] = E.pmf_soma(E.pmf_jogo(m), n)
                if not achou and E.cauda_ao_menos(pmfs[n], S) <= 0.05:
                    achou = True
        espiou += achou
        fixo += E.cauda_ao_menos(pmfs[maxj], S) <= 0.05
    return {"repeticoes": reps, "ate_jogos": maxj, "olhando_a_cada_jogo_e_parando_quando_p_ate_5pct": round(espiou / reps, 4),
            "n_fixo_no_contrato": round(fixo / reps, 4),
            "leitura": "espiar e parar infla o falso positivo; por isso o n do bloco é fixado antes e blocos incompletos continuam contando",
            "passou": fixo / reps <= 0.06 and espiou / reps > 0.10}


# 5) o motor de verdade: 300 blocos de chute puro passando por Lab.iniciar/selar/fechar (arquivo, impressão, conta)
def motor_real():
    n_blocos = 60 if RAPIDO else 300
    pasta = tempfile.mkdtemp(prefix="lab_h_")
    dados_mega.copiar_fonte(pasta)
    lab = TL.Lab(pasta, dados_mega.Resultados(pasta))
    rnd = random.Random(3)
    acima = 0
    for i in range(n_blocos):
        lab.iniciar("doug", {"modo": "sistema" if i % 2 == 0 else "passado", "m": 10, "tamanho": 20, "cansaco": "normal"})
        for n in range(1, 21):
            lab.selar("doug", {"n": n, "palpite": rnd.sample(DEZ, 10), "confianca": 3, "tempo_s": 1, "formato": "grade", "ordem": "natural"})
        r = lab.fechar("doug", "normal")
        acima += r["acertos"] > r["faixa95"][1]
        if i % 50 == 49:                                # o arquivo cresce; mantém só o essencial na bancada
            pass
    s = lab.precisao("doug")
    return {"blocos": n_blocos, "jogos": sum(x["n"] for x in s), "acima_da_faixa": acima, "fracao": round(acima / n_blocos, 4),
            "series": [{"serie": x["serie"], "n": x["n"], "media_por_jogo": x["media_por_jogo"], "leitura": x["leitura"]} for x in s],
            "passou": acima / n_blocos <= 0.07}


# 6) condições e sugestões (M3): em dados sem efeito quase nunca sugere; com efeito injetado, sugere
def condicoes_sugestoes():
    from lab import condicoes as C
    sys.path.insert(0, AQUI)
    from teste_condicoes import simular
    reps_sem, reps_com = (200, 80) if RAPIDO else (1000, 300)
    rnd = random.Random(61)
    sem = sum(bool(C.analisar(simular(rnd, 600))["series"][0]["sugestoes"]) for _ in range(reps_sem))
    achou = falso_alem = 0
    for _ in range(reps_com):
        r = C.analisar(simular(rnd, 3000, efeito={"formato": "hexagonal", "extra": 0.5}))["series"][0]["sugestoes"]
        achou += any(x["dim"] == "formato" and x["valor"] == "hexagonal" and x["direcao"] == "acima" for x in r)
        falso_alem += any(not (x["dim"] == "formato" and x["valor"] == "hexagonal") for x in r)
    return {"conjuntos_sem_efeito": reps_sem, "com_sugestao_sem_efeito": round(sem / reps_sem, 4), "conjuntos_com_efeito": reps_com, "efeito_injetado": "formato hexagonal, +0,5 por jogo em metade dos jogos, 3000 jogos",
            "achou_o_formato_certo": round(achou / reps_com, 4), "sugeriu_outro_recorte_alem": round(falso_alem / reps_com, 4),
            "criterio": "sem efeito <= 0,08; com efeito >= 0,80", "passou": sem / reps_sem <= 0.08 and achou / reps_com >= 0.8, "sessoes": reps_sem + reps_com}


if __name__ == "__main__":
    SO = next((a.split("=")[1] for a in sys.argv if a.startswith("--so=")), None)
    if MILHAO:
        for nome, fn in (("1_chute_puro", chute_puro), ("2_recortes_BH", recortes), ("3_efeito_injetado", efeito_injetado), ("4_espiar_e_parar", espiar_e_parar)):
            cenario(nome, fn)
        RES["tudo_passou"] = all(c["passou"] for c in RES["cenarios"].values())
        RES["total_de_cenarios_simulados"] = sum(c.get("blocos", c.get("sessoes", c.get("repeticoes", 0))) for c in RES["cenarios"].values())
        with open(os.path.join(AQUI, "resultado_bancada_milhao.json"), "w", encoding="utf-8") as f:
            json.dump(RES, f, ensure_ascii=False, indent=1)
        print("TUDO PASSOU" if RES["tudo_passou"] else "HÁ FALHAS", "| cenários:", RES["total_de_cenarios_simulados"])
        sys.exit(0 if RES["tudo_passou"] else 1)
    if SO == "6":
        cenario("6_condicoes_sugestoes", condicoes_sugestoes)
        sys.exit(0)
    cenario("1_chute_puro", chute_puro)
    cenario("2_recortes_BH", recortes)
    cenario("3_efeito_injetado", efeito_injetado)
    cenario("4_espiar_e_parar", espiar_e_parar)
    cenario("5_motor_real", motor_real)
    cenario("6_condicoes_sugestoes", condicoes_sugestoes)
    RES["tudo_passou"] = all(c["passou"] for c in RES["cenarios"].values())
    total = sum(c.get("blocos", c.get("sessoes", c.get("repeticoes", 0))) for c in RES["cenarios"].values())
    RES["total_de_cenarios_simulados"] = total
    saida = os.path.join(AQUI, "resultado_bancada_honestidade.json")
    with open(saida, "w", encoding="utf-8") as f:
        json.dump(RES, f, ensure_ascii=False, indent=1)
    print("TUDO PASSOU" if RES["tudo_passou"] else "HÁ FALHAS", "| cenários:", total, "|", saida)
    sys.exit(0 if RES["tudo_passou"] else 1)
