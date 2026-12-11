# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · bancada do CELULAR, de ponta a ponta. Claude, 06/12/2026.
Sobe o programa de verdade com --celular (dados temporários) e abre o programa como um celular com TOQUE (Chromium emulando celular), pela porta do celular e com a chave.
Confere, em celular deitado (915x412, 844x390, 740x360, 667x375), em pé (390x844) e tablet (1024x768):
 - sem PIN não entra; com o PIN entra e o programa carrega sem erro de página;
 - nenhuma aba estoura para o lado (sem rolagem horizontal da página), o cabeçalho não passa de 60 px;
 - a matriz da Mesa cabe inteira na janela deitada, sem rolar;
 - toque marca e desmarca dezenas, e o arrasto com o dedo marca várias;
 - botões e abas com tamanho de dedo (lista os que ficam abaixo do mínimo);
 - no celular não existe o botão de abrir o manual no Word; no PC existe o painel "Usar no celular" com o QR;
 - pela porta do celular, ações que só valem no PC voltam 403.
Rodar com o Python que tem Playwright (C:\\Python314\\python.exe)."""
import http.client
import json
import os
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, ".."))
sys.path.insert(0, RAIZ)
PY_SERVIDOR = r"E:\PROJETOS\_COMUM\_NUCLEO_ROBOS\.venv\Scripts\python.exe"
ABAS = ["inicio", "mesa", "simples", "precisao", "condicoes", "contas", "simbolos", "sigilos", "pendulo", "blocos", "aprendizado", "ajuda"]
DEITADO = [(915, 412), (844, 390), (740, 360), (667, 375)]
RES = {"falhas": [], "avisos": [], "conferencias": 0}


def livre():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def confere(cond, msg, **extra):
    RES["conferencias"] += 1
    if not cond:
        RES["falhas"].append({"falha": msg, **extra})


def esperar(url, tentativas=60):
    for _ in range(tentativas):
        try:
            urllib.request.urlopen(url, timeout=2)
            return
        except Exception:
            time.sleep(0.5)
    raise RuntimeError("não subiu: " + url)


def toque(cdp, tipo, pts):
    cdp.send("Input.dispatchTouchEvent", {"type": tipo, "touchPoints": [{"x": x, "y": y} for x, y in pts]})


def main():
    pasta = tempfile.mkdtemp(prefix="lab_cel_")
    dados = os.path.join(pasta, "dados")
    os.makedirs(dados)
    porta, pcel = livre(), livre()
    env = dict(os.environ, PYTHONUTF8="1", LAB_DADOS=dados, LAB_SAIDA=os.path.join(pasta, "saida"), NUCLEO_GEP_DIR=os.path.join(pasta, "gep"), LAB_PORTA=str(porta),
               CELULAR_PORTA=str(pcel), LAB_TARO_DADOS=os.path.join(pasta, "sem_taro"), NUCLEO_SEM_EXPLORER="1")
    os.makedirs(env["NUCLEO_GEP_DIR"])
    log = open(os.path.join(pasta, "log.txt"), "w", encoding="utf-8")
    srv = subprocess.Popen([PY_SERVIDOR, "-I", os.path.join(RAIZ, "main.py"), "--sem-janela", "--celular"], cwd=RAIZ, env=env, stdout=log, stderr=log)
    cel = None
    try:
        esperar(f"http://127.0.0.1:{porta}/api/ping")
        for _ in range(40):
            try:
                socket.create_connection(("127.0.0.1", pcel), timeout=0.5).close()
                break
            except OSError:
                time.sleep(0.3)
        pin = json.load(open(os.path.join(dados, "_celular.json"), encoding="utf-8"))["pin"]
        from lab import rede_local
        ips = rede_local.ips_da_rede()
        host = ips[0] if ips else "127.0.0.1"              # pelo endereço da rede o pedido chega como "celular" (como no aparelho de verdade)
        if not ips:
            RES["avisos"].append({"nota": "sem endereço de rede privada: bancada pelo loopback (os 403 de celular não se aplicam)"})
        base = f"http://{host}:{pcel}"

        # peça comum, vista de fora: sem PIN só a tela do PIN; PIN errado não entra; ações só do PC voltam 403
        c = http.client.HTTPConnection(host, pcel, timeout=10)
        c.request("GET", "/")
        r = c.getresponse()
        r.read()
        confere(r.status == 302 and r.getheader("Location") == "/entrar", "sem PIN deveria mandar para a tela do PIN", codigo=r.status)
        c.close()
        c = http.client.HTTPConnection(host, pcel, timeout=10)
        c.request("POST", "/entrar", body="pin=" + ("000000" if pin != "000000" else "111111"), headers={"Content-Type": "application/x-www-form-urlencoded"})
        r = c.getresponse()
        r.read()
        confere(r.status == 403, "PIN errado deveria dar 403", codigo=r.status)
        c.close()
        c = http.client.HTTPConnection(host, pcel, timeout=10)
        c.request("POST", "/entrar", body="pin=" + pin, headers={"Content-Type": "application/x-www-form-urlencoded"})
        r = c.getresponse()
        r.read()
        cookie = r.getheader("Set-Cookie").split(";")[0]
        confere(r.status == 302, "PIN certo deveria entrar", codigo=r.status)
        c.close()
        for acao in ("abrir_manual", "mcr_conferir"):
            req = urllib.request.Request(base + "/api/lab", data=json.dumps({"acao": acao}).encode(), headers={"Content-Type": "application/json", "Cookie": cookie}, method="POST")
            try:
                urllib.request.urlopen(req, timeout=10)
                confere(not ips, f"{acao} pelo celular deveria dar 403")
            except urllib.error.HTTPError as e:
                confere(e.code == 403, f"{acao} pelo celular deveria dar 403", codigo=e.code)
        req = urllib.request.Request(base + "/api/lab", data=json.dumps({"acao": "inicio"}).encode(), headers={"Content-Type": "application/json", "Cookie": cookie}, method="POST")
        confere(json.loads(urllib.request.urlopen(req, timeout=10).read())["versao"], "inicio pelo celular devolve a versão")

        with sync_playwright() as p:
            nav = p.chromium.launch()
            for (W, H) in DEITADO + [(390, 844), (1024, 768)]:
                deitado = (W, H) in DEITADO
                ctx = nav.new_context(viewport={"width": W, "height": H}, is_mobile=True, has_touch=True)
                pg = ctx.new_page()
                erros = []
                pg.on("pageerror", lambda e: erros.append(str(e)))
                pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
                ctx.add_cookies([{"name": "cel", "value": cookie.split("=", 1)[1], "url": base + "/"}])
                pg.goto(f"{base}/")
                pg.wait_for_function("typeof S !== 'undefined' && S.inicio", timeout=15000)
                confere(pg.evaluate("document.body.classList.contains('cel')"), "classe cel ligada no celular", janela=f"{W}x{H}")
                for aba in ABAS:
                    pg.evaluate(f"irPara('{aba}')")
                    time.sleep(0.5)
                    d = pg.evaluate("({sw: document.documentElement.scrollWidth, iw: innerWidth, fita: document.querySelector('.fita').getBoundingClientRect().height})")
                    confere(d["sw"] <= d["iw"] + 1, "página estoura para o lado", janela=f"{W}x{H}", aba=aba, dados=d)
                    if deitado:
                        confere(d["fita"] <= 60, "cabeçalho alto demais para o celular deitado", janela=f"{W}x{H}", aba=aba, altura=d["fita"])
                    pequenos = pg.evaluate("""() => [...document.querySelectorAll('main button, .fita button, .fita select')].filter(b => { const r = b.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.height < 34; })
                        .map(b => (b.id || b.textContent || b.className).trim().slice(0, 24) + ' ' + Math.round(b.getBoundingClientRect().height))""")
                    if pequenos:
                        RES["avisos"].append({"janela": f"{W}x{H}", "aba": aba, "botoes_abaixo_de_34px": pequenos[:8]})
                    confere(not [x for x in pequenos if x.rsplit(" ", 1)[0] != "A+" and int(x.rsplit(" ", 1)[1]) < 28], "botão pequeno demais para o dedo", janela=f"{W}x{H}", aba=aba, lista=pequenos[:6])
                # instrução: sem o botão do Word
                confere(pg.evaluate("!document.getElementById('ajManual')"), "no celular não há botão de abrir o manual", janela=f"{W}x{H}")
                # Mesa: cabe na janela deitada, e o toque marca
                pg.evaluate("irPara('mesa')")
                time.sleep(0.8)
                pg.evaluate("window.scrollTo(0, 0)")
                if deitado:
                    fundo = pg.evaluate("document.querySelector('#palco').getBoundingClientRect().bottom")
                    confere(fundo <= H + 1, "a matriz não cabe inteira na janela deitada", janela=f"{W}x{H}", palco_fundo=fundo, altura=H)
                pg.evaluate("M.marc = []; atualizaMarcas && atualizaMarcas()")
                centro = lambda n: pg.evaluate(f"(() => {{ const r = document.querySelector('#svgMesa .cartao[data-n=\"{n}\"]').getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }})()")
                if not deitado:
                    pg.evaluate("document.querySelector('#palco').scrollIntoView({block: 'center'})")
                    time.sleep(0.3)
                alvo_visivel = all(0 <= centro(n)[1] <= H for n in (1, 2, 3, 12))
                if alvo_visivel:
                    for n in (1, 12, 25):
                        x, y = centro(n)
                        pg.touchscreen.tap(x, y)
                        time.sleep(0.12)
                    confere(pg.evaluate("M.marc.length") == 3, "toque deveria marcar 3 dezenas", janela=f"{W}x{H}", marcadas=pg.evaluate("M.marc.map(m => m.n)"))
                    x, y = centro(12)
                    pg.touchscreen.tap(x, y)
                    time.sleep(0.12)
                    confere(pg.evaluate("M.marc.length") == 2, "tocar de novo deveria desmarcar", janela=f"{W}x{H}")
                    # arrasto com o dedo por quatro dezenas da mesma linha (31 a 34)
                    cdp = ctx.new_cdp_session(pg)
                    p0, p1 = centro(31), centro(34)
                    toque(cdp, "touchStart", [p0])
                    for k in range(1, 9):
                        toque(cdp, "touchMove", [(p0[0] + (p1[0] - p0[0]) * k / 8, p0[1] + (p1[1] - p0[1]) * k / 8)])
                        time.sleep(0.02)
                    toque(cdp, "touchEnd", [])
                    time.sleep(0.2)
                    marc = set(pg.evaluate("M.marc.map(m => m.n)"))
                    confere({31, 32, 33, 34} <= marc, "arrasto com o dedo deveria marcar 31 a 34", janela=f"{W}x{H}", marcadas=sorted(marc))
                else:
                    RES["avisos"].append({"janela": f"{W}x{H}", "nota": "dezenas fora da janela sem rolar: toque não testado nesta janela"})
                confere(not erros, "erro de página/console", janela=f"{W}x{H}", erros=erros[:3])
                ctx.close()

            # o PC (sem toque): painel "Usar no celular" com o QR, e o botão do manual continua
            pg = nav.new_page(viewport={"width": 1440, "height": 900})
            pg.goto(f"http://127.0.0.1:{porta}/")
            pg.wait_for_function("typeof S !== 'undefined' && S.inicio", timeout=15000)
            pg.evaluate("irPara('ajuda')")
            pg.wait_for_selector("#boxCelular h3", timeout=8000)
            time.sleep(1)
            txt = pg.evaluate("document.querySelector('#boxCelular').innerText")
            confere("Usar no celular" in txt, "painel do celular existe no PC")
            confere(pg.evaluate("!!document.getElementById('ajManual')"), "no PC o botão do manual continua")
            tem_ip = bool(pg.evaluate("document.querySelectorAll('#boxCelular .celular-url').length"))
            if tem_ip:
                confere(pin in txt, "o painel mostra o PIN", texto=txt[:200])
                confere("ligado" in txt.lower() and pg.evaluate("!!document.querySelector('#qrCel svg')"), "com o acesso ligado o painel mostra o QR", texto=txt[:200])
            else:
                RES["avisos"].append({"nota": "este PC não tem endereço de rede; QR não conferido"})
            nav.close()
    finally:
        for pr in (cel, srv):
            if pr:
                pr.terminate()
        log.close()
    RES["tudo_passou"] = not RES["falhas"]
    with open(os.path.join(AQUI, "resultado_bancada_celular.json"), "w", encoding="utf-8") as f:
        json.dump(RES, f, ensure_ascii=False, indent=1)
    print("TUDO PASSOU" if RES["tudo_passou"] else "FALHAS: " + json.dumps(RES["falhas"], ensure_ascii=False)[:3000], "| conferências:", RES["conferencias"], "| avisos:", len(RES["avisos"]))
    return 0 if RES["tudo_passou"] else 1


if __name__ == "__main__":
    sys.exit(main())
