# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · testes do motor de sigilos 2.0 e da aba Símbolos v2. Claude, 07/12/2026.
Confere: os 16 padrões geram as 4 colunas com SVG válido; mesma frase = mesmo desenho; frase diferente = desenho diferente; nada cortado e
nenhum cruzamento acidental na composição integrada; mandala pela frequência; Cabala em português (transliteração, gematria conferida à mão,
caminhos marcados); runas (cada runa uma vez no resumo, tamanho cresce com a repetição, todas na ordem no outro modo); palavras sobrepostas;
moedas do I Ching dentro das somas 6 a 9 e com chances perto de 1/8, 3/8, 3/8, 1/8."""
import os
import re
import sys
import unittest
import xml.etree.ElementTree as ET

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..")))
from lab import sigilos_v2 as SG, simbolos_v2 as S, simbolos as SB, padroes_sigilos as PS  # noqa: E402
FRASE = {f["id"]: f["frase"] for f in PS.FINALIDADES}

PROIBIDAS = re.compile(r"\b(exu|orix|pomba.gira|oxal|ogum|iemanj|xang|ians|omol)", re.I)


def svg_ok(t):
    ET.fromstring(t)
    return True


class MotorSigilos(unittest.TestCase):
    def test_16_intencoes_4_colunas(self):
        for k in SG.PERFIS:
            r = SG.gerar_conjunto({"intencao": k, "frase": FRASE.get(k, "Eu tenho calma"), "variacoes": 3})
            self.assertEqual(len(r["colunas"]), 4, k)
            for c in r["colunas"].values():
                self.assertTrue(svg_ok(c["svg"]), k)
                self.assertTrue(svg_ok(c["svg_mono"]), k)
            nota = r["colunas"]["composicao_integrada"]["nota"]
            self.assertEqual(nota["intersecoes"], 0, k)
            self.assertEqual(nota["pontos_fora"], 0, k)

    def test_repetivel_e_sensivel(self):
        a = SG.gerar_conjunto({"frase": "Eu tenho calma e foco"})
        b = SG.gerar_conjunto({"frase": "Eu tenho calma e foco"})
        c = SG.gerar_conjunto({"frase": "Eu tenho coragem e firmeza"})
        ka = a["colunas"]["composicao_integrada"]["assinatura"]
        self.assertEqual(ka, b["colunas"]["composicao_integrada"]["assinatura"])
        self.assertNotEqual(ka, c["colunas"]["composicao_integrada"]["assinatura"])

    def test_nada_fora_do_contorno(self):
        for k in list(SG.PERFIS)[:8]:
            for comp in ("simples", "complexo"):
                r = SG.gerar_conjunto({"intencao": k, "frase": FRASE.get(k, "Eu tenho calma"), "complexidade": comp, "variacoes": 2})
                nota = r["colunas"]["composicao_integrada"]["nota"]
                self.assertEqual(nota["pontos_fora"], 0, (k, comp))
                self.assertEqual(nota["intersecoes"], 0, (k, comp))

    def test_mandala(self):
        r = SG.mandala({"frase": "Eu tenho calma"})
        self.assertTrue(svg_ok(r["svg"]))
        self.assertIn(r["frequencia"]["raiz"], range(1, 10))
        self.assertTrue(r["letra"])
        r0 = SG.mandala({"frase": "Eu tenho calma", "amplitude": 0})
        self.assertNotEqual(r["svg"], r0["svg"])

    def test_textos_honestos(self):
        r = SG.gerar_conjunto({"intencao": "protecao", "frase": FRASE.get("protecao", "Eu estou protegido")})
        txt = str(r)
        self.assertIsNone(PROIBIDAS.search(txt))


class Cabala(unittest.TestCase):
    def test_transliteracao(self):
        casos = {"Maria": "מריה", "calma": "כלמה", "Ana": "אנה", "chave": "שוה", "Douglas": "דוגלס"}
        for pt, he in casos.items():
            self.assertEqual(S.transliterar_palavra(pt)[0], he, pt)

    def test_letra_final(self):
        self.assertTrue(S.transliterar_palavra("bem")[0].endswith("ם"))

    def test_gematria_conferida(self):
        self.assertEqual(SB.gematria("אהבה")["total"], 13)
        r = S.cabala({"texto": "amor"})
        self.assertEqual(r["hebraico"], "אהבה")
        self.assertEqual(r["gematria"]["total"], 13)
        self.assertEqual(r["sefira_numero"]["nome"], "Chesed")   # 13 → 1 + 3 = 4 → Chesed

    def test_sem_traducao(self):
        r = S.cabala({"texto": "amor", "traducao": False})
        self.assertEqual(r["hebraico"], "אמור")

    def test_desenhos_e_fichas(self):
        r = S.cabala({"texto": "amor e paz"})
        for k in ("svg_arvore", "svg_rosa", "svg_quadrado"):
            self.assertTrue(svg_ok(r[k]), k)
        self.assertEqual(len(S.sefirot_fichas()), 10)
        self.assertEqual(len(S.caminhos_fichas()), 22)
        for f in S.sefirot_fichas():
            for campo in ("vida", "pedra", "planta", "metal", "numero", "dia", "arcanjo", "anjos", "sombra", "caminhos"):
                self.assertIn(campo, f)
        self.assertEqual(sum(len(f["caminhos"]) for f in S.sefirot_fichas()), 44)

    def test_vazio_da_erro(self):
        with self.assertRaises(ValueError):
            S.cabala({"texto": "  "})


class Runas(unittest.TestCase):
    def test_resumo_uma_vez_cada(self):
        r = S.runas_sigilo({"texto": "coragem e firmeza", "modo": "resumo"})
        self.assertTrue(svg_ok(r["svg"]))
        nomes = [u["runa"] for u in r["usadas"]]
        self.assertEqual(len(nomes), len(set(nomes)))
        self.assertEqual(sum(u["vezes"] for u in r["usadas"]), len(r["sequencia"]))
        self.assertEqual(r["usadas"][0]["vezes"], max(u["vezes"] for u in r["usadas"]))

    def test_todas_na_ordem(self):
        r = S.runas_sigilo({"texto": "amor paz luz", "modo": "todas"})
        self.assertEqual([s["letra"] for s in r["sequencia"]], list("AMORPAZLUZ"))

    def test_24_runas_desenhadas(self):
        f = S.runas_fichas()
        self.assertEqual(len(f), 24)
        for r in f:
            self.assertTrue(svg_ok(r["svg"]))
            self.assertIn(r["nome"], S.TRACOS_RUNA)

    def test_limite_3_palavras(self):
        r = S.runas_sigilo({"texto": "um dois tres quatro cinco"})
        self.assertEqual(r["texto"], "um dois tres")


class Sobreposto(unittest.TestCase):
    def test_duas_palavras_ligadas(self):
        r = S.sobreposto({"frase": "amor e paz"})
        self.assertTrue(svg_ok(r["svg"]))
        self.assertEqual([p["palavra"] for p in r["palavras"]], ["amor", "paz"])
        self.assertEqual(len(r["ligacoes"]), 1)

    def test_nao_injeta_palavra(self):
        r = S.sobreposto({"frase": "eu estudo com clareza"})
        self.assertNotIn("foco", [p["palavra"] for p in r["palavras"]])


class IChing(unittest.TestCase):
    def test_moedas(self):
        conta = {6: 0, 7: 0, 8: 0, 9: 0}
        n = 8000
        for _ in range(n):
            r = S.iching_moedas()
            self.assertEqual(sum(r["moedas"]), r["soma"])
            conta[r["soma"]] += 1
        for s, p in ((6, 1 / 8), (7, 3 / 8), (8, 3 / 8), (9, 1 / 8)):
            self.assertLess(abs(conta[s] / n - p), 0.025, s)


if __name__ == "__main__":
    unittest.main(verbosity=1)
