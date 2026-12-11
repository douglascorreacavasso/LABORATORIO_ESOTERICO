# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · testes do CELULAR (comportamento). Claude, 06/12/2026.
O acesso é a peça comum _COMUM\\CELULAR (PIN). Aqui se confere o que é do Laboratório: o gancho --celular de verdade (sobe o programa), o que o celular NÃO pode
(abrir o Word, conferência pesada, /saida/, /ref/, painel do celular), o painel "Usar no celular", a cópia igual do CSS base, o manifesto e o QR próprio.
Para as conferências de fora do PC o teste fala com o endereço da rede do próprio PC (aí o pedido chega como "celular"); sem rede privada elas são puladas."""
import http.client
import ipaddress
import json
import os
import random
import re
import socket
import subprocess
import sys
import tempfile
import time
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, ".."))
sys.path.insert(0, RAIZ)
from lab import qr_simples as Q, rede_local as RL  # noqa: E402

PY = sys.executable
BASE_COMUM = os.path.abspath(os.path.join(RAIZ, "..", "..", "_COMUM", "CELULAR", "celular_base.css"))


def livre():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def pedir(host, porta, metodo, caminho, corpo=None, cookie=None):
    c = http.client.HTTPConnection(host, porta, timeout=20)
    h = {}
    if cookie:
        h["Cookie"] = cookie
    if corpo is not None:
        h["Content-Type"] = "application/x-www-form-urlencoded" if isinstance(corpo, str) else "application/json"
        corpo = corpo.encode() if isinstance(corpo, str) else json.dumps(corpo).encode()
    c.request(metodo, caminho, body=corpo, headers=h)
    r = c.getresponse()
    dados = r.read()
    out = (r.status, dados, dict(r.getheaders()))
    c.close()
    return out


class TesteCelularNoPrograma(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="lab_cel_t_")
        cls.dados = os.path.join(cls.tmp, "dados")
        os.makedirs(cls.dados)
        os.makedirs(os.path.join(cls.tmp, "saida"))
        cls.pl, cls.pc = livre(), livre()
        env = dict(os.environ, PYTHONUTF8="1", LAB_DADOS=cls.dados, LAB_SAIDA=os.path.join(cls.tmp, "saida"), NUCLEO_GEP_DIR=os.path.join(cls.tmp, "gep"),
                   LAB_PORTA=str(cls.pl), CELULAR_PORTA=str(cls.pc), LAB_TARO_DADOS=os.path.join(cls.tmp, "sem_taro"), NUCLEO_SEM_EXPLORER="1")
        os.makedirs(env["NUCLEO_GEP_DIR"])
        cls.log = open(os.path.join(cls.tmp, "log.txt"), "w", encoding="utf-8")
        cls.proc = subprocess.Popen([PY, "-I", os.path.join(RAIZ, "main.py"), "--sem-janela", "--celular"], cwd=RAIZ, env=env, stdout=cls.log, stderr=cls.log)
        for _ in range(80):
            try:
                pedir("127.0.0.1", cls.pc, "GET", "/entrar")
                break
            except OSError:
                time.sleep(0.5)
        else:
            raise RuntimeError("o programa com --celular não subiu: " + open(os.path.join(cls.tmp, "log.txt"), encoding="utf-8").read()[-800:])
        cls.pin = json.loads(pedir("127.0.0.1", cls.pl, "POST", "/api/lab", {"acao":"celular_info"})[1])["pin"]
        cls.ip = (RL.ips_da_rede() or [None])[0]

    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        try:
            cls.proc.wait(10)
        except Exception:
            cls.proc.kill()
        cls.log.close()

    def entrar(self, host):
        st, _, h = pedir(host, self.pc, "POST", "/entrar", "pin=" + self.pin)
        self.assertEqual(st, 302)
        return h["Set-Cookie"].split(";")[0]

    def lab(self, host, porta, acao, cookie=None):
        return pedir(host, porta, "POST", "/api/lab", {"acao": acao}, cookie)

    def test_sem_pin_so_ha_a_tela_do_pin(self):
        host = self.ip or "127.0.0.1"
        st, _, h = pedir(host, self.pc, "GET", "/")
        self.assertEqual((st, h.get("Location")), (302, "/entrar"))
        self.assertEqual(self.lab(host, self.pc, "inicio")[0], 401)
        self.assertEqual(pedir(host, self.pc, "POST", "/entrar", "pin=000000" if self.pin != "000000" else "pin=111111")[0], 403)

    def test_com_pin_entra_e_o_programa_responde(self):
        host = self.ip or "127.0.0.1"
        ck = self.entrar(host)
        st, corpo, _ = pedir(host, self.pc, "GET", "/", cookie=ck)
        self.assertEqual(st, 200)
        self.assertIn(b"celular_base.css", corpo)
        self.assertIn(b"manifest.json", corpo)
        st, corpo, _ = self.lab(host, self.pc, "inicio", ck)
        self.assertEqual(st, 200)
        self.assertTrue(json.loads(corpo)["versao"])

    def test_pelo_celular_acoes_so_do_pc_voltam_403(self):
        if not self.ip:
            self.skipTest("este PC não tem endereço de rede privada")
        ck = self.entrar(self.ip)
        for acao in ("abrir_manual", "mcr_conferir", "mcr_exportar", "celular_info"):
            self.assertEqual(self.lab(self.ip, self.pc, acao, ck)[0], 403, acao)
        for caminho in ("/saida/x.txt", "/ref/x.txt", "/saida/", "/ref/../x"):
            self.assertEqual(pedir(self.ip, self.pc, "GET", caminho, cookie=ck)[0], 403, caminho)
        self.assertEqual(pedir(self.ip, self.pc, "POST", "/api/abrir_pasta", {}, ck)[0], 403)
        self.assertEqual(self.lab(self.ip, self.pc, "mesa", ck)[0], 200)             # o que o celular precisa continua passando

    def test_no_pc_as_mesmas_acoes_continuam(self):
        st, corpo, _ = self.lab("127.0.0.1", self.pl, "celular_info")
        self.assertEqual(st, 200)
        info = json.loads(corpo)
        self.assertTrue(info["ligado"] and info["pin"] == self.pin and info["porta"] == self.pc)
        if self.ip:
            self.assertIn("<svg", info["qr_svg"])
            self.assertTrue(all(u.startswith("http://") and u.endswith(f":{self.pc}/") for u in info["enderecos"]))
        self.assertEqual(self.lab("127.0.0.1", self.pl, "abrir_manual")[0], 200)     # NUCLEO_SEM_EXPLORER: só devolve o caminho
        self.assertEqual(pedir("127.0.0.1", self.pl, "GET", "/api/ping")[0], 200)

    def test_pelo_pc_a_chamada_de_loopback_na_porta_do_celular_ainda_exige_pin(self):
        self.assertEqual(self.lab("127.0.0.1", self.pc, "inicio")[0], 401)

    def test_arquivo_do_pin_e_painel_de_endereco(self):
        txt = open(os.path.join(self.dados, "CELULAR_ENDERECO.txt"), encoding="utf-8").read()
        self.assertNotIn(self.pin, txt)
        self.assertIn("PIN disponível", txt)


class TesteArquivos(unittest.TestCase):
    def test_css_base_e_copia_igual_da_peca_comum(self):
        if not os.path.exists(BASE_COMUM): self.skipTest("CSS comum externo não fornecido")
        self.assertEqual(open(BASE_COMUM, "rb").read(), open(os.path.join(RAIZ, "web", "celular_base.css"), "rb").read())

    def test_manifesto_deitado(self):
        m = json.load(open(os.path.join(RAIZ, "web", "manifest.json"), encoding="utf-8"))
        self.assertEqual((m["orientation"], m["display"]), ("any", "standalone"))

    def test_html_liga_base_antes_do_proprio_css(self):
        h = open(os.path.join(RAIZ, "web", "index.html"), encoding="utf-8").read()
        self.assertLess(h.index("celular_base.css"), h.index("celular.css"))
        self.assertIn("viewport-fit=cover", h)
        self.assertTrue(os.path.exists(os.path.join(RAIZ, "INICIAR_CELULAR.bat")))

    def test_bat_chama_main_com_celular(self):
        self.assertIn("--celular", open(os.path.join(RAIZ, "INICIAR_CELULAR.bat"), encoding="utf-8").read())

    def test_enderecos_do_pc_so_de_rede_privada(self):
        for ip in RL.ips_da_rede():
            a = ipaddress.ip_address(ip)
            self.assertTrue(a.is_private and not a.is_loopback and not a.is_link_local, ip)
            self.assertFalse(ip.startswith("100."), ip)


class TesteQR(unittest.TestCase):
    def test_tamanhos_e_estrutura(self):
        self.assertEqual(len(Q.gerar("a")), 21)                      # versão 1
        for n_bytes, lado in ((17, 21), (18, 25), (32, 25), (33, 29), (53, 29), (54, 33)):   # capacidades da norma, modo bytes, correção L (versões 1 a 4)
            self.assertEqual(len(Q.gerar("x" * n_bytes)), lado, n_bytes)
        m = Q.gerar("http://192.168.0.10:48875/")
        n = len(m)
        self.assertEqual((n - 17) % 4, 0)
        for (x0, y0) in ((0, 0), (n - 7, 0), (0, n - 7)):             # os três quadrados de canto: borda escura de 7x7
            for i in range(7):
                self.assertTrue(m[y0][x0 + i] and m[y0 + 6][x0 + i] and m[y0 + i][x0] and m[y0 + i][x0 + 6])
        self.assertTrue(all(m[6][i] == (i % 2 == 0) for i in range(8, n - 8)))    # linha de sincronismo
        self.assertEqual(Q.gerar("abc"), Q.gerar("abc"))              # determinístico
        with self.assertRaises(ValueError):
            Q.gerar("x" * 300)
        self.assertIn("<svg", Q.svg("abc"))

    def test_decodifica_com_o_leitor_do_opencv(self):
        try:
            import cv2
            import numpy as np
        except Exception:
            self.skipTest("OpenCV não está neste Python (rode com o Python do projeto)")
        det = cv2.QRCodeDetectorAruco()
        rnd = random.Random(7)
        for nivel in "LM":
            for n in list(range(1, 80, 4)) + [100, 140, 180]:
                t = "".join(rnd.choice("abcdefghijklmnopqrstuvwxyz0123456789:/.?=-_&%") for _ in range(n))
                try:
                    m = Q.gerar(t, nivel)
                except ValueError:
                    continue
                esc = 10
                img = np.full(((len(m) + 8) * esc,) * 2, 255, np.uint8)
                for y, l in enumerate(m):
                    for x, c in enumerate(l):
                        if c:
                            img[(y + 4) * esc:(y + 5) * esc, (x + 4) * esc:(x + 5) * esc] = 0
                self.assertEqual(det.detectAndDecode(img)[0], t, (nivel, n))


if __name__ == "__main__":
    unittest.main(verbosity=1)
