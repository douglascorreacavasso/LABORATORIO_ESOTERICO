# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · testes da mesa livre: técnicas anotadas, chute selado do futuro, gravação no grafo e matriz web da Mega. Claude, 01/12/2026.
Rodar:  .venv\\Scripts\\python.exe -I testes\\teste_mesa_livre.py"""
import os
import re
import sys
import tempfile
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..")))
os.environ.setdefault("LAB_TARO_DADOS", os.path.join(tempfile.gettempdir(), "lab_sem_taro"))
from lab import dados_mega, treino_lab as TL  # noqa: E402

MEGA_WEB = r"D:\PROGRAMAS\MY_AI\MEGA SENA\Machine_Learning_MEGA\Machine_Learning_3\Machine_Learning_3\Machine_Learning_2\Resultado\WEB"


class FioFalso:
    """grava os pedidos que iriam para o grafo (para conferir origem e nota sem abrir banco)."""

    def __init__(self):
        self.pedidos = []
        self.n = 0

    def pedir(self, pedido, espera=20):
        self.pedidos.append(pedido)
        if pedido.get("acao") == "episodio":
            self.n += 1
            return {"episodio": f"ep{self.n}", "nos": []}
        return {"feito": True}


class TesteMesaLivre(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.mkdtemp(prefix="lab_ml_")
        dados_mega.copiar_fonte(pasta)
        self.res = dados_mega.Resultados(pasta)
        self.fio, self.fio2 = FioFalso(), FioFalso()
        self.lab = TL.Lab(pasta, self.res, self.fio, self.fio2)
        self.pasta = pasta
        self.L = self.lab.livre
        self.prox = self.res.ultimo + 1
        self.base = {"concurso_alvo": self.prox, "numeros": [3, 14, 22, 31, 40, 59], "formato": "grade", "ordem": "natural", "cansaco": "normal"}

    def test_chute_selado_e_conferido(self):
        r = self.L.selar_chute("doug", self.base)
        self.assertEqual(r["concurso_alvo"], self.prox)
        self.assertEqual(self.L.conferir("doug")["conferidos"], [])             # o resultado ainda não existe
        c = self.L._chutes()[0]
        self.assertEqual(self.L._impressao(c), c["impressao"])
        self.assertEqual(c["estado"], "aguardando")
        self.res.adicionar_resultado(self.prox, [3, 14, 1, 2, 4, 5])
        conf = self.L.conferir("doug")["conferidos"]
        self.assertEqual(conf[0]["acertos"], 2)
        self.assertEqual(self.L.conferir("doug")["conferidos"], [])             # não confere duas vezes
        item = self.L.lista_chutes("doug")[0]
        self.assertEqual(item["estado"], "conferido")
        self.assertEqual(item["esperado"], 0.6)
        self.assertEqual(sorted(item["resultado"]), [1, 2, 3, 4, 5, 14])

    def test_chute_so_para_o_futuro(self):
        for alvo in (self.res.ultimo, self.res.ultimo - 5, 1, -3, self.res.ultimo + 31, "abc"):
            with self.assertRaises(ValueError, msg=str(alvo)):
                self.L.selar_chute("doug", dict(self.base, concurso_alvo=alvo))

    def test_chute_valida_tudo(self):
        b = self.base
        ruins = [dict(b, numeros=[1, 2, 3, 4, 5]), dict(b, numeros=list(range(1, 32))), dict(b, numeros=[1, 1, 2, 3, 4, 5]), dict(b, numeros=[0, 1, 2, 3, 4, 5]),
                 dict(b, numeros=[1, 2, 3, 4, 5, 61]), dict(b, numeros="1,2,3,4,5,6"), dict(b, numeros=[True] * 6), dict(b, numeros=[1.5, 2, 3, 4, 5, 6]),
                 dict(b, formato="xx"), dict(b, ordem="zz"), dict(b, cansaco="ótimo"), dict(b, cansaco="")]
        for r in ruins:
            with self.assertRaises((ValueError, TypeError)):
                self.L.selar_chute("doug", r)
        self.assertEqual(self.L._chutes(), [])
        with self.assertRaises(ValueError):
            self.L.selar_chute("visitante", b)

    def test_selado_nao_edita_nem_apaga_so_arquiva(self):
        cid = self.L.selar_chute("doug", self.base)["id"]
        with self.assertRaises(ValueError):
            self.L.editar_chute("doug", cid, {})
        with self.assertRaises(ValueError):
            self.L.apagar_chute("doug", cid)
        self.assertTrue(self.L.arquivar_chute("doug", cid))
        self.assertEqual(self.L.lista_chutes("doug"), [])
        self.assertEqual(len(self.L._chutes()), 1)                     # continua guardado

    def test_arquivar_nao_esconde_da_precisao(self):
        cid = self.L.selar_chute("doug", self.base)["id"]
        self.res.adicionar_resultado(self.prox, [1, 2, 4, 5, 6, 7])
        self.L.conferir("doug")
        self.L.arquivar_chute("doug", cid)
        s = [x for x in self.lab.precisao("doug") if x["modo"] == "futuro"]
        self.assertEqual(len(s), 1)
        self.assertEqual(s[0]["n"], 1)
        self.assertEqual(s[0]["acertos"], 0)

    def test_chute_com_m_diferente_vira_serie_diferente(self):
        self.L.selar_chute("doug", self.base)
        self.L.selar_chute("doug", dict(self.base, numeros=list(range(1, 11))))
        self.res.adicionar_resultado(self.prox, [1, 2, 3, 4, 5, 6])
        self.L.conferir("doug")
        chaves = sorted(x["serie"] for x in self.lab.precisao("doug"))
        self.assertEqual(chaves, ["dezenas|futuro|m10", "dezenas|futuro|m6"])

    def test_chute_de_outro_concurso_continua_aguardando(self):
        self.L.selar_chute("doug", dict(self.base, concurso_alvo=self.prox + 2))
        self.res.adicionar_resultado(self.prox, [1, 2, 3, 4, 5, 6])
        self.assertEqual(self.L.conferir("doug")["conferidos"], [])
        self.assertEqual(self.L.lista_chutes("doug")[0]["estado"], "aguardando")

    def test_grafo_conferencia_e_feedback_do_doug(self):
        self.L.selar_chute("doug", self.base)
        self.assertEqual(self.fio.pedidos, [])                       # selar não aprende nada: ainda não há resultado
        self.res.adicionar_resultado(self.prox, [3, 14, 22, 31, 40, 59])
        self.L.conferir("doug")
        self.assertIn(("feedback", "douglas_feedback"), {(p["acao"], p["origem"]) for p in self.fio.pedidos})
        self.assertNotIn("simulacao_propria", {p.get("origem") for p in self.fio.pedidos})
        fb = next(p for p in self.fio.pedidos if p["acao"] == "feedback")
        self.assertGreater(fb["nota"], 0.5)                          # 6 acertos marcando 6: bem acima do esperado
        self.assertTrue(all(0 <= p["nota"] <= 1 for p in self.fio.pedidos if p["acao"] == "feedback"))

    def test_treino_grava_como_uso_do_programa(self):
        self.lab.iniciar("doug", {"modo": "sistema", "m": 10, "tamanho": 5, "cansaco": "normal"})
        self.lab.selar("doug", {"n": 1, "palpite": list(range(1, 11)), "confianca": 3, "tempo_s": 2, "formato": "grade", "ordem": "natural"})
        eps = [p for p in self.fio.pedidos if p["acao"] == "episodio"]
        self.assertTrue(eps)
        self.assertEqual({p["origem"] for p in self.fio.pedidos}, {"uso_programa"})
        nomes = {n["nome"] for n in eps[0]["nos"]}
        self.assertTrue({"formato_grade", "ordem_natural", "cansaco_normal", "treino_dezenas_m10"} <= nomes)
        self.assertTrue(all(len(p["nos"]) <= 40 for p in eps))

    def test_tecnica_salva_e_valida(self):
        d = {"nome": "colmeia pela manhã", "numeros": [1, 2, 3], "formato": "hexagonal", "ordem": "natural", "cor_marcacao": "#90ee90", "cor_matriz": "#2b3440",
             "tamanho_numeros": "M", "cliques": [{"acao": "marcar", "n": 1, "dt": 1.5}], "linhas": [{"pontos": [0.1, 0.2, 0.5, 0.6], "cor": "#8fb3d9"}],
             "data_alvo": "2026-12-05", "data_feito": "2026-12-01", "descricao": "x"}
        tid = self.L.salvar_tecnica("doug", d)["id"]
        self.assertEqual(self.L.ver_tecnica("doug", tid)["numeros"], [1, 2, 3])
        self.assertEqual(len(self.L.listar_tecnicas("doug")), 1)
        ruins = [dict(d, nome=""), dict(d, numeros=[]), dict(d, numeros=[1, 1]), dict(d, cor_marcacao="verde"), dict(d, cor_marcacao="#12345"), dict(d, data_alvo="05/12/2026"),
                 dict(d, cliques=[{"acao": "x", "n": 1}]), dict(d, cliques=[{"acao": "marcar", "n": 99}]), dict(d, linhas=[{"pontos": [1, 2, 3], "cor": "#000000"}]),
                 dict(d, linhas=[{"pontos": ["a", 1, 2, 3], "cor": "#000000"}]), dict(d, formato="xx")]
        for r in ruins:
            with self.assertRaises((ValueError, TypeError)):
                self.L.salvar_tecnica("doug", r)
        self.assertEqual(len(self.L.listar_tecnicas("doug")), 1)
        self.L.arquivar_tecnica("doug", tid)
        self.assertEqual(self.L.listar_tecnicas("doug"), [])

    def test_tecnica_nao_vaza_entre_perfis(self):
        tid = self.L.salvar_tecnica("doug", {"nome": "a", "numeros": [1], "formato": "grade", "ordem": "natural"})["id"]
        with self.assertRaises(ValueError):
            self.L.ver_tecnica("visitante", tid)
        self.assertEqual(self.L.listar_tecnicas("visitante"), [])


class TesteMatrizWeb(unittest.TestCase):
    def test_matriz_e_mandala_atualizadas_e_iguais_ao_mcr(self):
        pasta = tempfile.mkdtemp(prefix="lab_mw_")
        dados_mega.copiar_fonte(pasta)
        res = dados_mega.Resultados(pasta)
        for arq in ("matriz.html", "mandala.html"):
            if not os.path.exists(os.path.join(MEGA_WEB, arq)):
                self.skipTest("pasta da Mega ausente")
            with open(os.path.join(MEGA_WEB, arq), encoding="utf-8") as f:
                txt = f.read()
            jogos = re.findall(r'\{"c":(\d+),"n":\[([\d,]+)\]\}', re.search(r"const JOGOS\s*=\s*(\[.*?\]);", txt, re.S).group(1))
            self.assertEqual(len(jogos), 500)
            self.assertGreaterEqual(int(jogos[-1][0]), 3089)                  # atualizadas em 01/12/2026; o MCR segue ganhando concursos, então a cópia pode ficar para trás, nunca à frente
            self.assertLessEqual(int(jogos[-1][0]), res.ultimo)
            for c, n in jogos:
                self.assertEqual([int(x) for x in n.split(",")], res.dezenas(int(c)))


if __name__ == "__main__":
    unittest.main(verbosity=1)
