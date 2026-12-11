# -*- coding: utf-8 -*-
"""Tira os prints do Laboratório NO CELULAR (emulação de celular com toque, pela porta do celular, com PIN). Claude, 06/12/2026.
Uso: python capturar_celular.py [largura altura] [escala]   (servidor de teste na 47875 e acesso do celular na 48875 com PIN; ver testes\subir_servidor_teste.ps1, que sobe com --celular)"""
import json
import os
import sys
import time

from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "prints_celular")
os.makedirs(SAIDA, exist_ok=True)
PIN = json.load(open(os.path.join(os.environ["TEMP"], "lab_teste", "dados", "_celular.json"), encoding="utf-8"))["pin"]
URL = "http://127.0.0.1:48875/"
ABAS = [("inicio", "01_inicio"), ("mesa", "02_mesa"), ("simples", "03_zener"), ("precisao", "04_precisao"), ("condicoes", "05_condicoes"), ("contas", "06_contas"),
        ("simbolos", "07_simbolos"), ("blocos", "08_blocos"), ("aprendizado", "09_aprendizado"), ("ajuda", "10_instrucao")]


def main():
    W, H = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (844, 390)
    esc = float(sys.argv[3]) if len(sys.argv) > 3 else 1
    pref = f"{W}x{H}_"
    with sync_playwright() as p:
        nav = p.chromium.launch()
        ctx = nav.new_context(viewport={"width": W, "height": H}, device_scale_factor=esc, is_mobile=True, has_touch=True,
                              user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Mobile Safari/537.36")
        pg = ctx.new_page()
        erros = []
        pg.on("pageerror", lambda e: erros.append(str(e)))
        pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
        pg.goto(URL + "entrar")
        pg.fill("input[name=pin]", PIN)
        pg.click("button")
        pg.wait_for_url(URL)
        pg.wait_for_selector("#abas")
        time.sleep(1)
        for aba, nome in ABAS:
            pg.evaluate(f"irPara('{aba}')")
            time.sleep(0.9)
            pg.screenshot(path=os.path.join(SAIDA, pref + nome + ".png"), full_page=False)
        print("erros de página:", erros)
        nav.close()


if __name__ == "__main__":
    main()
