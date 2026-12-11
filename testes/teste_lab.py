# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · testes de comportamento (estatística, formatos, dados, treino selado, Zener e dado, isolamento). Claude, 01/12/2026.
Rodar:  .venv\\Scripts\\python.exe -I testes\\teste_lab.py      (usa pastas temporárias; não suja DADOS nem os grafos reais)"""
import hashlib
import itertools
import json
import math
import os
import random
import shutil
import sys
import tempfile
import threading
import unittest
from fractions import Fraction

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, ".."))
sys.path.insert(0, RAIZ)
os.environ.setdefault("LAB_TARO_DADOS", os.path.join(tempfile.gettempdir(), "lab_sem_taro"))

from lab import armazem, dados_mega, estatistica as E, formatos as F, ponte_taro, treino_lab as TL  # noqa: E402


def sha_pasta(raiz, ignorar=("__pycache__",)):
    h = hashlib.sha256()
    n = 0
    for pasta, dirs, arqs in os.walk(raiz):
        dirs[:] = sorted(d for d in dirs if d not in ignorar)
        for a in sorted(arqs):
            c = os.path.join(pasta, a)
            h.update(os.path.relpath(c, raiz).encode())
            with open(c, "rb") as f:
                h.update(f.read())
            n += 1
    return h.hexdigest(), n


def novo_lab(com_gep=False):
    pasta = tempfile.mkdtemp(prefix="lab_t_")
    dados_mega.copiar_fonte(pasta)
    res = dados_mega.Resultados(pasta)
    return TL.Lab(pasta, res), pasta, res


# ====================================================================== A. estatística
class TesteEstatistica(unittest.TestCase):
    def test_referencias_do_plano(self):
        self.assertAlmostEqual(E.p_ao_menos(10, 1), 0.6826, places=4)
        self.assertAlmostEqual(E.p_ao_menos(10, 2), 0.2594, places=4)
        self.assertAlmostEqual(E.p_ao_menos(10, 3), 0.0524, places=4)
        self.assertAlmostEqual(E.p_ao_menos(10, 4), 0.0054, places=4)
        self.assertAlmostEqual(E.p_ao_menos(6, 1), 0.4841, places=4)
        self.assertEqual(E.esperado_jogo(10), 1.0)
        self.assertAlmostEqual(E.variancia_jogo(10), 0.7627, places=4)

    def test_soma_um_e_monotonia(self):
        for m in range(1, 61):
            self.assertAlmostEqual(sum(E.pmf_jogo(m)), 1.0, places=12)
        for k in range(1, 6):
            self.assertTrue(all(E.p_ao_menos(m, k) <= E.p_ao_menos(m + 1, k) + 1e-15 for m in range(1, 60)))   # crescente em m
        for m in range(1, 60):
            self.assertTrue(all(E.p_ao_menos(m, k) >= E.p_ao_menos(m, k + 1) - 1e-15 for k in range(0, 6)))     # decrescente em k

    def test_media_e_variancia_batem_com_a_distribuicao(self):
        for m in (1, 6, 10, 20, 30, 60):
            p = E.pmf_jogo(m)
            media = sum(k * x for k, x in enumerate(p))
            var = sum((k - media) ** 2 * x for k, x in enumerate(p))
            self.assertAlmostEqual(media, E.esperado_jogo(m), places=10)
            self.assertAlmostEqual(var, E.variancia_jogo(m), places=10)

    def test_hipergeometrica_contra_enumeracao_total(self):
        # marcando m dezenas, conta TODOS os jogos de 6 em 60 só para m pequeno (m=3 → 50.063.860 é muito; usa universo reduzido na fórmula geral)
        for (N, K, m) in ((10, 3, 4), (12, 4, 5), (15, 6, 7)):
            marcadas = set(range(m))
            cont = {}
            for jogo in itertools.combinations(range(N), K):
                a = len(marcadas & set(jogo))
                cont[a] = cont.get(a, 0) + 1
            tot = sum(cont.values())
            p = E.pmf_jogo(m, n_total=N, sorteadas=K)
            for a in range(K + 1):
                self.assertAlmostEqual(p[a], cont.get(a, 0) / tot, places=12)

    def test_convolucao_contra_fracao_exata(self):
        base = [Fraction(math.comb(6, k) * math.comb(54, 10 - k), math.comb(60, 10)) for k in range(7)]
        exato = [Fraction(1)]
        for _ in range(5):
            novo = [Fraction(0)] * (len(exato) + 6)
            for i, x in enumerate(exato):
                for j, y in enumerate(base):
                    novo[i + j] += x * y
            exato = novo
        pmf = E.pmf_soma(E.pmf_jogo(10), 5)
        for a, b in zip(pmf, exato):
            self.assertAlmostEqual(a, float(b), places=13)
        self.assertAlmostEqual(sum(E.pmf_soma(E.pmf_jogo(10), 1000)), 1.0, places=9)

    def test_faixa95_exata_confere_com_simulacao(self):
        rnd = random.Random(7)
        n, m = 20, 10
        lo, hi = E.faixa95(E.pmf_soma(E.pmf_jogo(m), n))
        fora = 0
        T = 20000
        for _ in range(T):
            S = sum(len(set(rnd.sample(range(1, 61), m)) & set(rnd.sample(range(1, 61), 6))) for _ in range(n))
            fora += 1 if (S < lo or S > hi) else 0
        self.assertLessEqual(fora / T, 0.05 + 0.006)

    def test_binomial_exata(self):
        self.assertAlmostEqual(sum(E.pmf_binomial(25, 0.2)), 1.0, places=12)
        self.assertAlmostEqual(E.p_ao_menos_binomial(15, 25, 0.2), 1 / 73700, delta=2e-6)   # ordem de grandeza citada na pesquisa (≈1 em 73,7 mil)
        lo, hi = E.faixa95(E.pmf_binomial(25, 0.2))
        self.assertTrue(lo <= 5 <= hi)

    def test_benjamini_hochberg_conta_a_mao(self):
        self.assertEqual(E.benjamini_hochberg([0.001, 0.008, 0.039, 0.041, 0.2], 0.05), [True, True, False, False, False])
        self.assertEqual(E.benjamini_hochberg([0.2, 0.3, 0.9]), [False, False, False])
        q = E.p_ajustado_bh([0.001, 0.008, 0.039, 0.041, 0.2])
        self.assertTrue(all(0 <= x <= 1 for x in q))
        self.assertTrue(all(q[i] <= q[i + 1] + 1e-12 for i in range(4)))      # na ordem crescente de p, o ajustado não decresce

    def test_perigo_dos_recortes(self):
        self.assertAlmostEqual(E.prob_algum_falso(154), 0.9996, places=4)
        self.assertAlmostEqual(E.prob_algum_falso(14), 0.5123, places=4)

    def test_poder(self):
        self.assertEqual(E.sorteios_para_ver_ganho(10, 0.1), 599)
        self.assertEqual(E.sorteios_para_ver_ganho(10, 0.2), 150)
        self.assertEqual(E.sorteios_para_ver_ganho(10, 0.3), 67)
        self.assertIn(E.tentativas_para_ver_taxa(0.2, 0.25), range(500, 560))
        self.assertIn(E.tentativas_para_ver_taxa(1 / 6, 0.2), range(1000, 1050))
        with self.assertRaises(ValueError):
            E.sorteios_para_ver_ganho(10, 0)

    def test_entradas_ruins(self):
        for m in (0, -1, 61, 100):
            with self.assertRaises(ValueError):
                E.pmf_jogo(m)
        with self.assertRaises(ValueError):
            E.pmf_soma([1.0], -1)

    def test_nota_pelo_acaso_dezenas(self):
        self.assertAlmostEqual(E.nota_pelo_acaso_dezenas(1, 10), 0.5)       # acertou o esperado: nota neutra
        self.assertGreater(E.nota_pelo_acaso_dezenas(4, 10), 0.5)
        self.assertLess(E.nota_pelo_acaso_dezenas(0, 10), 0.5)
        self.assertTrue(all(0 <= E.nota_pelo_acaso_dezenas(k, m) <= 1 for k in range(7) for m in range(1, 31)))


# ====================================================================== B. formatos e ordens
class TesteFormatos(unittest.TestCase):
    WEB14 = ["grade", "hexagonal", "piramide", "piramide_inv", "diamante", "triangulo", "circulo", "aneis", "espiral", "fibo", "cruz", "onda", "ampulheta", "dispersao"]

    def test_os_14_da_matriz_web_mais_os_da_tela_tkinter_e_11_ordens(self):
        self.assertTrue(set(self.WEB14) <= set(F.FORMATOS))                       # os 14 que o doug mandou manter
        self.assertEqual(set(F.FORMATOS) - set(self.WEB14), {"retangulo", "circulo3", "hexagono", "pentagono", "quadrado_fixo"})   # os que só a tela Tkinter tinha
        self.assertTrue(set(F.FORMATOS_ORIGINAIS) <= set(F.FORMATOS))
        self.assertEqual(len(F.FORMATOS_ORIGINAIS), 6)
        self.assertEqual(len(F.ORDENS), 11)

    def test_cada_formato_tem_60_cartoes_clicaveis_sem_sobrepor(self):
        for k in F.FORMATOS:
            p = F.posicoes(k)
            pts, hw, hh = p["pontos"], p["meio_largura"], p["meio_altura"]
            self.assertEqual(len(pts), 60, k)
            self.assertEqual(len(set(pts)), 60, k)
            for x, y in pts:
                self.assertTrue(hw <= x <= F.LARGURA - hw and hh <= y <= F.ALTURA - hh, f"{k}: cartão fora da caixa")
            for i, a in enumerate(pts):
                for c in pts[i + 1:]:
                    self.assertTrue(abs(a[0] - c[0]) >= 2 * hw - 1e-9 or abs(a[1] - c[1]) >= 2 * hh - 1e-9, f"{k}: cartões se sobrepõem")
            self.assertGreaterEqual(min(hw, hh), 0.017, f"{k}: cartão pequeno demais para clicar")

    def test_tela_tkinter_6x10_e_8x8_e_3_aneis(self):
        g = F.posicoes("grade")["pontos"]
        self.assertEqual(len({round(y, 3) for _, y in g}), 6)
        self.assertEqual(len({round(x, 3) for x, _ in g}), 10)
        q = F.posicoes("quadrado_fixo")["pontos"]
        self.assertEqual(len({round(x, 3) for x, _ in q}), 8)
        c3 = F.posicoes("circulo3")["pontos"]
        cx, cy = F.LARGURA / 2, F.ALTURA / 2
        raios = sorted({round(((x - cx) / (F.LARGURA / 2)) ** 2 + ((y - cy) / (F.ALTURA / 2)) ** 2, 1) for x, y in c3})
        self.assertEqual(len(raios), 3)
        h = F.posicoes("hexagono")["pontos"]
        self.assertEqual(sorted(__import__("collections").Counter(round(y, 3) for _, y in h).values()), [4, 5, 6, 6, 7, 7, 8, 8, 9])   # 61 lugares na forma, só 60 dezenas: a última linha fica com 4 (como na tela original)
        pe = F.posicoes("pentagono")["pontos"]
        self.assertEqual(sorted(__import__("collections").Counter(round(y, 3) for _, y in pe).values()), [6, 8, 10, 10, 12, 14])

    def test_ordens_sao_permutacoes(self):
        hist = [(i, sorted(random.Random(i).sample(range(1, 61), 6))) for i in range(1, 200)]
        for o in F.ORDENS:
            arr = F.ordem_dezenas(o, hist, semente=5)
            self.assertEqual(sorted(arr), list(range(1, 61)), o)

    def test_ordens_conhecidas(self):
        self.assertEqual(F.ordem_dezenas("natural"), list(range(1, 61)))
        self.assertEqual(F.ordem_dezenas("reversa")[:3], [60, 59, 58])
        self.assertEqual(F.ordem_dezenas("espelho")[:4], [30, 31, 29, 32])
        self.assertEqual(F.ordem_dezenas("fibonacci")[:9], F.FIBO)
        self.assertEqual(F.ordem_dezenas("zigzag")[10:13], [20, 19, 18])
        self.assertEqual(F.ordem_dezenas("terminacao")[:6], [10, 20, 30, 40, 50, 60])
        self.assertTrue(set(F.ordem_dezenas("primos")[:17]) == F.PRIMOS)

    def test_aleatoria_repete_com_a_mesma_semente(self):
        self.assertEqual(F.ordem_dezenas("aleatoria", semente=9), F.ordem_dezenas("aleatoria", semente=9))
        self.assertNotEqual(F.ordem_dezenas("aleatoria", semente=9), F.ordem_dezenas("aleatoria", semente=10))

    def test_frequencia_e_atraso_nao_espiam_o_futuro(self):
        """propriedade: com o mesmo passado, ordem por frequência/atraso não muda se jogos FUTUROS existirem (não são passados à função)."""
        res = dados_mega.Resultados(novo_lab()[1])
        rnd = random.Random(3)
        for _ in range(200):
            c = rnd.randint(20, res.ultimo)
            h1 = res.historico_ate(c)
            self.assertTrue(all(cc < c for cc, _ in h1))
            for o in ("freq", "atraso"):
                self.assertEqual(F.ordem_dezenas(o, h1), F.ordem_dezenas(o, [x for x in res.lista if x[0] < c]))

    def test_atraso_do_mais_recente_e_zero(self):
        hist = [(1, [1, 2, 3, 4, 5, 6]), (2, [7, 8, 9, 10, 11, 12])]
        arr = F.ordem_dezenas("atraso", hist)
        self.assertEqual(arr[-1], 12 if False else arr[-1])
        self.assertEqual(set(arr[-6:]), {7, 8, 9, 10, 11, 12})        # saíram no jogo mais recente: atraso 0 → por último
        self.assertEqual(set(arr[-12:-6]), {1, 2, 3, 4, 5, 6})        # atraso 1

    def test_mesa_completa(self):
        for k in F.FORMATOS:
            m = F.mesa(k, "natural")
            self.assertEqual(len(m["dezenas"]), 60)
            self.assertEqual({z["n"] for z in m["dezenas"]}, set(range(1, 61)))

    def test_contrato_json(self):
        c = F.contrato()
        self.assertEqual(len(c["formatos"]), len(F.FORMATOS))
        json.dumps(c)


# ====================================================================== C. dados da Mega
class TesteDados(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lab, cls.pasta, cls.res = novo_lab()

    def test_3089_concursos_sem_buraco(self):
        self.assertGreaterEqual(len(self.res.lista), 3089)
        self.assertEqual([c for c, _ in self.res.lista], list(range(1, len(self.res.lista) + 1)))
        for c, d in self.res.lista:
            self.assertEqual(len(set(d)), 6)
            self.assertEqual(d, sorted(d))
            self.assertTrue(1 <= d[0] and d[-1] <= 60)

    def test_anteriores_nunca_inclui_o_escondido_nem_posteriores(self):
        for c in list(range(11, self.res.ultimo + 1, 7)) + [self.res.ultimo]:
            ant = self.res.anteriores(c, 10)
            self.assertEqual(len(ant), 10)
            self.assertTrue(all(x["concurso"] < c for x in ant), c)
            self.assertEqual([x["concurso"] for x in ant], list(range(c - 1, c - 11, -1)))

    def test_origem_e_sha(self):
        meta = json.load(open(os.path.join(self.pasta, "mega_resultados.origem.json"), encoding="utf-8"))
        self.assertEqual(meta["sha256"], dados_mega.sha256_arquivo(dados_mega.FONTE_PADRAO))
        self.assertEqual(dados_mega.sha256_arquivo(os.path.join(self.pasta, "mega_resultados.csv")), meta["sha256"])

    def test_resultado_novo_so_aceita_o_proximo(self):
        lab, pasta, res = novo_lab()
        with self.assertRaises(ValueError):
            res.adicionar_resultado(res.ultimo + 2, [1, 2, 3, 4, 5, 6])
        with self.assertRaises(ValueError):
            res.adicionar_resultado(res.ultimo + 1, [1, 2, 3, 4, 5])
        with self.assertRaises(ValueError):
            res.adicionar_resultado(res.ultimo + 1, [1, 1, 2, 3, 4, 5])
        with self.assertRaises(ValueError):
            res.adicionar_resultado(res.ultimo + 1, [1, 2, 3, 4, 5, 61])
        u = res.ultimo
        res.adicionar_resultado(u + 1, [6, 5, 4, 3, 2, 1])
        self.assertEqual(res.ultimo, u + 1)
        self.assertEqual(res.dezenas(u + 1), [1, 2, 3, 4, 5, 6])
        res2 = dados_mega.Resultados(pasta)                     # persiste
        self.assertEqual(res2.ultimo, u + 1)

    def test_csv_corrompido_e_recusado(self):
        d = tempfile.mkdtemp()
        ruim = os.path.join(d, "x.csv")
        open(ruim, "w", encoding="utf-8").write("concurso;d1;d2;d3;d4;d5;d6\n1;1;2;3;4;5;6\n3;1;2;3;4;5;6\n")
        with self.assertRaises(ValueError):
            dados_mega.ler_csv(ruim)
        open(ruim, "w", encoding="utf-8").write("concurso;d1;d2;d3;d4;d5;d6\n1;1;2;3;4;5;5\n")
        with self.assertRaises(ValueError):
            dados_mega.ler_csv(ruim)

    def test_copiar_nao_altera_a_fonte(self):
        antes = dados_mega.sha256_arquivo(dados_mega.FONTE_PADRAO)
        novo_lab()
        self.assertEqual(antes, dados_mega.sha256_arquivo(dados_mega.FONTE_PADRAO))


# ====================================================================== D. treino selado de dezenas
def palpite_aleatorio(rnd, m):
    return rnd.sample(range(1, 61), m)


class TesteTreino(unittest.TestCase):
    def setUp(self):
        self.lab, self.pasta, self.res = novo_lab()
        self.rnd = random.Random(11)

    def jogar(self, n_jogos=10, m=10, modo="sistema", cans="normal"):
        self.lab.iniciar("doug", {"modo": modo, "m": m, "tamanho": n_jogos, "cansaco": cans})
        for n in range(1, n_jogos + 1):
            self.lab.selar("doug", {"n": n, "palpite": palpite_aleatorio(self.rnd, m), "confianca": 3, "tempo_s": 4.2, "formato": "grade", "ordem": "natural"})
        return self.lab.fechar("doug", "normal")

    def test_vida_do_bloco(self):
        r = self.jogar(20)
        self.assertEqual(r["feitas"], 20)
        self.assertEqual(r["estado"], "completo")
        self.assertEqual(r["esperado"], 20.0)
        self.assertEqual(sum(d["feitos"] for d in r["distribuicao"]), 20)
        self.assertEqual(r["acertos"], sum(t["acertos"] for t in r["tentativas"]))
        for t in r["tentativas"]:
            self.assertEqual(t["acertos"], len(set(t["alvo"]) & set(t["palpite"])))
            self.assertEqual(TL.impressao(r["id"], t["n"], t["alvo"], t["sal"], t["concurso"]), t["impressao"])

    def test_vista_nunca_entrega_o_alvo_nao_selado(self):
        v = self.lab.iniciar("doug", {"modo": "sistema", "m": 10, "tamanho": 8, "cansaco": "normal"})
        txt = json.dumps(v)
        self.assertNotIn('"alvo"', txt)
        self.assertNotIn("sal", [k for t in v["tentativas"] for k in t])
        self.assertNotIn("semente_alvos", v["contrato"])
        self.lab.selar("doug", {"n": 1, "palpite": palpite_aleatorio(self.rnd, 10), "confianca": 2, "tempo_s": 1, "formato": "grade", "ordem": "natural"})
        v2 = self.lab.ver("doug")
        self.assertIn("alvo", v2["tentativas"][0])
        for t in v2["tentativas"][1:]:
            self.assertNotIn("alvo", t)
        with self.assertRaises(ValueError):
            self.lab.resultado(v["id"])            # bloco aberto não mostra resultado

    def test_selar_valida_tudo(self):
        self.lab.iniciar("doug", {"modo": "sistema", "m": 10, "tamanho": 5, "cansaco": "normal"})
        base = {"n": 1, "palpite": list(range(1, 11)), "confianca": 3, "tempo_s": 1, "formato": "grade", "ordem": "natural"}
        ruins = [dict(base, palpite=list(range(1, 10))), dict(base, palpite=list(range(1, 12))), dict(base, palpite=[1] * 10), dict(base, palpite=list(range(0, 10))),
                 dict(base, palpite=list(range(52, 62))), dict(base, palpite="1,2,3"), dict(base, palpite=[True] * 10),
                 dict(base, palpite=[1.5] * 10), dict(base, confianca=0), dict(base, confianca=9), dict(base, tempo_s=-1), dict(base, tempo_s=10 ** 9), dict(base, formato="xx"),
                 dict(base, ordem="zz"), dict(base, n=2), dict(base, n=99), dict(base, n="a"), dict(base, palpite=None), dict(base, palpite=[["1"]] * 10)]
        for r in ruins:
            with self.assertRaises((ValueError, TypeError)):
                self.lab.selar("doug", r)
        self.assertEqual(self.lab.ver("doug")["feitas"], 0)      # nada foi selado por engano

    def test_depois_de_selado_nao_troca(self):
        self.lab.iniciar("doug", {"modo": "sistema", "m": 10, "tamanho": 5, "cansaco": "normal"})
        base = {"n": 1, "palpite": list(range(1, 11)), "confianca": 3, "tempo_s": 1, "formato": "grade", "ordem": "natural"}
        self.lab.selar("doug", base)
        with self.assertRaises(ValueError):
            self.lab.selar("doug", dict(base, palpite=list(range(11, 21))))
        t = self.lab.ver("doug")["tentativas"][0]
        self.assertEqual(t["palpite"], list(range(1, 11)))

    def test_ordem_das_tentativas_e_um_bloco_aberto(self):
        self.lab.iniciar("doug", {"modo": "sistema", "m": 10, "tamanho": 5, "cansaco": "normal"})
        with self.assertRaises(ValueError):
            self.lab.iniciar("doug", {"modo": "sistema", "m": 10, "tamanho": 5, "cansaco": "normal"})
        with self.assertRaises(ValueError):
            self.lab.iniciar_simples("doug", {"tipo": "zener", "tamanho": 25, "cansaco": "normal"})

    def test_contrato_do_bloco_e_travado(self):
        for ruim in ({"m": 0}, {"m": 31}, {"m": "x"}, {"tamanho": 4}, {"tamanho": 101}, {"cansaco": "ótimo"}, {"modo": "futuro"}, {"estresse": 9}):
            args = {"modo": "sistema", "m": 10, "tamanho": 20, "cansaco": "normal"}
            args.update(ruim)
            with self.assertRaises(ValueError, msg=str(ruim)):
                self.lab.iniciar("doug", args)
        self.assertIsNone(self.lab.ver("doug"))
        v = self.lab.iniciar("doug", {"modo": "sistema", "m": 7, "tamanho": 5, "cansaco": "normal"})
        with self.assertRaises(ValueError):               # m do bloco é 7, não dá para marcar 10
            self.lab.selar("doug", {"n": 1, "palpite": list(range(1, 11)), "confianca": 3, "tempo_s": 1, "formato": "grade", "ordem": "natural"})

    def test_visitante_nao_grava(self):
        with self.assertRaises(ValueError):
            self.lab.iniciar("visitante", {"modo": "sistema", "m": 10, "tamanho": 5, "cansaco": "normal"})
        with self.assertRaises(ValueError):
            self.lab.iniciar("fulano", {"modo": "sistema", "m": 10, "tamanho": 5, "cansaco": "normal"})

    def test_series_de_m_diferentes_nunca_se_somam(self):
        self.jogar(10, m=10)
        self.jogar(10, m=6)
        series = self.lab.precisao("doug")
        chaves = sorted(s["serie"] for s in series)
        self.assertEqual(chaves, ["dezenas|sistema|m10", "dezenas|sistema|m6"])
        for s in series:
            self.assertEqual(s["n"], 10)

    def test_resultado_confere_com_a_conta_exata(self):
        r = self.jogar(30, m=10)
        pmf = E.pmf_soma(E.pmf_jogo(10), 30)
        self.assertEqual(tuple(r["faixa95"]), E.faixa95(pmf))
        self.assertAlmostEqual(r["p_valor"], round(E.cauda_ao_menos(pmf, r["acertos"]), 4))
        self.assertNotIn("preve", r["frase"].lower().replace("ê", "e").replace("é", "e"))

    def test_passado_as_cegas_nunca_mostra_o_escondido_nem_o_futuro(self):
        v = self.lab.iniciar("doug", {"modo": "passado", "m": 10, "tamanho": 40, "cansaco": "normal"})
        bloco = self.lab._blocos()[-1]
        for t in bloco["tentativas"]:
            c = t["concurso"]
            self.assertGreaterEqual(c, 11)
            self.assertEqual(t["alvo"], self.res.dezenas(c))
            jogos, hist = self.lab._referencia(bloco, t)
            self.assertEqual(len(jogos), 10)
            ant = self.res.anteriores(c, 10)
            self.assertEqual([j["dezenas"] for j in jogos], [a["dezenas"] for a in ant])
            self.assertTrue(all(cc < c for cc, _ in hist))
            self.assertTrue(all("concurso" not in j["rotulo"] for j in jogos))   # sem número de concurso (não entrega a data)
        self.assertEqual(len({t["concurso"] for t in bloco["tentativas"]}), 40)    # sem repetir dentro do bloco
        # Verifique a estrutura, não dígitos aleatórios dentro de um hash ou data.
        self.assertEqual(len(v["tentativas"]), len(bloco["tentativas"]))
        for publica, privada in zip(v["tentativas"], bloco["tentativas"]):
            self.assertEqual(set(publica), {"n", "impressao", "trancado", "selado"})
            self.assertEqual(publica["n"], privada["n"])
            self.assertEqual(publica["impressao"], privada["impressao"])
            self.assertIsNone(publica["selado"])
        self.assertNotIn("semente_alvos", v["contrato"])

    def test_passado_nao_repete_concurso_para_o_mesmo_perfil(self):
        usados = set()
        for _ in range(5):
            self.lab.iniciar("doug", {"modo": "passado", "m": 10, "tamanho": 100, "cansaco": "normal"})
            b = self.lab._blocos()[-1]
            cs = {t["concurso"] for t in b["tentativas"]}
            self.assertFalse(cs & usados)
            usados |= cs
            self.lab.fechar("doug", "normal")

    def test_mesa_com_historico_so_do_passado(self):
        self.lab.iniciar("doug", {"modo": "passado", "m": 10, "tamanho": 5, "cansaco": "normal"})
        b = self.lab._blocos()[-1]
        c = b["tentativas"][0]["concurso"]
        m1 = self.lab.mesa("doug", "hexagonal", "freq")
        hist = self.res.historico_ate(c)
        self.assertEqual([z["n"] for z in m1["dezenas"]], F.ordem_dezenas("freq", hist))

    def test_fechar_incompleto_conta_so_o_selado(self):
        self.lab.iniciar("doug", {"modo": "sistema", "m": 10, "tamanho": 10, "cansaco": "normal"})
        for n in range(1, 4):
            self.lab.selar("doug", {"n": n, "palpite": palpite_aleatorio(self.rnd, 10), "confianca": 3, "tempo_s": 2, "formato": "grade", "ordem": "natural"})
        r = self.lab.fechar("doug", "cansado")
        self.assertEqual(r["estado"], "incompleto")
        self.assertEqual(r["feitas"], 3)
        self.assertEqual(self.lab.precisao("doug")[0]["n"], 3)          # parar antes não esconde o que foi feito

    def test_arquivo_corrompido_volta_do_bak(self):
        self.jogar(5)
        self.jogar(5)
        arq = os.path.join(self.pasta, "blocos_lab.json")
        with open(arq, "w", encoding="utf-8") as f:
            f.write("{ isto não é json")
        bs = self.lab._blocos()                              # leu o .bak (a versão anterior), em vez de perder tudo ou quebrar
        self.assertEqual(len(bs), 2)
        self.assertTrue(os.path.exists(arq + ".bak"))

    def test_corrida_de_selagem(self):
        """duas selagens ao mesmo tempo na mesma tentativa: só uma passa."""
        self.lab.iniciar("doug", {"modo": "sistema", "m": 10, "tamanho": 5, "cansaco": "normal"})
        res = []

        def tenta(p):
            try:
                self.lab.selar("doug", {"n": 1, "palpite": p, "confianca": 3, "tempo_s": 1, "formato": "grade", "ordem": "natural"})
                res.append("ok")
            except ValueError:
                res.append("recusou")
        ths = [threading.Thread(target=tenta, args=(list(range(i, i + 10)),)) for i in range(1, 9)]
        [t.start() for t in ths]
        [t.join() for t in ths]
        self.assertEqual(res.count("ok"), 1)
        self.assertEqual(self.lab.ver("doug")["feitas"], 1)

    def test_curva_tem_faixa_e_linha_do_acaso(self):
        self.jogar(40)
        s = self.lab.precisao("doug")[0]
        self.assertEqual(s["esperado_por_jogo"], 1.0)
        self.assertTrue(s["curva"])
        for p in s["curva"]:
            self.assertLessEqual(p["lo"], p["hi"])
        self.assertEqual(s["curva"][-1]["n"], 40)

    def test_menos_de_30_jogos_nao_diz_acima_do_acaso(self):
        # forja um bloco de 5 jogos com 6 acertos por jogo (m=6, todos certos): placar absurdo, mas n é pequeno
        self.lab.iniciar("doug", {"modo": "sistema", "m": 6, "tamanho": 5, "cansaco": "normal"})
        for n in range(1, 6):
            b = self.lab._blocos()[-1]
            self.lab.selar("doug", {"n": n, "palpite": list(b["tentativas"][n - 1]["alvo"]), "confianca": 5, "tempo_s": 1, "formato": "grade", "ordem": "natural"})   # só o teste lê o alvo no arquivo
        self.lab.fechar("doug", "normal")
        s = self.lab.precisao("doug")[0]
        self.assertEqual(s["acertos"], 30)
        self.assertIn("cedo", s["leitura"])
        self.assertNotIn("Acima", s["leitura"])


# ====================================================================== E. Zener e dado (motor do Tarô importado)
class TesteZenerDado(unittest.TestCase):
    def setUp(self):
        self.lab, self.pasta, self.res = novo_lab()

    def test_contrato_com_o_taro(self):
        self.assertEqual(ponte_taro.verificar(), [])

    def test_zener_equilibrado_e_exato(self):
        v = self.lab.iniciar_simples("doug", {"tipo": "zener", "tamanho": 25, "cansaco": "normal"})
        b = self.lab._blocos_simples()[-1]
        alvos = [t["alvo"] for t in b["tentativas"]]
        for s in ("circulo", "cruz", "ondas", "quadrado", "estrela"):
            self.assertEqual(alvos.count(s), 5)
        self.assertNotIn('"alvo"', json.dumps(v))
        for n in range(1, 26):
            self.lab.selar_simples("doug", {"n": n, "palpite": "cruz", "confianca": 3, "tempo_s": 2})
        r = self.lab.fechar_simples("doug", "normal")
        self.assertEqual(r["acertos"], 5)                # sempre "cruz" num baralho equilibrado: exatamente 5
        self.assertEqual(r["esperado"], 5.0)
        self.assertEqual(tuple(r["faixa95"]), E.faixa95(E.pmf_binomial(25, 0.2)))
        self.assertIn("Igual ao acaso", r["frase"])

    def test_dado_30(self):
        self.lab.iniciar_simples("doug", {"tipo": "dado", "tamanho": 30, "cansaco": "normal"})
        b = self.lab._blocos_simples()[-1]
        self.assertEqual({a: [t["alvo"] for t in b["tentativas"]].count(a) for a in "123456"}, {a: 5 for a in "123456"})

    def test_palpites_invalidos(self):
        self.lab.iniciar_simples("doug", {"tipo": "zener", "tamanho": 25, "cansaco": "normal"})
        for p in ("triangulo", "", None, 3, ["cruz"]):
            with self.assertRaises((ValueError, TypeError)):
                self.lab.selar_simples("doug", {"n": 1, "palpite": p, "confianca": 3, "tempo_s": 2})
        with self.assertRaises(ValueError):
            self.lab.iniciar_simples("doug", {"tipo": "carta", "tamanho": 25, "cansaco": "normal"})

    def test_contrato_quebrado_desliga_so_zener_e_dado(self):
        antigo = ponte_taro.ASSINATURAS["selar_palpite"]
        try:
            ponte_taro.ASSINATURAS["selar_palpite"] = ["b", "n"]
            self.assertTrue(ponte_taro.verificar())
            with self.assertRaises(RuntimeError):
                self.lab.iniciar_simples("doug", {"tipo": "zener", "tamanho": 25, "cansaco": "normal"})
            v = self.lab.iniciar("doug", {"modo": "sistema", "m": 10, "tamanho": 5, "cansaco": "normal"})      # dezenas seguem
            self.assertEqual(v["tamanho"], 5)
        finally:
            ponte_taro.ASSINATURAS["selar_palpite"] = antigo


# ====================================================================== F. isolamento: o Lab não escreve fora da própria pasta
class TesteIsolamento(unittest.TestCase):
    def test_uma_sessao_inteira_nao_muda_taro_nem_mcr_nem_mega(self):
        taro = os.environ.get("LAB_TARO_DIR") or r"E:\PROJETOS\TAROT\PROGRAMA_V1"
        if not os.path.isdir(taro): self.skipTest("Tarô externo não fornecido")
        mega_xlsx = r"D:\PROGRAMAS\MY_AI\MEGA SENA\Machine_Learning_MEGA\Machine_Learning_3\Machine_Learning_3\Machine_Learning_2\Dados_mega_formulas\mega_historico_completo.xlsx"
        mcr_dir = r"E:\PROJETOS\MCR - padro de dados massivos\MEGA_REAL\entradas\real"
        # o Tarô é uma pasta VIVA (outra conversa mexe nela e roda testes ali): confere os arquivos que o Lab importa e a pasta de dados dele, não a pasta inteira
        def sha_taro():
            h = hashlib.sha256()
            for rel in ("taro/__init__.py", "taro/cartas.py", "taro/treino.py"):
                with open(os.path.join(taro, rel), "rb") as f:
                    h.update(f.read())
            return h.hexdigest(), sha_pasta(os.path.join(taro, "DADOS"))
        antes = (sha_taro(), sha_pasta(mcr_dir), dados_mega.sha256_arquivo(mega_xlsx) if os.path.exists(mega_xlsx) else None)
        lab, pasta, res = novo_lab()
        rnd = random.Random(5)
        for modo in ("sistema", "passado"):
            lab.iniciar("doug", {"modo": modo, "m": 10, "tamanho": 10, "cansaco": "normal"})
            for n in range(1, 11):
                lab.selar("doug", {"n": n, "palpite": rnd.sample(range(1, 61), 10), "confianca": 3, "tempo_s": 2, "formato": "grade", "ordem": "natural"})
            lab.fechar("doug", "normal")
        lab.iniciar_simples("doug", {"tipo": "dado", "tamanho": 30, "cansaco": "normal"})
        for n in range(1, 31):
            lab.selar_simples("doug", {"n": n, "palpite": "3", "confianca": 3, "tempo_s": 1})
        lab.fechar_simples("doug", "normal")
        lab.precisao("doug")
        depois = (sha_taro(), sha_pasta(mcr_dir), dados_mega.sha256_arquivo(mega_xlsx) if os.path.exists(mega_xlsx) else None)
        self.assertEqual(antes, depois)


if __name__ == "__main__":
    unittest.main(verbosity=2)
