# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · testes das condições e sugestões honestas (M3). Claude, 01/12/2026.
Critério do plano: em dados simulados SEM efeito, nenhuma sugestão (na taxa de erro prometida); em dados com efeito injetado, a sugestão aparece."""
import datetime
import os
import random
import sys
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..")))
from lab import condicoes as C, estatistica as E, formatos as F  # noqa: E402

FORMATOS = list(F.FORMATOS)[:14]
ORDENS = list(F.ORDENS)
CANSACOS = ["descansado", "normal", "cansado", "exausto"]
HORAS = ["madrugada", "manha", "tarde", "noite"]


def simular(rnd, n_jogos, m=10, efeito=None, dias=40):
    """jogos de chute puro (acertos sorteados da hipergeométrica exata). efeito = {"formato": "hexagonal", "extra": 0.4}: nesse formato o jogador acerta +extra por jogo."""
    pmf = E.pmf_jogo(m)
    base = datetime.datetime(2026, 10, 1, 8, 0, 0)
    linhas = []
    for i in range(n_jogos):
        L = {"serie": f"dezenas|sistema|m{m}", "m": m, "formato": rnd.choice(FORMATOS), "ordem": rnd.choice(ORDENS), "cansaco": rnd.choice(CANSACOS), "hora": rnd.choice(HORAS),
             "estresse": rnd.randint(0, 5), "posicao": i % 20 + 1, "tempo_s": rnd.uniform(3, 9), "bloco": f"b{i // 20}",
             "quando": (base + datetime.timedelta(days=i * dias / n_jogos, minutes=i)).strftime("%Y-%m-%d %H:%M:%S")}
        a = rnd.choices(range(7), weights=pmf)[0]
        if efeito and L["formato"] == efeito["formato"] and rnd.random() < efeito["extra"]:
            a = min(6, a + 1)
        L["acertos"] = a
        linhas.append(L)
    return linhas


class TesteCondicoes(unittest.TestCase):
    def test_sem_efeito_quase_nunca_sugere(self):
        rnd = random.Random(1)
        reps, com_sugestao = 150, 0
        for _ in range(reps):
            r = C.analisar(simular(rnd, 600))
            com_sugestao += bool(r["series"][0]["sugestoes"])
        self.assertLessEqual(com_sugestao / reps, 0.08, f"{com_sugestao} de {reps} conjuntos sem efeito geraram sugestão")

    def test_com_efeito_injetado_a_sugestao_aparece(self):
        rnd = random.Random(2)
        reps, achou = 80, 0
        for _ in range(reps):
            ef = {"formato": "hexagonal", "extra": 0.5}
            r = C.analisar(simular(rnd, 3000, efeito=ef))
            achou += any(s["dim"] == "formato" and s["valor"] == "hexagonal" and s["direcao"] == "acima" for s in r["series"][0]["sugestoes"])
        self.assertGreaterEqual(achou / reps, 0.80, f"só {achou} de {reps}")

    def test_poucos_dados_nada_de_sugestao(self):
        rnd = random.Random(3)
        r = C.analisar(simular(rnd, 60, efeito={"formato": "hexagonal", "extra": 1.0}))
        self.assertEqual(r["series"][0]["sugestoes"], [])
        self.assertIn("pelo menos", r["series"][0]["motivo_sem_sugestao"])

    def test_recorte_pequeno_e_so_descritivo(self):
        rnd = random.Random(4)
        r = C.analisar(simular(rnd, 400))
        for c in r["series"][0]["celulas"]:
            self.assertEqual(c["descritivo"], c["n"] < C.MIN_CELULA)
        # forja uma célula pequena com acertos altíssimos: não pode ser sugestão
        L = simular(rnd, 200)
        for x in L[:10]:
            x["ordem"], x["acertos"] = "espelho", 6
        r = C.analisar(L)
        self.assertFalse(any(s["valor"] == "espelho" for s in r["series"][0]["sugestoes"]))

    def test_series_nunca_se_misturam(self):
        rnd = random.Random(5)
        a = simular(rnd, 200, m=10)
        b = simular(rnd, 200, m=6)
        for x in b:
            x["serie"] = "dezenas|sistema|m6"
        r = C.analisar(a + b)
        self.assertEqual(sorted(s["serie"] for s in r["series"]), ["dezenas|sistema|m10", "dezenas|sistema|m6"])
        for s in r["series"]:
            self.assertEqual(s["n"], 200)

    def test_p_e_p_ajustado_validos(self):
        rnd = random.Random(6)
        r = C.analisar(simular(rnd, 500))
        for c in r["series"][0]["celulas"]:
            self.assertTrue(0 <= c["p"] <= 1 and 0 <= c["p_ajustado"] <= 1)
            self.assertGreaterEqual(c["p_ajustado"] + 1e-9, c["p"])

    def test_p_celula_exato_e_aproximado_concordam(self):
        # em n=300 (exato) e n=301 (normal) o p varia pouco
        m = 10
        for S in (280, 300, 320):
            e = C.p_celula(m, 300, S)
            self.assertAlmostEqual(sum(E.pmf_soma(E.pmf_jogo(m), 300)[S:]), e[0], places=9)
        a, b = C.p_celula(m, 301, 320), C.p_celula(m, 300, 320)
        self.assertLess(abs(a[0] - b[0]), 0.03)

    def test_tempo_e_semana_e_cuidados(self):
        rnd = random.Random(7)
        L = simular(rnd, 200)
        for x in L:
            x["tempo_s"] = 4.0 if x["posicao"] <= 5 else 9.0
        t = C.tempo_ate_cansar(L)
        self.assertIn("sobe", t["leitura"])
        for x in L:
            x["tempo_s"] = 5.0
        self.assertIn("estável", C.tempo_ate_cansar(L)["leitura"])
        sem = C.treinos_por_semana(L)
        self.assertEqual(sum(s["jogos"] for s in sem), 200)
        hoje = datetime.date(2026, 10, 2)
        for x in L:
            x["quando"] = "2026-10-02 10:00:00"
            x["tempo_s"] = 10.0
        self.assertTrue(any("pausa" in c for c in C.cuidados(L, hoje)))

    def test_posicao_nula_dos_chutes_nao_quebra(self):
        rnd = random.Random(8)
        L = simular(rnd, 150)
        for x in L:
            x["posicao"], x["tempo_s"] = None, None
        r = C.analisar(L)
        self.assertTrue(all(c["dim"] != "posicao" for c in r["series"][0]["celulas"]))


if __name__ == "__main__":
    unittest.main(verbosity=1)
