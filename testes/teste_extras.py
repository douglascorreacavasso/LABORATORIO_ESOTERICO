# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · testes de: faixa de 95% em Zener e dado, ligações aprendidas pelo grafo, exercícios para a vista e "minha técnica" com registro cumulativo de recortes. Claude, 01/12/2026."""
import os
import random
import sys
import tempfile
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..")))
sys.path.insert(0, AQUI)
os.environ.setdefault("LAB_TARO_DADOS", os.path.join(tempfile.gettempdir(), "lab_sem_taro"))
from lab import contas as C, cuidados_vista as CV, dados_mega, estatistica as E, gep_lab, treino_lab as TL  # noqa: E402
from teste_contas import Fake, historia_falsa  # noqa: E402


class TesteBandaZener(unittest.TestCase):
    def test_curva_do_zener_e_do_dado_tem_faixa_exata(self):
        pasta = tempfile.mkdtemp(prefix="lab_ex_")
        dados_mega.copiar_fonte(pasta)
        lab = TL.Lab(pasta, dados_mega.Resultados(pasta))
        rnd = random.Random(3)
        for tipo, tam, ops in (("zener", 25, ["circulo", "cruz", "ondas", "quadrado", "estrela"]), ("dado", 30, list("123456"))):
            lab.iniciar_simples("doug", {"tipo": tipo, "tamanho": tam, "cansaco": "normal"})
            for n in range(1, tam + 1):
                lab.selar_simples("doug", {"n": n, "palpite": rnd.choice(ops), "confianca": 3, "tempo_s": 1})
            lab.fechar_simples("doug", "normal")
        series = {s["serie"]: s for s in lab.precisao("doug")}
        for tipo, p, n in (("zener", 1 / 5, 25), ("dado", 1 / 6, 30)):
            s = series[tipo]
            self.assertEqual(s["curva"][-1]["n"], n)
            for pt in s["curva"]:
                lo, hi = E.faixa95(E.pmf_binomial(pt["n"], p))
                self.assertAlmostEqual(pt["lo"], round(lo / pt["n"], 4))
                self.assertAlmostEqual(pt["hi"], round(hi / pt["n"], 4))
                self.assertLessEqual(pt["lo"], p + 1e-9)
                self.assertGreaterEqual(pt["hi"], p - 1e-9)             # a faixa sempre contém a linha do acaso


class TesteLigacoes(unittest.TestCase):
    def test_ligacoes_reforcadas_pelo_uso(self):
        if not os.path.isdir(gep_lab.GEP_DIR): self.skipTest("Contrato GEP externo não fornecido")
        pasta = tempfile.mkdtemp(prefix="lab_gep_")
        os.environ["NUCLEO_GEP_DIR"] = pasta
        try:
            self.assertTrue(gep_lab.semear())
            if gep_lab.GEP_DIR not in sys.path:
                sys.path.insert(0, gep_lab.GEP_DIR)
            from gep import GEP
            g = GEP("laboratorio", gep_lab.caminho(), versao_programa="V1", autor="laboratorio")
            n1 = g.no("formato_grade", "formato de mesa: grade", camada="formatos")
            n2 = g.no("cansaco_normal", "cansaço declarado: normal", tipo="estado", camada="estados")
            for nota in (0.9, 0.9, 0.2):
                ep = g.episodio(entrada="teste", nos=[n1, n2])
                g.feedback(ep, nota, "teste", origem="uso_programa")
            g.fechar()
            r = gep_lab.ligacoes(gep_lab.caminho(), 10)
            self.assertEqual(r["episodios"], 3)
            self.assertTrue(r["ligacoes"])
            for l in r["ligacoes"]:
                self.assertGreater(l["sucessos"] + l["falhas"], 0)
                self.assertTrue(l["de"] and l["para"])
            self.assertTrue(all("regra_" not in l["de"] for l in r["ligacoes"]))
            self.assertEqual(gep_lab.ligacoes(os.path.join(pasta, "nao_existe.sqlite")), [])
        finally:
            os.environ.pop("NUCLEO_GEP_DIR", None)


class TesteExerciciosVista(unittest.TestCase):
    def test_cada_exercicio_tem_fonte_e_nivel(self):
        self.assertGreaterEqual(len(CV.EXERCICIOS), 5)
        ids = set()
        for e in CV.EXERCICIOS:
            self.assertNotIn(e["id"], ids)
            ids.add(e["id"])
            self.assertTrue(e["fonte"].startswith("https://"))
            self.assertGreaterEqual(len(e["passos"]), 2)
            self.assertTrue(5 <= e["duracao_s"] <= 120)
            self.assertTrue(e["nivel"].startswith(("recomendação", "sem evidência")))
            texto = " ".join(e["passos"] + [e["titulo"], e["nota"]]).lower()
            for proibida in ("cura", "tratamento", "melhora a visão", "grau", "garante", "dezena", "acertar"):
                self.assertNotIn(proibida, texto, e["id"])
        self.assertIn("oftalmologista", CV.AVISO)
        self.assertIn("20", [str(e["duracao_s"]) for e in CV.EXERCICIOS])          # a pausa guiada da tela usa 20 s


