# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · testes da numerologia do ASTRAL dentro do banco de contas e dos textos próprios de hexagramas e runas. Claude, 01/12/2026."""
import datetime
import os
import random
import sys
import tempfile
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..")))
sys.path.insert(0, AQUI)
from lab import contas as C, dados_mega, ponte_astral as PA, simbolos as S, textos_simbolos as TX, textos_simbolos2 as TX2  # noqa: E402
from teste_contas import Fake, historia_falsa  # noqa: E402


class TesteNumerologiaAstral(unittest.TestCase):
    def test_contrato_com_o_astral(self):
        self.assertEqual(PA.verificar(), [])

    def test_tabela_de_letras_igual_nos_dois_programas(self):
        self.assertEqual(PA.carregar().LETRAS, C.PITAGORICA)

    def test_a_mao(self):
        r = PA.numerologia("Ana", "2000-01-31", "2026-12-01")
        self.assertEqual(r["total"], 7)                                          # 1+5+1
        self.assertEqual(r["caminho_de_vida"]["valor"], 7)                       # 31→4, 1→1, 2000→2: 4+1+2 = 7
        self.assertEqual(r["ano_pessoal"]["valor"], 6)                           # 4 + 1 + (2026→1) = 6
        self.assertEqual(r["mes_pessoal"]["valor"], 9)                           # 6 + 12 = 18 → 9
        self.assertEqual(r["dia_pessoal"]["valor"], 1)                           # 9 + 1 = 10 → 1
        com = PA.numerologia("Maria da Silva", "1990-05-17", "2026-12-01", True)
        sem = PA.numerologia("Maria da Silva", "1990-05-17", "2026-12-01", False)
        self.assertEqual((com["total"], sem["total"]), (24 + 5 + 18, 24 + 18))   # MARIA 24, DA 5, SILVA 18
        self.assertEqual((com["expressao"]["valor"], sem["expressao"]["valor"]), (11, 6))   # 47 → 11 (número mestre); 42 → 6

    def test_mesma_soma_que_a_conta_do_lab(self):
        for nome in ("José da Silva", "Conceição", "Ângela Maria", "Zé", "João-Pedro d'Ávila"):
            a = PA.numerologia(nome, "1980-01-01", "2026-12-01", True)["total"]
            letras = "".join(c for c in S.sem_acento(nome) if "A" <= c <= "Z")
            self.assertEqual(a, C.valor_do_texto(letras)["soma"], nome)

    def test_pessoal_pelas_tres_contas(self):
        self.assertEqual(PA.pessoal("2000-01-31", "2026-12-01"), {"ano": 6, "mes": 9, "dia": 1})

    def test_entradas_ruins(self):
        for args in (("", "2000-01-01"), ("123", "2000-01-01"), ("Ana", "2000-13-45"), ("Ana", "ontem"), ("Ana", "1800-01-01"), ("Ana", "2999-01-01"), ("Ana", "")):
            with self.assertRaises(ValueError, msg=str(args)):
                PA.numerologia(*args)
        with self.assertRaises(ValueError):
            PA.numerologia("Ana", "2000-01-01", "amanhã")

    def test_nao_escreve_na_pasta_do_astral(self):
        pasta = PA.ASTRAL_DIR
        antes = sorted((os.path.join(d, f), os.path.getmtime(os.path.join(d, f))) for d, _s, fs in os.walk(pasta) for f in fs)
        PA.numerologia("Ana", "2000-01-31", "2026-12-01")
        depois = sorted((os.path.join(d, f), os.path.getmtime(os.path.join(d, f))) for d, _s, fs in os.walk(pasta) for f in fs)
        self.assertEqual(antes, depois)

    def test_contrato_quebrado_e_detectado(self):
        orig = PA.carregar().LETRAS
        try:
            PA.carregar().LETRAS = dict(orig, A=9)
            self.assertTrue(PA.verificar())
        finally:
            PA.carregar().LETRAS = orig
        self.assertEqual(PA.verificar(), [])


class TesteMedirPessoal(unittest.TestCase):
    def test_sem_efeito_nada_se_destaca(self):
        rnd = random.Random(31)
        com = 0
        for _ in range(8):
            res, datas = historia_falsa(rnd, 900)
            res.lista = res.lista
            r = C.medir_pessoal(res, datas, "2001-03-04", PA)
            self.assertEqual(r["tecnicas_medidas"], 9)
            com += r["com_diferenca"] > 0
        self.assertLessEqual(com, 2)

    def test_com_efeito_injetado_aparece(self):
        rnd = random.Random(32)
        res, datas = historia_falsa(rnd, 600)
        nova = []
        for c, d in res.lista:
            alvo = C.MAPEAMENTOS["mesma_terminacao"][1](PA.pessoal("2001-03-04", datas[c])["dia"])
            if c % 2 == 0:
                d = sorted(set(rnd.sample(alvo, 3)) | set(rnd.sample([x for x in range(1, 61) if x not in alvo], 3)))
            nova.append((c, d))
        r = C.medir_pessoal(Fake(nova), datas, "2001-03-04", PA)
        l = next(x for x in r["linhas"] if x["id"] == "pessoal_dia+mesma_terminacao")
        self.assertEqual(l["veredito"], "diferença detectável (a confirmar em dados novos)")

    def test_so_concursos_depois_do_nascimento(self):
        rnd = random.Random(33)
        res, datas = historia_falsa(rnd, 500)          # datas de 2010 em diante, a cada 3 dias
        r = C.medir_pessoal(res, datas, "2012-01-01", PA)
        esperados = sum(1 for c, _ in res.lista if datetime.date.fromisoformat(datas[c]) >= datetime.date(2012, 1, 1))
        self.assertEqual(r["concursos_medidos"], esperados)
        with self.assertRaises(ValueError):
            C.medir_pessoal(res, datas, "2099-01-01", PA)
        self.assertIn("não foi guardada", r["aviso"])


