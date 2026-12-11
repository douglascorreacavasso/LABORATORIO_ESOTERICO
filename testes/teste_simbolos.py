# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · testes dos módulos simbólicos (M6: I Ching, runas, cabala, sigilos, geometria) e da ligação com o MCR (M5). Claude, 01/12/2026.
Cada conta tem exemplo conferido à mão e/ou uma propriedade estrutural que só passa se a tabela estiver certa."""
import csv
import json
import math
import os
import random
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..")))
from lab import contas as C, dados_mega, ponte_mcr, simbolos as S  # noqa: E402


class TesteIChing(unittest.TestCase):
    def test_64_hexagramas_distintos_e_nomes(self):
        nums = {S.numero_por_linhas(S.linhas_do_hexagrama(n)) for n in range(1, 65)}
        self.assertEqual(nums, set(range(1, 65)))
        self.assertEqual(len(S.NOMES_HEX), 65)
        self.assertTrue(all(S.NOMES_HEX[n][0] and S.NOMES_HEX[n][1] for n in range(1, 65)))

    def test_sequencia_do_rei_wen_pares(self):
        """na sequência tradicional, cada par (2k−1, 2k) é o mesmo desenho de cabeça para baixo; nos 4 desenhos que ficam iguais de cabeça para baixo (1, 27, 29, 61) o par é o complemento (yin ↔ yang)."""
        so_complemento = []
        for k in range(1, 33):
            a, b = S.linhas_do_hexagrama(2 * k - 1), S.linhas_do_hexagrama(2 * k)
            invertido, complemento = a[::-1] == b, [1 - x for x in a] == b
            self.assertTrue(invertido or complemento, f"par {2 * k - 1}/{2 * k} fora da regra")
            if not invertido:
                so_complemento.append(2 * k - 1)
        self.assertEqual(so_complemento, [1, 27, 29, 61])

    def test_conhecidos_a_mao(self):
        self.assertEqual(S.ficha_hexagrama(1)["imagem"], "Céu sobre Céu")
        self.assertEqual(S.ficha_hexagrama(2)["imagem"], "Terra sobre Terra")
        self.assertEqual(S.ficha_hexagrama(11)["imagem"], "Terra sobre Céu")         # Tai, Paz: terra em cima, céu embaixo
        self.assertEqual(S.ficha_hexagrama(12)["imagem"], "Céu sobre Terra")         # Pi
        self.assertEqual(S.ficha_hexagrama(63)["imagem"], "Água sobre Fogo")         # Ji Ji
        self.assertEqual(S.ficha_hexagrama(64)["imagem"], "Fogo sobre Água")         # Wei Ji
        self.assertEqual(S.ficha_hexagrama(29)["imagem"], "Água sobre Água")
        self.assertEqual(S.ficha_hexagrama(30)["imagem"], "Fogo sobre Fogo")
        self.assertEqual(S.linhas_do_hexagrama(1), [1] * 6)
        self.assertEqual(S.linhas_do_hexagrama(2), [0] * 6)
        self.assertEqual(S.linhas_do_hexagrama(63), [1, 0, 1, 0, 1, 0])
        self.assertEqual(S.linhas_do_hexagrama(64), [0, 1, 0, 1, 0, 1])

    def test_consulta_e_hexagrama_relacionado(self):
        r = S.consulta_iching([7, 7, 7, 7, 7, 7])
        self.assertEqual(r["primario"]["numero"], 1)
        self.assertIsNone(r["relacionado"])
        r = S.consulta_iching([9, 9, 9, 9, 9, 9])          # seis yang velhos: Qian muda para Kun
        self.assertEqual((r["primario"]["numero"], r["relacionado"]["numero"]), (1, 2))
        self.assertEqual(r["linhas_mutaveis"], [1, 2, 3, 4, 5, 6])
        r = S.consulta_iching([6, 8, 8, 8, 8, 8])          # só a linha de baixo é yin velha: Kun com a primeira linha virando yang = hexagrama 24 (Fu, Retorno)
        self.assertEqual((r["primario"]["numero"], r["relacionado"]["numero"]), (2, 24))
        for ruim in ([7] * 5, [7] * 7, [5] * 6, [7, 7, 7, 7, 7, True], "777777", None, [7.0, 7, 7, 7, 7, "7"]):
            with self.assertRaises(ValueError):
                S.consulta_iching(ruim)

    def test_probabilidades_dos_metodos(self):
        for m, p in S.PROB_LINHA.items():
            self.assertAlmostEqual(sum(p.values()), 1.0)
            self.assertAlmostEqual(p[6] + p[8], 0.5)            # yin ou yang: meio a meio nos dois métodos
            self.assertAlmostEqual(p[7] + p[9], 0.5)
            self.assertAlmostEqual(p[6] + p[9], 0.25)           # linha mutável: 1 em 4 nos dois
        self.assertEqual((S.PROB_LINHA["moedas"][9], S.PROB_LINHA["varetas"][9], S.PROB_LINHA["varetas"][6]), (1 / 8, 3 / 16, 1 / 16))

    def test_moedas_por_enumeracao(self):
        """três moedas (cara=3, coroa=2): soma 6, 7, 8 ou 9 com as chances do método."""
        cont = {}
        for a in (2, 3):
            for b in (2, 3):
                for c in (2, 3):
                    cont[a + b + c] = cont.get(a + b + c, 0) + 1
        for v, n in cont.items():
            self.assertAlmostEqual(S.PROB_LINHA["moedas"][v], n / 8)

    def test_simulacao_bate_com_as_chances(self):
        rnd = random.Random(5)
        for m in ("moedas", "varetas"):
            cont = {6: 0, 7: 0, 8: 0, 9: 0}
            N = 20000
            for _ in range(N // 6):
                for v in S.sortear_iching(m, rnd)["valores"]:
                    cont[v] += 1
            tot = sum(cont.values())
            for v, p in S.PROB_LINHA[m].items():
                self.assertAlmostEqual(cont[v] / tot, p, delta=0.02, msg=f"{m} {v}")

    def test_cada_hexagrama_igualmente_provavel(self):
        rnd = random.Random(6)
        cont = {}
        for _ in range(12800):
            n = S.sortear_iching("varetas", rnd)["primario"]["numero"]
            cont[n] = cont.get(n, 0) + 1
        self.assertEqual(len(cont), 64)
        self.assertLess(max(cont.values()) / 200, 1.5)         # esperado 200 de cada


class TesteRunas(unittest.TestCase):
    def test_24_runas_em_3_aettir(self):
        t = S.tabela_runas()
        self.assertEqual(len(t), 24)
        self.assertEqual([sum(1 for r in t if r["aett"] == a) for a in (1, 2, 3)], [8, 8, 8])
        self.assertEqual([r["nome"] for r in t[:6]], ["Fehu", "Uruz", "Thurisaz", "Ansuz", "Raidho", "Kenaz"])         # "futhark"
        self.assertEqual(t[0]["simbolo"], "ᚠ")
        self.assertEqual(len({r["simbolo"] for r in t}), 24)
        self.assertEqual(t[8]["nome"], "Hagalaz")
        self.assertEqual(t[16]["nome"], "Tiwaz")
        for r in t:
            self.assertTrue(0x16A0 <= ord(r["simbolo"]) <= 0x16FF)          # bloco Runic do Unicode

    def test_sorteio_sem_repor(self):
        rnd = random.Random(9)
        for q in (1, 3, 24):
            r = S.sortear_runas(q, rnd)
            self.assertEqual(len(r["runas"]), q)
            self.assertEqual(len({x["n"] for x in r["runas"]}), q)
        for ruim in (0, 25, -1, "3", True, None, 2.5):
            with self.assertRaises(ValueError):
                S.sortear_runas(ruim)
        cont = {}
        for _ in range(4800):
            for x in S.sortear_runas(1, rnd)["runas"]:
                cont[x["n"]] = cont.get(x["n"], 0) + 1
        self.assertEqual(len(cont), 24)
        self.assertLess(max(cont.values()) / 200, 1.4)

    def test_escrever_em_runas(self):
        self.assertEqual(S.escrever_em_runas("Maria"), "ᛗᚨᚱᛁᚨ")
        self.assertEqual(S.escrever_em_runas("ção"), "ᚲᚨᛟ")
        self.assertEqual(S.escrever_em_runas("a b"), "ᚨ ᛒ")
        self.assertEqual(S.escrever_em_runas("123!"), "")


class TesteCabala(unittest.TestCase):
    def test_gematria_a_mao(self):
        self.assertEqual(S.gematria("אהבה")["total"], 13)                    # ahavá (amor) = 1+5+2+5
        self.assertEqual(S.gematria("אחד")["total"], 13)                     # echad (um) = 1+8+4: a famosa igualdade
        self.assertEqual(S.gematria("יהוה")["total"], 26)
        self.assertEqual(S.gematria("חי")["total"], 18)
        self.assertEqual(S.gematria("שלום")["total"], 376)                   # 300+30+6+40 (ם como mem)
        self.assertEqual(S.gematria("שלום", "gadol")["total"], 936)          # 300+30+6+600 (final)
        self.assertEqual(S.gematria("אבג", "ordinal")["total"], 6)
        self.assertEqual(S.gematria("שת", "ordinal")["total"], 21 + 22)
        self.assertEqual(S.gematria("שת", "reduzido")["total"], 3 + 4)
        self.assertEqual(S.gematria("ABC abc 123")["total"], 0)              # só letras hebraicas contam
        self.assertEqual(S.gematria("שלום")["reduzido"], raiz := S.raiz_digital(376))
        self.assertEqual(raiz, 7)
        with self.assertRaises(ValueError):
            S.gematria("אבג", "xyz")

    def test_valores_das_22_letras(self):
        self.assertEqual(len(S.HEBRAICO), 22)
        self.assertEqual(list(S.HEBRAICO.values()), list(range(1, 10)) + list(range(10, 100, 10)) + [100, 200, 300, 400])
        self.assertEqual(sum(S.HEBRAICO.values()), 45 + 450 + 1000)          # 1 a 9, 10 a 90, 100 a 400

    def test_arvore_da_vida_estrutura(self):
        a = S.arvore_da_vida()
        self.assertEqual(len(a["sefirot"]), 10)
        self.assertEqual(len(a["caminhos"]), 22)
        self.assertEqual([c["caminho"] for c in a["caminhos"]], list(range(11, 33)))
        self.assertEqual([c["letra"] for c in a["caminhos"]], list(S.HEBRAICO))          # as 22 letras, uma por caminho, na ordem
        pares = {(c["de"], c["para"]) for c in a["caminhos"]}
        self.assertEqual(len(pares), 22)                                                  # nenhum caminho repetido
        self.assertEqual(a["caminhos"][0]["de"], 1)                                       # caminho 11 (Aleph): Keter → Chokhmah
        self.assertEqual(a["caminhos"][0]["para"], 2)
        self.assertEqual((a["caminhos"][-1]["de"], a["caminhos"][-1]["para"]), (9, 10))   # caminho 32 (Tav): Yesod → Malkhut
        grau = {i: 0 for i in range(1, 11)}
        for d, p in pares:
            grau[d] += 1
            grau[p] += 1
        self.assertTrue(all(g >= 2 for g in grau.values()))                               # todas as sefirot estão ligadas
        self.assertEqual(sum(grau.values()), 44)


class TesteSigilos(unittest.TestCase):
    def test_letras_unicas_sem_vogais(self):
        s = S.sigilo("Eu quero paz")
        self.assertEqual(s["letras_que_ficam"], ["Q", "R", "P", "Z"])
        s = S.sigilo("Eu quero paz", manter_vogais=True)
        self.assertEqual(s["letras_que_ficam"], ["E", "U", "Q", "R", "O", "P", "A", "Z"])
        self.assertEqual(S.sigilo("AEIOU")["letras_que_ficam"], ["A", "E", "I", "O", "U"])      # só vogais: não deixa vazio
        self.assertEqual(S.sigilo("ççç ááá")["letras_que_ficam"], ["C"])

    def test_svg_valido_e_deterministico(self):
        a, b = S.sigilo("Paz e saúde"), S.sigilo("Paz e saúde")
        self.assertEqual(a["svg"], b["svg"])
        raiz = ET.fromstring(a["svg"])
        self.assertTrue(raiz.tag.endswith("svg"))
        self.assertGreaterEqual(len(raiz.findall(".//{*}text")), 26)
        self.assertEqual(len(raiz.findall(".//{*}polyline")), 1)
        self.assertNotEqual(a["svg"], S.sigilo("Outra frase")["svg"])

    def test_entradas_ruins(self):
        for ruim in ("", "123 !!", "   "):
            with self.assertRaises(ValueError):
                S.sigilo(ruim)

    def test_pontos_ficam_na_roda(self):
        s = S.sigilo("bcdfg", tamanho=400)
        pts = re.search(r'points="([^"]+)"', s["svg"]).group(1).split()
        for p in pts:
            x, y = map(float, p.split(","))
            self.assertAlmostEqual(math.hypot(x - 200, y - 200), 160, delta=0.2)


class TesteGeometria(unittest.TestCase):
    def test_contagens_a_mao(self):
        self.assertEqual(S.geometria("semente")["circulos"], 7)
        self.assertEqual(S.geometria("flor", 1)["circulos"], 7)
        self.assertEqual(S.geometria("flor", 2)["circulos"], 19)
        self.assertEqual(S.geometria("flor", 3)["circulos"], 37)
        self.assertEqual(S.geometria("vesica")["circulos"], 2)
        m = S.geometria("metatron")
        self.assertEqual((m["circulos"], m["linhas"]), (13, math.comb(13, 2)))

    def test_vesica_razao_e_flor_vizinhos(self):
        self.assertAlmostEqual(S.geometria("vesica")["razao_altura_largura"], math.sqrt(3))
        r = ET.fromstring(S.geometria("flor", 2)["svg"])
        cs = [(float(c.get("cx")), float(c.get("cy")), float(c.get("r"))) for c in r.findall(".//{*}circle")]
        raio = cs[0][2]
        for x, y, _ in cs:                                       # cada círculo passa pelo centro de ao menos um vizinho (a regra da flor da vida)
            self.assertTrue(any(abs(math.hypot(x - a, y - b) - raio) < 0.05 for a, b, _ in cs if (a, b) != (x, y)))

    def test_todos_os_svg_sao_validos(self):
        for f in ("semente", "flor", "vesica", "metatron", "espiral"):
            ET.fromstring(S.geometria(f)["svg"])
        with self.assertRaises(ValueError):
            S.geometria("cubo")

    def test_espiral_cresce(self):
        e = S.geometria("espiral")
        self.assertAlmostEqual(e["razao"], (1 + math.sqrt(5)) / 2)
        pts = [tuple(map(float, p.split(","))) for p in re.search(r'points="([^"]+)"', e["svg"]).group(1).split()]
        d = [math.hypot(x - 210, y - 210) for x, y in pts]
        self.assertGreater(max(d[-20:]), 5 * max(d[:20]))


class TesteTecnicasSimbolicas(unittest.TestCase):
    def test_bases_novas_dao_valores_validos(self):
        import datetime
        d0 = datetime.date(2020, 1, 1)
        for b, lim in (("hex_concurso", 64), ("hex_data", 64), ("runa_data", 24)):
            vs = [C.BASES[b][2](c, d0 + datetime.timedelta(days=c)) for c in range(1, 3000)]
            self.assertTrue(all(1 <= v <= lim for v in vs), b)
            self.assertEqual(len(set(vs)), lim, b)                  # usa todos os valores
        self.assertEqual(C.BASES["hex_concurso"][2](1, None), 1)
        self.assertEqual(C.BASES["hex_concurso"][2](65, None), 1)
        self.assertEqual(C.BASES["hex_concurso"][2](3089, None), (3089 - 1) % 64 + 1)

    def test_banco_cresceu_e_continua_valido(self):
        ts = C.tecnicas()
        self.assertEqual(len(ts), 9 * 3 + (9 * 8 // 2) * 2)          # 9 bases × 3 mapeamentos + 36 pares × 2
        for t in ts.values():
            dz = C.aplicar(t, 3089, "2026-11-22")
            self.assertTrue(dz and dz == sorted(set(dz)) and all(1 <= x <= 60 for x in dz), t["id"])


class TesteLigacaoMCR(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pasta = tempfile.mkdtemp(prefix="lab_mcr_")
        dados_mega.copiar_fonte(cls.pasta)
        cls.res = dados_mega.Resultados(cls.pasta)

    def test_exportar_tabela_para_o_mcr(self):
        saida = os.path.join(self.pasta, "para_o_MCR")
        r = ponte_mcr.exportar(self.pasta, saida, self.res)
        self.assertEqual(r["linhas"], len(self.res.lista))
        with open(os.path.join(saida, "tecnicas_por_concurso.csv"), encoding="utf-8", newline="") as f:
            linhas = list(csv.reader(f, delimiter=";"))
        cab, corpo = linhas[0], linhas[1:]
        self.assertEqual(cab[:8], ["concurso", "data", "d1", "d2", "d3", "d4", "d5", "d6"])
        T = len(C.tecnicas())
        self.assertEqual(len(cab), 8 + 2 * T)
        self.assertTrue(all(c.startswith("c_") for c in cab[8:8 + T]) and all(c.startswith("n_") for c in cab[8 + T:]))
        self.assertEqual([c[2:] for c in cab[8:8 + T]], [c[2:] for c in cab[8 + T:]])
        self.assertEqual(len(set(cab)), len(cab))
        self.assertEqual(len(corpo), len(self.res.lista))
        datas, _ = C.datas_dos_concursos(self.pasta)
        tec = C.tecnicas()
        ids = list(tec)
        for linha in corpo[::301]:                               # amostra: os acertos do arquivo batem com a conta direta
            c = int(linha[0])
            d = [int(x) for x in linha[2:8]]
            self.assertEqual(d, self.res.dezenas(c))
            for j in (0, 17, len(ids) - 1):
                self.assertEqual(int(linha[8 + j]), len(set(C.aplicar(tec[ids[j]], c, datas[c])) & set(d)))
                self.assertEqual(int(linha[8 + T + j]), len(C.aplicar(tec[ids[j]], c, datas[c])))          # n_<técnica>: quantas dezenas marcou neste concurso
        self.assertTrue(os.path.exists(os.path.join(saida, "LEIA-ME.md")))

    def test_catalogo_nao_subestima_o_esperado_das_tecnicas_de_cruzamento(self):
        """pedido do MCR: o catálogo usava o n de um concurso só; o esperado do catálogo tem de bater com a média de acertos observada em todas as técnicas."""
        saida = os.path.join(self.pasta, "para_o_MCR")
        ponte_mcr.exportar(self.pasta, saida, self.res)
        with open(os.path.join(saida, "tecnicas_catalogo.csv"), encoding="utf-8", newline="") as f:
            cat = list(csv.DictReader(f, delimiter=";"))
        self.assertEqual(len(cat), len(C.tecnicas()))
        for l in cat:
            esp, obs, nm, jg = float(l["esperado_medio_por_jogo"]), float(l["acertos_medios_observados"]), float(l["n_medio"]), int(l["jogos"])
            dp = math.sqrt(nm * 0.1 * 0.9 * (60 - nm) / 59 / jg)                    # desvio-padrão da média de acertos por jogo, pelo acaso exato
            self.assertLess(abs(obs - esp) / dp, 4.5, f"{l['id']}: esperado {esp} x observado {obs}")       # só o acaso: nenhuma técnica fora (um erro de fator 2 daria z acima de 30)
            self.assertLessEqual(int(l["n_minimo"]), float(l["n_medio"]))
            self.assertLessEqual(float(l["n_medio"]), int(l["n_maximo"]))
        sete = ("data&semana+mesma_raiz", "semana&hex_data+mesma_raiz", "data&hex_data+mesma_raiz", "concurso&hex_data+mesma_terminacao", "data&semana+mesma_terminacao",
                "semana&hex_concurso+mesma_terminacao", "data&hex_concurso+mesma_terminacao")
        por_id = {l["id"]: l for l in cat}
        for tid in sete:
            self.assertGreater(float(por_id[tid]["n_medio"]), 11, tid)          # eram listadas com n=6 (um concurso); a média real é 11 a 13
            self.assertGreater(int(por_id[tid]["n_maximo"]), int(por_id[tid]["n_minimo"]), tid)

    def test_exportar_nao_escreve_no_mcr(self):
        pasta_mcr = r"E:\PROJETOS\MCR - padro de dados massivos\MEGA_REAL\entradas\real"
        if not os.path.isdir(pasta_mcr): self.skipTest("MCR externo não fornecido")
        antes = sorted((f, os.path.getmtime(os.path.join(pasta_mcr, f))) for f in os.listdir(pasta_mcr))
        ponte_mcr.exportar(self.pasta, os.path.join(self.pasta, "para_o_MCR"), self.res)
        self.assertEqual(antes, sorted((f, os.path.getmtime(os.path.join(pasta_mcr, f))) for f in os.listdir(pasta_mcr)))

    def test_conferencia_independente_pelo_nucleo_do_mcr(self):
        if not os.path.exists(ponte_mcr.PY_NUMPY):
            self.skipTest("sem Python com NumPy")
        r = ponte_mcr.conferir(self.pasta, embaralhamentos=500, timeout=900)
        self.assertEqual(r["tecnicas"], len(C.tecnicas()))
        self.assertTrue(r["mesmo_veredito_em_todas"])
        self.assertEqual(r["com_diferenca_mcr"], r["com_diferenca_lab"])
        # os dois nulos respondem a perguntas parecidas, não idênticas (o exato supõe dezenas igualmente frequentes; o embaralhamento fixa a frequência histórica de cada dezena)
        self.assertGreater(r["correlacao_dos_p"], 0.85)
        self.assertLess(r["diferenca_media_de_p"], 0.10)
        self.assertGreater(min(l["q_mcr"] for l in r["linhas"]), 0.05)      # nenhuma técnica passa na correção do MCR
        for l in r["linhas"]:
            self.assertTrue(0 < l["p_mcr"] <= 1)


if __name__ == "__main__":
    unittest.main(verbosity=1)