class TesteMinhaTecnica(unittest.TestCase):
    def test_montar_valida(self):
        tid, t = C.montar_tecnica_do_doug(["semana", "data"], "mesma_raiz", "intersecao")
        self.assertEqual(tid, "meu:data&semana+mesma_raiz+intersecao")           # bases em ordem, nome estável
        self.assertEqual(C.montar_tecnica_do_doug(["data"], "unica", "intersecao")[1]["operacao"], "uniao")      # uma base: a operação não vale
        for ruim in ([], ["data", "data"], ["x"], ["data", "semana", "dia", "mes_dia"], "data", None, [1]):
            with self.assertRaises(ValueError):
                C.montar_tecnica_do_doug(ruim, "mesma_raiz")
        with self.assertRaises(ValueError):
            C.montar_tecnica_do_doug(["data"], "xx")
        with self.assertRaises(ValueError):
            C.montar_tecnica_do_doug(["data", "semana"], "mesma_raiz", "xor")

    def test_intersecao_esta_dentro_de_cada_base_e_uniao_contem_todas(self):
        import datetime
        d0 = datetime.date(2020, 1, 1)
        for c in range(1, 400, 7):
            data = (d0 + datetime.timedelta(days=c)).isoformat()
            uni = C.montar_tecnica_do_doug(["data", "semana", "dia"], "mesma_raiz", "uniao")[1]
            inter = C.montar_tecnica_do_doug(["data", "semana", "dia"], "mesma_raiz", "intersecao")[1]
            conj = [set(C.MAPEAMENTOS["mesma_raiz"][1](C.BASES[b][2](c, data))) for b in ("data", "semana", "dia")]
            self.assertEqual(set(C.aplicar(uni, c, data)), set.union(*conj))
            self.assertEqual(set(C.aplicar(inter, c, data)), set.intersection(*conj))

    def test_registro_cumulativo_e_correcao(self):
        pasta = tempfile.mkdtemp(prefix="lab_rc_")
        rnd = random.Random(41)
        res, datas = historia_falsa(rnd, 700)
        r1 = C.medir_tecnica_do_doug(res, datas, pasta, ["data", "semana", "hex_data"], "mesma_raiz", "uniao")
        self.assertEqual(r1["recortes_olhados"], len(C.tecnicas()) + 1)         # as 99 do banco contam desde o começo
        self.assertGreaterEqual(r1["p_ajustado"], r1["p"] - 1e-9)
        self.assertFalse(r1["ja_olhada_antes"])
        r2 = C.medir_tecnica_do_doug(res, datas, pasta, ["data", "semana", "hex_data"], "mesma_raiz", "uniao")
        self.assertTrue(r2["ja_olhada_antes"])
        self.assertEqual(r2["recortes_olhados"], r1["recortes_olhados"])        # a mesma combinação não conta duas vezes
        r3 = C.medir_tecnica_do_doug(res, datas, pasta, ["dia", "mes_dia"], "unica", "uniao")
        self.assertEqual(r3["recortes_olhados"], r1["recortes_olhados"] + 1)
        self.assertGreater(r3["chance_de_ao_menos_uma_parecer_especial_so_por_sorte"], 0.99)
        self.assertEqual(len(r3["menores_p_do_registro"]), 5)
        reg = C.registro_de_recortes(pasta)
        self.assertEqual(len(reg), r3["recortes_olhados"])

    def test_sem_efeito_quase_nunca_destaca_e_com_efeito_destaca(self):
        rnd = random.Random(42)
        destaques = 0
        for _ in range(6):
            res, datas = historia_falsa(rnd, 600)
            destaques += C.medir_tecnica_do_doug(res, datas, tempfile.mkdtemp(prefix="lab_rc2_"), ["data", "mes_dia", "semana"], "mesma_terminacao", "uniao")["veredito"].startswith("diferença")
        self.assertLessEqual(destaques, 1)
        pasta = tempfile.mkdtemp(prefix="lab_rc3_")
        res, datas = historia_falsa(rnd, 700)
        tid, tec = C.montar_tecnica_do_doug(["data", "semana"], "mesma_raiz", "intersecao")
        nova = []
        for c, d in res.lista:
            alvo = C.aplicar(tec, c, datas[c])
            if alvo and c % 2 == 0:
                d = sorted(set(alvo[:min(3, len(alvo))]) | set(rnd.sample([x for x in range(1, 61) if x not in alvo], 6 - min(3, len(alvo)))))
            nova.append((c, d))
        r = C.medir_tecnica_do_doug(Fake(nova), datas, pasta, ["data", "semana"], "mesma_raiz", "intersecao")
        self.assertEqual(r["veredito"], "diferença detectável (a confirmar em dados novos)")

    def test_combinacao_sem_concursos_suficientes_e_recusada(self):
        pasta = tempfile.mkdtemp(prefix="lab_rc4_")
        rnd = random.Random(43)
        res, datas = historia_falsa(rnd, 60)
        with self.assertRaises(ValueError):
            C.medir_tecnica_do_doug(res, {c: datas[c] for c in list(datas)[:10]}, pasta, ["data", "dia"], "unica", "intersecao")


if __name__ == "__main__":
    unittest.main(verbosity=1)