class TesteTextosProprios(unittest.TestCase):
    PROIBIDAS = ("vai acontecer", "garante", "certeza", "aposta", "dezena", "sorteio", "loteria", "ganhar", "prever", "destino certo")

    def test_64_hexagramas_com_texto_e_pergunta(self):
        self.assertEqual(len(TX.HEX), 65)
        textos = set()
        for n in range(1, 65):
            t, p = TX.HEX[n]
            self.assertTrue(10 < len(t) <= 130, (n, len(t)))
            self.assertTrue(p.endswith("?") and 10 < len(p) <= 90, (n, p))
            self.assertNotIn(t, textos)
            textos.add(t)
            for w in self.PROIBIDAS:
                self.assertNotIn(w, (t + " " + p).lower(), (n, w))
            f = S.ficha_hexagrama(n)
            self.assertEqual((f["texto"], f["pergunta"]), (t, p))

    def test_24_runas_com_reflexao(self):
        self.assertEqual(len(TX.RUNA_REFLEXAO), 24)
        for r in S.tabela_runas():
            self.assertTrue(r["reflexao"].endswith("?"))
            for w in self.PROIBIDAS:
                self.assertNotIn(w, r["reflexao"].lower())
        self.assertEqual(len(set(TX.RUNA_REFLEXAO)), 24)

    def test_nada_copiado_de_traducao_conhecida(self):
        """frases de abertura de traduções conhecidas do I Ching não podem aparecer nos textos próprios."""
        conhecidas = ("the creative works sublime success", "o criativo opera sublime sucesso", "perseverance furthers", "a perseverança é favorável", "it furthers one to cross the great water", "furthers one to have somewhere to go")
        todo = " ".join(t + " " + p for t, p in TX.HEX[1:]).lower()
        for c in conhecidas:
            self.assertNotIn(c, todo)

    def test_cuidados_sombras_e_trigramas(self):
        self.assertEqual(len(TX2.CUIDADO), 65)
        self.assertEqual(len(TX2.SOMBRA), 24)
        self.assertEqual(sorted(TX2.TRIGRAMA_QUALIDADE), sorted(S.TRIGRAMAS))
        todos = [TX2.CUIDADO[n] for n in range(1, 65)] + TX2.SOMBRA + list(TX2.TRIGRAMA_QUALIDADE.values())
        self.assertEqual(len(set(todos)), len(todos))
        for t in TX2.CUIDADO[1:]:
            self.assertTrue(t.startswith("Cuidado ") and 25 < len(t) <= 130, t)
        for t in TX2.SOMBRA:
            self.assertTrue(t.startswith("Sombra:") and 25 < len(t) <= 130, t)
        for t in TX2.TRIGRAMA_QUALIDADE.values():
            self.assertTrue(40 < len(t) <= 170, t)
        for t in todos:
            for w in self.PROIBIDAS:
                self.assertNotIn(w, t.lower(), (w, t))
        todo = " ".join(todos).lower()
        for c in ("the creative works sublime success", "o criativo opera sublime sucesso", "perseverance furthers", "a perseverança é favorável"):
            self.assertNotIn(c, todo)

    def test_fichas_trazem_os_novos_textos(self):
        for n in range(1, 65):
            f = S.ficha_hexagrama(n)
            self.assertEqual(f["cuidado"], TX2.CUIDADO[n])
            self.assertEqual(f["qualidade_baixo"], TX2.TRIGRAMA_QUALIDADE[f["trigrama_baixo"]])
            self.assertEqual(f["qualidade_cima"], TX2.TRIGRAMA_QUALIDADE[f["trigrama_cima"]])
        for r in S.tabela_runas():
            self.assertEqual(r["sombra"], TX2.SOMBRA[r["n"] - 1])
        self.assertTrue(S.consulta_iching([6, 7, 8, 9, 7, 8])["primario"]["cuidado"])

    def test_consulta_traz_os_textos(self):
        r = S.consulta_iching([9, 9, 9, 9, 9, 9])
        self.assertTrue(r["primario"]["texto"] and r["relacionado"]["pergunta"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
