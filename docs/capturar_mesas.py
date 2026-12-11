"""Captura as telas das duas mesas novas (sigilos e pêndulo) para o manual e para o relatório. Sobe do servidor de teste (testes/subir_servidor_teste.ps1).
Rodar: C:\\Python314\\python.exe -X utf8 docs\\capturar_mesas.py   (Claude, 06/12/2026)"""
import sys, os
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "prints_mesas")
os.makedirs(SAIDA, exist_ok=True)
URL = "http://127.0.0.1:47875/"
erros = []


def foto(pg, nome, cheio=True):
    pg.evaluate("window.scrollTo(0,0)")
    pg.wait_for_timeout(200)
    pg.screenshot(path=os.path.join(SAIDA, nome + ".png"), full_page=cheio)
    print("ok", nome)


with sync_playwright() as p:
    nav = p.chromium.launch()
    pg = nav.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.goto(URL)
    pg.wait_for_timeout(800)
    # tour pode abrir sozinho na primeira vez: fecha se houver
    try:
        pg.evaluate("localStorage.setItem('lab_tour_visto','1')")
    except Exception:
        pass
    # --- sigilos
    pg.click('[data-aba="sigilos"]')
    pg.wait_for_timeout(500)
    pg.click("#sgmGerar")
    pg.wait_for_timeout(600)
    foto(pg, "01_sigilos_criar")
    pg.select_option("#sgmMet", "ponto")
    pg.click("#sgmGerar")
    pg.wait_for_timeout(600)
    foto(pg, "02_sigilos_ponto")
    pg.select_option("#sgmMet", "kamea")
    pg.click("#sgmGerar")
    pg.wait_for_timeout(600)
    foto(pg, "03_sigilos_kamea")
    pg.click('#subSgm [data-s="prontos"]')
    pg.wait_for_timeout(2500)
    foto(pg, "04_sigilos_prontos")
    pg.click('#subSgm [data-s="comparar"]')
    pg.wait_for_timeout(2500)
    foto(pg, "05_sigilos_comparar")
    pg.click('#subSgm [data-s="criar"]')
    pg.wait_for_timeout(400)
    pg.click("#sgmGerar")
    pg.wait_for_timeout(500)
    pg.click("#sgmSalvar")
    pg.wait_for_timeout(500)
    pg.click('#subSgm [data-s="biblioteca"]')
    pg.wait_for_timeout(1200)
    foto(pg, "06_sigilos_biblioteca")
    pg.click('#subSgm [data-s="fontes"]')
    pg.wait_for_timeout(400)
    foto(pg, "07_sigilos_fontes")
    # --- pêndulo
    pg.click('[data-aba="pendulo"]')
    pg.wait_for_timeout(800)
    foto(pg, "10_pendulo_graficos")
    pg.click('[data-g="alfabeto"]')
    pg.wait_for_timeout(700)
    foto(pg, "11_pendulo_alfabeto")
    pg.click('#subPnm [data-s="montar"]')
    pg.wait_for_timeout(400)
    pg.fill("#pmNome", "Minhas prioridades")
    pg.fill("#pmRot", "casa, trabalho, estudo, descanso, família")
    pg.click("#pmPrev")
    pg.wait_for_timeout(500)
    foto(pg, "12_pendulo_montar")
    pg.click("#pmSalvar")
    pg.wait_for_timeout(700)
    pg.click('#subPnm [data-s="teste"]')
    pg.wait_for_timeout(500)
    foto(pg, "13_pendulo_teste_novo")
    pg.fill("#ptTam", "5")
    pg.click("#ptIniciar")
    pg.wait_for_timeout(700)
    foto(pg, "14_pendulo_teste_tentativa")
    for i in range(5):
        pg.click("[data-p='0']")
        pg.click("#pnSelar")
        pg.wait_for_timeout(500)
        if i == 0:
            foto(pg, "15_pendulo_depois_do_palpite")
    foto(pg, "16_pendulo_resultado")
    pg.click('#subPnm [data-s="comparar"]')
    pg.wait_for_timeout(900)
    foto(pg, "17_pendulo_comparar")
    pg.click('#subPnm [data-s="sobre"]')
    pg.wait_for_timeout(400)
    foto(pg, "18_pendulo_sobre")
    # cabeçalho com 12 abas
    pg.screenshot(path=os.path.join(SAIDA, "20_cabecalho_1440.png"), clip={"x": 0, "y": 0, "width": 1440, "height": 130})
    nav.close()
print("erros de console/página:", erros if erros else "nenhum")
