# -*- coding: utf-8 -*-
"""Prints extras do celular: passo a passo no celular deitado e o painel "Usar no celular" no PC (com o QR). Claude, 06/12/2026."""
import json
import os
import time

from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "prints_celular")
PIN = json.load(open(os.path.join(os.environ["TEMP"], "lab_teste", "dados", "_celular.json"), encoding="utf-8"))["pin"]
with sync_playwright() as p:
    nav = p.chromium.launch()
    ctx = nav.new_context(viewport={"width": 844, "height": 390}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.goto("http://127.0.0.1:48875/entrar")
    pg.fill("input[name=pin]", PIN)
    pg.click("button")
    pg.wait_for_url("http://127.0.0.1:48875/")
    pg.wait_for_function("typeof S !== 'undefined' && S.inicio && typeof Tour !== 'undefined'")
    pg.evaluate("irPara('mesa')")
    time.sleep(0.8)
    pg.evaluate("Tour.iniciar('mesa', 1)")
    pg.wait_for_selector(".tour-bal")
    time.sleep(0.8)
    pg.screenshot(path=os.path.join(SAIDA, "844x390_11_passo_a_passo.png"))
    pg.keyboard.press("Escape")
    pg.evaluate("irPara('simbolos')")
    time.sleep(0.8)
    pg.evaluate("document.querySelector('#icBtn').click()")
    time.sleep(1.2)
    pg.screenshot(path=os.path.join(SAIDA, "844x390_12_iching.png"))
    ctx.close()
    pc = nav.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
    pc.goto("http://127.0.0.1:47875/")
    pc.wait_for_function("typeof S !== 'undefined' && S.inicio")
    pc.evaluate("irPara('ajuda')")
    pc.wait_for_selector("#boxCelular .celular-qr", timeout=8000)
    time.sleep(0.8)
    pc.locator("#boxCelular").screenshot(path=os.path.join(SAIDA, "pc_usar_no_celular.png"))
    nav.close()
print("ok")
