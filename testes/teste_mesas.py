# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · testes das duas mesas novas (sigilos e pontos riscados; pêndulo e gráficos de radiestesia). Claude, 06/12/2026.
Propriedades conferidas: os 7 quadrados planetários são mágicos de verdade; o desenho é determinístico; mudar a frase muda o desenho; os 16 padrões × 4 métodos geram SVG válido;
o ALVO do teste cego nunca aparece antes do palpite selado e o selo (sha256) confere depois; o placar é comparado ao acaso exato (1/N); entrada inválida dá erro e o visitante não grava."""
import http.client
import json
import os
import socket
import subprocess
import sys
import tempfile
import time
import hashlib
import unittest
import xml.etree.ElementTree as ET

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, ".."))
sys.path.insert(0, RAIZ)
from lab import padroes_pendulo as PP, padroes_sigilos as PS, pendulo_mesa as PN, sigilos_mesa as SG  # noqa: E402

PY = sys.executable


def perfil_ok(p, gravar=True):
    if gravar and p == "visitante":
        raise ValueError("O visitante só olha.")
    return p


class TesteQuadrados(unittest.TestCase):
    def test_sete_quadrados_sao_magicos(self):
        self.assertEqual(len(PS.QUADRADOS), 7)
        for nome, q in PS.QUADRADOS.items():
            n = len(q)
            soma = n * (n * n + 1) // 2
            self.assertEqual(sorted(x for l in q for x in l), list(range(1, n * n + 1)), nome)
            self.assertTrue(all(sum(l) == soma for l in q), nome)
            self.assertTrue(all(sum(q[i][j] for i in range(n)) == soma for j in range(n)), nome)
            self.assertEqual(sum(q[i][i] for i in range(n)), soma, nome)
            self.assertEqual(sum(q[i][n - 1 - i] for i in range(n)), soma, nome)
        constantes = {p["id"]: p["constante"] for p in PS.PLANETAS}
        for nome, q in PS.QUADRADOS.items():
            self.assertEqual(constantes[nome], len(q) * (len(q) ** 2 + 1) // 2)


class TesteSigilos(unittest.TestCase):
    def test_deterministico_e_sensivel(self):
        for m in SG.METODOS:
            a = SG.gerar({"metodo": m, "frase": "eu tenho calma e foco", "semente": 3})
            b = SG.gerar({"metodo": m, "frase": "eu tenho calma e foco", "semente": 3})
            self.assertEqual(a["svg"], b["svg"], m)
            c = SG.gerar({"metodo": m, "frase": "eu tenho calma e fogo", "semente": 3})
            if m != "ponto":
                self.assertNotEqual(a["assinatura"], c["assinatura"], m)
            d = SG.gerar({"metodo": m, "frase": "eu tenho calma e foco", "semente": 4})
            if m in ("letras", "ponto"):      # só estes usam a variação; roda e quadrado dependem só da frase
                self.assertNotEqual(a["svg"], d["svg"], m + " variação")
            else:
                self.assertEqual(a["svg"], d["svg"], m + " sem variação")

    def test_16_finalidades_x_4_metodos_svg_valido(self):
        self.assertEqual(len(PS.FINALIDADES), 16)
        for f in PS.FINALIDADES:
            for m in SG.METODOS:
                r = SG.gerar({"metodo": m, "frase": f["frase"], "planeta": f["planeta"], "linha": f["linha"], "semente": 1})
                raiz = ET.fromstring(r["svg"])
                self.assertTrue(raiz.tag.endswith("svg"), f["id"] + m)
                self.assertTrue(r["assinatura"] and r["aviso"])
        self.assertEqual(len(SG.galeria()), 16)

    def test_claro_e_escuro_diferem(self):
        a = SG.gerar({"metodo": "roda", "frase": "calma", "claro": False})["svg"]
        b = SG.gerar({"metodo": "roda", "frase": "calma", "claro": True})["svg"]
        self.assertNotEqual(a, b)

    def test_entradas_invalidas(self):
        for d in ({"metodo": "xx", "frase": "a"}, {"metodo": "roda", "frase": "123 !!"}, {"metodo": "roda", "frase": "a", "semente": -1},
                  {"metodo": "roda", "frase": "a", "semente": 10000}, {"metodo": "roda", "frase": "a", "semente": True}, {"metodo": "roda", "frase": "a", "semente": "x"}):
            with self.assertRaises(ValueError, msg=str(d)):
                SG.gerar(d)
        r = SG.gerar({"metodo": "roda", "frase": "<script>alert(1)</script> calma", "tam": 99999})
        self.assertNotIn("<script", r["svg"])

    def test_comparar(self):
        c = SG.comparar()
        self.assertEqual({x["metodo"] for x in c["metodos"]}, set(SG.METODOS) - {"ponto"})   # o ponto não nasce da frase
        for x in c["metodos"]:
            self.assertTrue(0 <= x["unicidade"] <= 1 and 0 <= x["sensibilidade"] <= 1)

    def test_biblioteca(self):
        t = tempfile.mkdtemp()
        b = SG.Biblioteca(t, perfil_ok)
        with self.assertRaises(ValueError):
            b.salvar("visitante", {"metodo": "roda", "frase": "calma"})
        i = b.salvar("doug", {"metodo": "roda", "frase": "calma e foco", "esconder_frase": True})["item"]
        self.assertEqual(len(b.listar("doug")), 1)
        self.assertEqual(b.listar("outro"), [])
        v = b.ver("doug", i["id"])
        self.assertTrue(v["svg"].startswith("<svg"))
        self.assertEqual(v["item"]["pedido"]["frase"], "(escondida)")
        self.assertTrue(b.arquivar("doug", i["id"]))
        self.assertEqual(b.listar("doug"), [])


class TestePendulo(unittest.TestCase):
    def test_graficos_validos(self):
        ids = [g["id"] for g in PP.GRAFICOS]
        self.assertEqual(len(ids), len(set(ids)))
        for g in PP.GRAFICOS:
            self.assertGreaterEqual(len(g["rotulos"]), 2)
            self.assertEqual(len(set(g["rotulos"])), len(g["rotulos"]), g["id"])
            self.assertIn(g["confianca"], ("alta", "média", "baixa", "média-baixa", "média-alta"), g["id"])
            self.assertTrue(g["fonte"] and g["como_usar"] and g["para_que"])
            r = PN.grafico({"id": g["id"]})
            ET.fromstring(r["svg"])
            self.assertAlmostEqual(r["info"]["acaso"], 1 / len(g["rotulos"]), places=3)

    def test_info_e_comparar(self):
        c = PN.comparar()
        self.assertEqual(len(c["graficos"]), len(PP.GRAFICOS))
        a = {x["id"]: x for x in c["graficos"]}
        self.assertGreater(a["alfabeto"]["bits"], a["sim_nao"]["bits"])
        self.assertLess(a["alfabeto"]["abertura_graus"], a["sim_nao"]["abertura_graus"])

    def test_proprio_validacao(self):
        for d in ({"rotulos": "a"}, {"rotulos": "a, a"}, {"rotulos": "a,b", "forma": "cubo"}, {"rotulos": ",".join(str(i) for i in range(130))}, {"rotulos": 5}):
            with self.assertRaises(ValueError, msg=str(d)):
                PN.validar_proprio(d)
        r = PN.previa({"nome": "x", "rotulos": "casa, trabalho, estudo", "forma": "rosa"})
        ET.fromstring(r["svg"])

    def mesa(self):
        return PN.MesaPendulo(tempfile.mkdtemp(), perfil_ok)

    def test_alvo_nunca_antes_do_palpite_e_selo_confere(self):
        m = self.mesa()
        v = m.iniciar("doug", {"grafico": "sim_nao", "tamanho": 5, "instrumento": "pendulo"}, [])
        sid = v["id"]
        for n in range(1, 6):
            vista = m.vista(m.aberta("doug"))
            self.assertNotIn("alvo", json.dumps(vista["atual"]))
            self.assertNotIn("sal", json.dumps(vista["atual"]))
            self.assertEqual(vista["atual"]["n"], n)
            selo = vista["atual"]["impressao"]
            r = m.selar("doug", {"n": n, "palpite": n % 3})
            t = r["tentativa"]
            # o selo mostrado ANTES do palpite é o sha256 de sessão|n|alvo|sal (conferência independente)
            self.assertEqual(hashlib.sha256(f"{sid}|{n}|{t['alvo']}|{t['sal']}".encode()).hexdigest()[:16], selo)
            self.assertIn(t["alvo"], (0, 1, 2))
            self.assertEqual(t["acertou"], t["alvo"] == t["palpite"])
        self.assertEqual(r["sessao"]["estado"], "completa")
        self.assertEqual(r["sessao"]["feitas"], 5)

    def test_regras_de_uso(self):
        m = self.mesa()
        with self.assertRaises(ValueError):
            m.iniciar("visitante", {"grafico": "sim_nao", "tamanho": 5}, [])
        with self.assertRaises(ValueError):
            m.iniciar("doug", {"grafico": "nao_existe", "tamanho": 5}, [])
        with self.assertRaises(ValueError):
            m.iniciar("doug", {"grafico": "sim_nao", "tamanho": 4}, [])
        m.iniciar("doug", {"grafico": "sim_nao", "tamanho": 5}, [])
        with self.assertRaises(ValueError):
            m.iniciar("doug", {"grafico": "sim_nao", "tamanho": 5}, [])      # já há um aberto
        with self.assertRaises(ValueError):
            m.selar("doug", {"n": 2, "palpite": 0})                           # tentativa fora de ordem
        for ruim in (3, -1, True, "0", None):
            with self.assertRaises(ValueError, msg=str(ruim)):
                m.selar("doug", {"n": 1, "palpite": ruim})
        with self.assertRaises(ValueError):
            m.selar("doug", {"n": 1, "palpite": 0, "confianca": 9})
        r = m.fechar("doug")
        self.assertEqual(r["estado"], "incompleta")
        self.assertEqual(r["feitas"], 0)
        self.assertEqual(r["tentativas"], [])                                 # a tentativa sem palpite some com o alvo

    def test_placar_contra_o_acaso_exato(self):
        m = self.mesa()
        m.iniciar("doug", {"grafico": "sim_nao", "tamanho": 5}, [])
        for n in range(1, 6):
            r = m.selar("doug", {"n": n, "palpite": 0})
        h = m.historico("doug")[0]
        self.assertEqual(h["feitas"], 5)
        self.assertAlmostEqual(h["acaso"], 1 / 3, places=3)
        self.assertAlmostEqual(h["esperado"], 5 / 3, places=2)
        self.assertEqual(m.historico("outro"), [])
        p = m.precisao("doug")
        self.assertEqual((p[0]["n"], p[0]["blocos"]), (5, 1))

    def test_alvos_distribuidos(self):
        """com muitas tentativas o alvo não pode ser sempre a mesma posição (sorteio de verdade)"""
        m = self.mesa()
        m.iniciar("doug", {"grafico": "numeros_0a9", "tamanho": 100}, [])
        alvos = []
        for n in range(1, 101):
            alvos.append(m.selar("doug", {"n": n, "palpite": 0})["tentativa"]["alvo"])
        self.assertGreaterEqual(len(set(alvos)), 8)
        self.assertLess(max(alvos.count(a) for a in set(alvos)), 30)

    def test_proprios(self):
        m = self.mesa()
        with self.assertRaises(ValueError):
            m.salvar_proprio("visitante", {"rotulos": "a,b"})
        g = m.salvar_proprio("doug", {"nome": "meu", "rotulos": "a, b, c"})["grafico"]
        self.assertEqual(len(m.proprios("doug")), 1)
        self.assertEqual(m.proprios("outro"), [])
        v = m.iniciar("doug", {"grafico": g["id"], "tamanho": 5}, m.proprios("doug"))
        self.assertEqual(v["acaso"], round(1 / 3, 4))
        self.assertTrue(m.arquivar_proprio("doug", g["id"]))


class TesteNoPrograma(unittest.TestCase):
    """as ações de verdade, pelo servidor local"""
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="lab_mesas_t_")
        os.makedirs(os.path.join(cls.tmp, "dados"))
        os.makedirs(os.path.join(cls.tmp, "saida"))
        os.makedirs(os.path.join(cls.tmp, "gep"))
        s = socket.socket()
        s.bind(("127.0.0.1", 0))
        cls.porta = s.getsockname()[1]
        s.close()
        env = dict(os.environ, PYTHONUTF8="1", LAB_DADOS=os.path.join(cls.tmp, "dados"), LAB_SAIDA=os.path.join(cls.tmp, "saida"), NUCLEO_GEP_DIR=os.path.join(cls.tmp, "gep"),
                   LAB_PORTA=str(cls.porta), LAB_TARO_DADOS=os.path.join(cls.tmp, "sem_taro"), NUCLEO_SEM_EXPLORER="1")
        cls.log = open(os.path.join(cls.tmp, "log.txt"), "w", encoding="utf-8")
        cls.proc = subprocess.Popen([PY, "-I", os.path.join(RAIZ, "main.py"), "--sem-janela"], cwd=RAIZ, env=env, stdout=cls.log, stderr=cls.log)
        for _ in range(80):
            try:
                cls.api("inicio")
                break
            except OSError:
                time.sleep(0.5)
        else:
            raise RuntimeError("o programa não subiu")

    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        try:
            cls.proc.wait(10)
        except Exception:
            cls.proc.kill()
        cls.log.close()

    @classmethod
    def api(cls, acao, perfil="doug", **extra):
        c = http.client.HTTPConnection("127.0.0.1", cls.porta, timeout=30)
        c.request("POST", "/api/lab", body=json.dumps(dict(acao=acao, perfil=perfil, **extra)).encode(), headers={"Content-Type": "application/json"})
        r = c.getresponse()
        corpo = json.loads(r.read() or b"{}")
        c.close()
        return r.status, corpo

    def test_telas_novas_no_html(self):
        c = http.client.HTTPConnection("127.0.0.1", self.porta, timeout=10)
        c.request("GET", "/")
        h = c.getresponse().read().decode()
        for x in ('data-aba="sigilos"', 'data-aba="pendulo"', "sigilos_mesa.js", "pendulo_mesa.js"):
            self.assertIn(x, h)
        for js in ("sigilos_mesa.js", "pendulo_mesa.js"):
            c.request("GET", "/" + js)
            r = c.getresponse()
            self.assertEqual(r.status, 200)
            r.read()

    def test_acoes_de_sigilo(self):
        st, cat = self.api("sig_catalogo")
        self.assertEqual((st, len(cat["finalidades"]), len(cat["planetas"])), (200, 16, 7))
        st, r = self.api("sig_gerar", dados={"metodo": "kamea", "frase": "calma", "planeta": "lua"})
        self.assertEqual(st, 200)
        self.assertTrue(r["svg"].startswith("<svg"))
        self.assertEqual(self.api("sig_gerar", dados={"metodo": "zzz", "frase": "a"})[0], 400)
        self.assertEqual(self.api("sig_salvar", perfil="visitante", dados={"metodo": "roda", "frase": "calma"})[0], 400)
        st, s = self.api("sig_salvar", dados={"metodo": "roda", "frase": "calma e foco"})
        self.assertEqual(st, 200)
        self.assertEqual(len(self.api("sig_lista")[1]["itens"]), 1)
        self.assertEqual(len(self.api("sig_lista", perfil="visitante")[1]["itens"]), 0)
        self.assertEqual(self.api("sig_ver", id="inexistente")[0], 400)
        self.assertEqual(len(self.api("sig_galeria")[1]["itens"]), 16)
        self.assertEqual(self.api("sig_comparar")[0], 200)

    def test_acoes_de_pendulo_e_alvo_nao_vaza_pela_rede(self):
        st, cat = self.api("pen_catalogo")
        self.assertEqual(st, 200)
        self.assertEqual(len(cat["graficos"]), len(PP.GRAFICOS))
        self.assertEqual(self.api("pen_grafico", dados={"id": "x_nao_existe"})[0], 400)
        self.assertEqual(self.api("pen_previa", dados={"rotulos": "a,b,c"})[0], 200)
        self.assertEqual(self.api("pen_iniciar", perfil="visitante", dados={"grafico": "sim_nao", "tamanho": 5})[0], 400)
        st, v = self.api("pen_iniciar", dados={"grafico": "sim_nao", "tamanho": 5})
        self.assertEqual(st, 200)
        bruto = json.dumps(v)
        self.assertNotIn('"alvo"', bruto)
        st, ver = self.api("pen_ver")
        self.assertNotIn('"alvo"', json.dumps(ver["sessao"]["atual"]))
        st, r = self.api("pen_selar", dados={"n": 1, "palpite": 1})
        self.assertEqual(st, 200)
        self.assertIn("alvo", r["tentativa"])
        for n in range(2, 6):
            self.api("pen_selar", dados={"n": n, "palpite": 0})
        self.assertEqual(self.api("pen_historico")[1]["sessoes"][0]["feitas"], 5)
        self.assertEqual(len(self.api("pen_precisao")[1]["series"]), 1)
        self.assertEqual(self.api("pen_comparar")[0], 200)


if __name__ == "__main__":
    unittest.main(verbosity=1)
