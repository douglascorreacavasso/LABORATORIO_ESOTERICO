"""Telas das duas mesas no celular deitado (844x390), contra o servidor de teste (testes/subir_servidor_teste.ps1). Confere também que não há rolagem lateral. Claude, 06/12/2026"""
import os
from playwright.sync_api import sync_playwright

SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prints_mesas")
os.makedirs(SAIDA, exist_ok=True)
problemas = []
with sync_playwright() as p:
    nav = p.chromium.launch()
    ctx = nav.new_context(viewport={"width": 844, "height": 390}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: problemas.append(str(e)))
    pg.goto("http://127.0.0.1:47875/")
    pg.wait_for_timeout(800)

    def conf(nome):
        pg.wait_for_timeout(600)
        sobra = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if sobra > 1:
            problemas.append(f"{nome}: rolagem lateral de {sobra}px")
        pg.screenshot(path=os.path.join(SAIDA, nome + ".png"))
        print("ok", nome, "sobra", sobra)

    pg.evaluate("irPara('sigilos')")
    pg.click("#sgmGerar")
    conf("c1_sigilos_criar")
    pg.click('#subSgm [data-s="prontos"]')
    pg.wait_for_timeout(2500)
    conf("c2_sigilos_prontos")
    pg.click('#subSgm [data-s="comparar"]')
    pg.wait_for_timeout(2500)
    conf("c3_sigilos_comparar")
    pg.evaluate("irPara('pendulo')")
    conf("c4_pendulo_graficos")
    pg.click('#subPnm [data-s="teste"]')
    conf("c5_pendulo_teste_novo")
    pg.click('#subPnm [data-s="comparar"]')
    conf("c6_pendulo_comparar")
    pg.click('#subPnm [data-s="sobre"]')
    conf("c7_pendulo_sobre")
    # alvos de toque
    peq = pg.evaluate("""() => [...document.querySelectorAll('#aba-pendulo button, #aba-sigilos button, .opc')].filter(b => b.offsetParent).map(b => { const r = b.getBoundingClientRect(); return [b.textContent.trim().slice(0, 20), Math.round(r.width), Math.round(r.height)]; }).filter(x => x[2] < 32)""")
    print("botões com altura < 32 px:", peq[:10])
    nav.close()
print("problemas:", problemas or "nenhum")
