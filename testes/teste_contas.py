# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · testes do banco de contas (M4): cada técnica com exemplo conferido à mão, mapeamentos registrados, medida contra o acaso. Claude, 01/12/2026."""
import datetime
import os
import random
import sys
import tempfile
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..")))
from lab import contas as C, dados_mega, estatistica as E  # noqa: E402


class Fake:
    def __init__(self, lista):
        self.lista = lista


def historia_falsa(rnd, n=1200):
    lista, datas = [], {}
    d0 = datetime.date(2010, 1, 6)
    for i in range(1, n + 1):
        lista.append((i, sorted(rnd.sample(range(1, 61), 6))))
        datas[i] = (d0 + datetime.timedelta(days=3 * i)).isoformat()
    return Fake(lista), datas


class TesteContas(unittest.TestCase):
    def test_raiz_digital_a_mao(self):
        self.assertEqual([C.raiz_digital(x) for x in (1999, 38, 0, 9, 10, 99, 100, 12345)], [1, 2, 0, 9, 1, 9, 1, 6])

    def test_reducao_mestra_a_mao(self):
        self.assertEqual(C.reducao_mestra(29), 11)      # 2+9 = 11: para
        self.assertEqual(C.reducao_mestra(38), 11)      # 3+8 = 11: para (a raiz digital seguiria até 2)
        self.assertEqual(C.reducao_mestra(40), 4)
        self.assertEqual(C.reducao_mestra(66), 3)       # 6+6 = 12 → 3
        self.assertEqual(C.reducao_mestra(33), 33)

    def test_pitagorica_e_caldeia_a_mao(self):
        self.assertEqual(C.valor_do_texto("ANA")["soma"], 7)                 # 1 + 5 + 1
        self.assertEqual(C.valor_do_texto("José")["soma"], 13)               # J1 O6 S1 E5, acento tirado
        self.assertEqual(C.valor_do_texto("José")["reduzido"], 4)
        self.assertEqual(C.valor_do_texto("ANA", "caldeia")["soma"], 7)      # A1 N5 A1
        self.assertEqual(C.valor_do_texto("Fábio", "caldeia")["soma"], 8 + 1 + 2 + 1 + 7)   # F8 A1 B2 I1 O7
        self.assertEqual(C.valor_do_texto("ÇÃO")["letras"], 3)               # Ç→C, Ã→A
        self.assertEqual(C.valor_do_texto("a-b c 1 2")["letras"], 3)         # só letras contam
        self.assertEqual(C.PITAGORICA["I"], 9)
        self.assertEqual(C.PITAGORICA["J"], 1)
        self.assertEqual(C.PITAGORICA["Z"], 8)

    def test_cifra_propria(self):
        v = C.valor_do_texto("ab", mapa_proprio={"A": 10, "B": 20})
        self.assertEqual(v["soma"], 30)
        for ruim in ({}, {"AB": 1}, {"A": -1}, {"A": 100}, {"A": True}, {"A": "1"}, {"1": 1}, "x", None, {chr(65 + i): 1 for i in range(26)} | {"Ã": 1} | {"ZZ": 1}):
            with self.assertRaises(ValueError, msg=str(ruim)[:40]):
                C.validar_cifra_propria(ruim)

    def test_mapeamentos_registrados_e_completos(self):
        tam = {r: len(C.dezenas_mesma_raiz(r)) for r in range(1, 10)}
        self.assertEqual(tam, {1: 7, 2: 7, 3: 7, 4: 7, 5: 7, 6: 7, 7: 6, 8: 6, 9: 6})
        todas = [n for r in range(1, 10) for n in C.dezenas_mesma_raiz(r)]
        self.assertEqual(sorted(todas), list(range(1, 61)))                   # cada dezena em exatamente uma classe
        for t in range(10):
            self.assertEqual(len(C.dezenas_mesma_terminacao(t)), 6)
        self.assertEqual(C.dezenas_mesma_terminacao(0), [10, 20, 30, 40, 50, 60])
        self.assertEqual(C.dezenas_mesma_raiz(1), [1, 10, 19, 28, 37, 46, 55])
        self.assertEqual([C.dezena_unica(v)[0] for v in (1, 60, 61, 120, 0)], [1, 60, 1, 60, 60])

    def test_bases_a_mao(self):
        self.assertEqual(C.v_data(0, "2026-12-01"), 5)                         # 0+1+1+2+2+0+2+6 = 14 → 5
        self.assertEqual(C.v_dia(0, "2026-12-29"), 2)                          # 29 → 11 → 2
        self.assertEqual(C.v_mes_dia(0, "2026-12-29"), raiz := C.raiz_digital(41))
        self.assertEqual(raiz, 5)
        self.assertEqual(C.v_concurso(3089, None), 2)                          # 3+0+8+9 = 20 → 2
        self.assertEqual(C.v_semana(0, "2026-12-01"), 2)                       # terça-feira
        with self.assertRaises(ValueError):
            C.v_data(0, "2026-13-45")

    def test_banco_tem_origem_em_toda_tecnica(self):
        ts = C.tecnicas()
        self.assertGreaterEqual(len(ts), 40)
        for t in ts.values():
            for campo in ("id", "nome", "tradicao", "fonte", "licenca", "mapeamento", "entrada"):
                self.assertTrue(t[campo], (t["id"], campo))
            self.assertIn(t["mapeamento"], C.MAPEAMENTOS)

    def test_aplicar_sempre_devolve_dezenas_validas(self):
        d0 = datetime.date(2020, 1, 1)
        for tec in C.tecnicas().values():
            for c in (1, 77, 1999, 3089):
                dz = C.aplicar(tec, c, d0 + datetime.timedelta(days=c))
                self.assertTrue(dz and dz == sorted(set(dz)) and all(1 <= x <= 60 for x in dz), tec["id"])

    def test_datas_dos_concursos(self):
        pasta = tempfile.mkdtemp()
        datas, origem = C.datas_dos_concursos(pasta)
        self.assertGreaterEqual(len(datas), 3000)
        av = C.avisos_datas(datas)           # a fonte (ASTRAL) traz 2931 e 2932 com a mesma data, 23/10/2025: o Lab avisa e não corrige a fonte
        self.assertLessEqual(len(av), 1, av)
        self.assertTrue(all(a["concurso_a"] == 2931 for a in av))
        self.assertTrue(C.medir.__doc__)
        self.assertEqual(datas[1], "1996-03-11")
        res = dados_mega.Resultados(self._pasta_com_dados())
        # A cópia fornecida traz concursos 3090–3094 sem data; não inventar datas.
        faltantes = [c for c, _ in res.lista if c not in datas]
        self.assertTrue(set(faltantes).issubset(set(range(3090,3095))), faltantes)
        self.assertEqual(len(datas) + len(faltantes), len(res.lista))

    def _pasta_com_dados(self):
        p = tempfile.mkdtemp()
        dados_mega.copiar_fonte(p)
        return p

    def test_p_soma_mista_exato_e_aproximado_concordam(self):
        for por_m in ({6: 150, 7: 150}, {7: 300}, {6: 100, 7: 100, 1: 100}):
            e = E.p_soma_mista(por_m, 300, limite_exato=10 ** 6)
            a = E.p_soma_mista(por_m, 300, limite_exato=0)
            self.assertEqual(e[2], "exata")
            self.assertLess(abs(e[0] - a[0]), 0.02)
            self.assertLess(abs(e[1] - a[1]), 0.02)

    def test_sem_efeito_nenhuma_tecnica_se_destaca(self):
        rnd = random.Random(21)
        com = 0
        for _ in range(12):
            res, datas = historia_falsa(rnd, 900)
            r = C.medir(res, datas)
            self.assertEqual(r["tecnicas_medidas"], len(C.tecnicas()))
            com += r["com_diferenca"] > 0
        self.assertLessEqual(com / 12, 0.2)

    def test_com_efeito_injetado_a_tecnica_aparece(self):
        rnd = random.Random(22)
        res, datas = historia_falsa(rnd, 400)
        tid = "data+mesma_terminacao"
        tec = C.tecnicas()[tid]
        # cheat de teste: metade dos sorteios passa a conter 3 dezenas da própria técnica (um padrão de verdade)
        nova = []
        for c, d in res.lista:
            if c % 2 == 0:
                alvo = C.aplicar(tec, c, datas[c])
                d = sorted(set(rnd.sample(alvo, 3)) | set(rnd.sample([x for x in range(1, 61) if x not in alvo], 3)))
            nova.append((c, d))
        r = C.medir(Fake(nova), datas)
        linha = next(l for l in r["linhas"] if l["id"] == tid)
        self.assertEqual(linha["veredito"], "diferença detectável (a confirmar em dados novos)")
        self.assertEqual(linha["direcao"], "acima")

    def test_poucos_concursos_nunca_viram_diferenca(self):
        rnd = random.Random(23)
        res, datas = historia_falsa(rnd, 20)
        for c, d in res.lista:
            pass
        res.lista = [(c, sorted(C.aplicar(C.tecnicas()["data+mesma_terminacao"], c, datas[c])[:6])) for c, _ in res.lista]   # acerta tudo, mas só 20 concursos
        r = C.medir(res, datas, ids=["data+mesma_terminacao"])
        self.assertEqual(r["linhas"][0]["veredito"], "igual ao acaso")

    def test_calcular_nao_recomenda_nada(self):
        r = C.calcular("Maria", "2026-12-01", 3090)
        self.assertIn("Isto não indica dezena nem aposta", r["aviso"])
        self.assertEqual(r["texto"]["soma"], sum(C.PITAGORICA[c] for c in "MARIA"))
        self.assertEqual(r["data"]["raiz"], 5)
        self.assertTrue(r["tecnicas"])
        with self.assertRaises(ValueError):
            C.calcular("x", "ontem", None)


if __name__ == "__main__":
    unittest.main(verbosity=1)
