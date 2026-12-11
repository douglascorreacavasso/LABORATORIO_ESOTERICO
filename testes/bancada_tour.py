# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · teste do TOUR GUIADO (balões que apontam cada controle). Claude, 01/12/2026.
Sobe o servidor de teste (dados temporários) e abre num Chromium (Playwright) em dois tamanhos de janela. Para cada passo de cada tour confere que:
o alvo existe e está visível; o balão cabe inteiro na janela; o balão NÃO cobre o controle apontado; a seta existe; Voltar/Próximo/Esc funcionam; sair não deixa resto na tela;
o fundo fica travado; e o tour termina marcando "visto". Rodar com o Python que tem Playwright:  python testes\\bancada_tour.py"""
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, ".."))
PY_SERVIDOR = r"E:\PROJETOS\_COMUM\_NUCLEO_ROBOS\.venv\Scripts\python.exe"
SAIDA_PRINTS = os.path.join(RAIZ, "docs", "prints_tour")
RES = {"gerado_em": time.strftime("%Y-%m-%d %H:%M:%S"), "janelas": [], "falhas": []}


def porta_livre():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def interseccao(a, b):
    w = min(a["right"], b["right"]) - max(a["left"], b["left"])
    h = min(a["bottom"], b["bottom"]) - max(a["top"], b["top"])
    return max(0, w) * max(0, h)


def main():
    pasta = tempfile.mkdtemp(prefix="lab_tour_")
    dados, gep = os.path.join(pasta, "dados"), os.path.join(pasta, "gep")
    os.makedirs(dados), os.makedirs(gep)
    porta = porta_livre()
    env = dict(os.environ, PYTHONUTF8="1", LAB_DADOS=dados, LAB_SAIDA=os.path.join(pasta, "saida"), NUCLEO_GEP_DIR=gep, LAB_PORTA=str(porta), LAB_TARO_DADOS=os.path.join(pasta, "sem_taro"),
               NUCLEO_SEM_EXPLORER="1")
    log = open(os.path.join(pasta, "servidor.log"), "w", encoding="utf-8")
    srv = subprocess.Popen([PY_SERVIDOR, "-I", os.path.join(RAIZ, "main.py"), "--sem-janela"], cwd=RAIZ, env=env, stdout=log, stderr=log)
    os.makedirs(SAIDA_PRINTS, exist_ok=True)
    try:
        for _ in range(60):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{porta}/api/ping", timeout=2)
                break
            except Exception:
                time.sleep(0.5)
        else:
            raise RuntimeError("servidor não subiu")
        with sync_playwright() as p:
            nav = p.chromium.launch()
            for (W, H) in ((1440, 900), (1024, 680), (915, 412), (844, 390), (740, 360), (667, 375)):     # os quatro últimos: celular deitado (toque)
                if W < 1000:
                    pg = nav.new_context(viewport={"width": W, "height": H}, is_mobile=True, has_touch=True).new_page()
                else:
                    pg = nav.new_page(viewport={"width": W, "height": H})
                erros = []
                pg.on("pageerror", lambda e: erros.append(str(e)))
                pg.goto(f"http://127.0.0.1:{porta}/")
                pg.wait_for_function("typeof S !== 'undefined' && S.inicio && typeof Tour !== 'undefined'")
                janela = {"largura": W, "altura": H, "tours": {}}
                nomes = pg.evaluate("Tour.lista()")
                for nome in nomes:
                    faltam = pg.evaluate(f"Tour.verificar('{nome}')")
                    n = pg.evaluate(f"Tour.lista() && 0") or 0
                    problemas = []
                    if faltam:
                        problemas.append({"alvo_nao_achado": faltam})
                    pg.evaluate("irPara('inicio')")
                    time.sleep(0.6)
                    pg.evaluate(f"Tour.iniciar('{nome}')")
                    pg.wait_for_selector(".tour-bal", timeout=8000)
                    total = int(pg.evaluate("document.querySelector('.tour-meta').textContent.split(' de ').pop()"))
                    for i in range(total):
                        pg.wait_for_function(f"document.querySelector('.tour-meta') && document.querySelector('.tour-meta').textContent.includes('passo {i + 1} de')", timeout=10000)
                        time.sleep(0.45)
                        d = pg.evaluate("""() => {
                            const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return {left: b.left, top: b.top, right: b.right, bottom: b.bottom, w: b.width, h: b.height}; };
                            const foco = document.querySelector('.tour-foco');
                            return {bal: r(document.querySelector('.tour-bal')), foco: r(foco), sem: foco.classList.contains('sem'), seta: getComputedStyle(document.querySelector('.tour-seta')).display,
                                    titulo: (document.querySelector('.tour-bal h3') || {}).textContent, voltar_off: [...document.querySelectorAll('.tour-bal button')].find(b => b.textContent === 'Voltar').disabled,
                                    capa: !!document.querySelector('.tour-capa'), vw: innerWidth, vh: innerHeight};
                        }""")
                        b, f = d["bal"], d["foco"]
                        if b["left"] < 0 or b["top"] < 0 or b["right"] > d["vw"] + 0.5 or b["bottom"] > d["vh"] + 0.5:
                            problemas.append({"passo": i + 1, "titulo": d["titulo"], "balao_fora_da_janela": b})
                        if not d["sem"]:
                            alvo = {"left": f["left"] + 6, "top": f["top"] + 6, "right": f["right"] - 6, "bottom": f["bottom"] - 6}
                            area = max(1, (alvo["right"] - alvo["left"]) * (alvo["bottom"] - alvo["top"]))
                            grande = W < 1000 and (f["w"] * f["h"]) > 0.25 * d["vw"] * d["vh"]      # alvo enorme numa janela pequena: não dá para não cobrir nada; só não pode cobrir quase tudo
                            if interseccao(b, alvo) / area > (0.45 if grande else 0.02):
                                problemas.append({"passo": i + 1, "titulo": d["titulo"], "balao_cobre_o_alvo": round(interseccao(b, alvo) / area, 3), "bal": b, "foco": f})
                            if d["seta"] == "none":
                                problemas.append({"passo": i + 1, "titulo": d["titulo"], "sem_seta": True})
                        if (i == 0) != d["voltar_off"]:
                            problemas.append({"passo": i + 1, "voltar_errado": True})
                        if W < 1000:                                  # no toque os botões do balão precisam ter tamanho de dedo
                            menor = pg.evaluate("Math.min(...[...document.querySelectorAll('.tour-bal button')].map(b => b.getBoundingClientRect().height))")
                            if menor < 36:
                                problemas.append({"passo": i + 1, "titulo": d["titulo"], "botao_pequeno_para_o_dedo": menor})
                        if not d["capa"]:
                            problemas.append({"passo": i + 1, "sem_capa_que_trava_o_fundo": True})
                        if i == 1 and W == 1440:
                            pg.screenshot(path=os.path.join(SAIDA_PRINTS, f"tour_{nome}_passo2.png"))
                        if i == 0 and W == 1440:
                            pg.screenshot(path=os.path.join(SAIDA_PRINTS, f"tour_{nome}_passo1.png"))
                        if i < total - 1:
                            pg.keyboard.press("ArrowRight")
                    # volta um passo e sai com Esc
                    pg.keyboard.press("ArrowLeft")
                    pg.wait_for_function(f"document.querySelector('.tour-meta').textContent.includes('passo {total - 1} de')", timeout=10000)
                    pg.keyboard.press("Escape")
                    time.sleep(0.3)
                    resto = pg.evaluate("document.querySelectorAll('.tour-bal, .tour-foco, .tour-seta, .tour-capa').length")
                    if resto:
                        problemas.append({"resto_na_tela_depois_do_Esc": resto})
                    # termina de verdade (último passo, Enter) e confere "visto"
                    pg.evaluate("irPara('inicio')")
                    pg.evaluate(f"Tour.iniciar('{nome}', {total - 1})")
                    pg.wait_for_selector(".tour-bal")
                    time.sleep(0.5)
                    pg.keyboard.press("Enter")
                    time.sleep(0.3)
                    if not pg.evaluate(f"Tour.visto('{nome}')") or pg.evaluate("document.querySelectorAll('.tour-bal').length"):
                        problemas.append({"nao_marcou_visto_ou_nao_fechou": True})
                    janela["tours"][nome] = {"passos": total, "problemas": problemas}
                    for pr in problemas:
                        RES["falhas"].append({"janela": f"{W}x{H}", "tour": nome, **pr})
                # botões: o do alto e os da Instrução funcionam; o manual abre (em teste só devolve o caminho)
                pg.evaluate("irPara('ajuda')")
                time.sleep(0.5)
                ok_botoes = pg.evaluate("['bTour','ajTour1','ajTour2','ajTour3','ajTour4'" + ("" if W < 1000 else ",'ajManual'") + "].every(id => !!document.getElementById(id))")
                janela["botoes_ok"] = ok_botoes
                if not ok_botoes:
                    RES["falhas"].append({"janela": f"{W}x{H}", "botoes_ausentes": True})
                janela["erros_de_pagina"] = erros[:5]
                if erros:
                    RES["falhas"].append({"janela": f"{W}x{H}", "erros_de_pagina": erros[:3]})
                RES["janelas"].append(janela)
                pg.close()
            nav.close()
    finally:
        srv.terminate()
        try:
            srv.wait(10)
        except Exception:
            srv.kill()
        log.close()
        shutil.rmtree(pasta, ignore_errors=True)
    RES["tudo_passou"] = not RES["falhas"]
    RES["total_de_passos_conferidos"] = sum(t["passos"] for j in RES["janelas"] for t in j["tours"].values())
    with open(os.path.join(AQUI, "resultado_bancada_tour.json"), "w", encoding="utf-8") as f:
        json.dump(RES, f, ensure_ascii=False, indent=1)
    print("TUDO PASSOU" if RES["tudo_passou"] else "FALHAS:", json.dumps(RES["falhas"], ensure_ascii=False)[:1500], "| passos conferidos:", RES["total_de_passos_conferidos"])
    return 0 if RES["tudo_passou"] else 1


if __name__ == "__main__":
    sys.exit(main())
