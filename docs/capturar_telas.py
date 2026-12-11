# -*- coding: utf-8 -*-
"""Tira os prints de cada tela do Laboratório (servidor de TESTE com dados de demonstração, ver testes\\popular_demonstracao.py). Claude, 01/12/2026.
Uso: python capturar_telas.py [porta]   (Playwright + Chromium; escala 2 para ficar nítido no documento)"""
import os
import sys
import time

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

PORTA = int(sys.argv[1]) if len(sys.argv) > 1 else 47875
AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "prints")
os.makedirs(SAIDA, exist_ok=True)
URL = f"http://127.0.0.1:{PORTA}/"


def main():
    feitos = []
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pg = nav.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        erros = []
        pg.on("pageerror", lambda e: erros.append(str(e)))
        pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
        pg.goto(URL)
        pg.wait_for_function("typeof S !== 'undefined' && S.inicio")

        def shot(nome, cheia=False, elemento=None):
            time.sleep(0.5)
            c = os.path.join(SAIDA, nome + ".png")
            if elemento:
                pg.locator(elemento).screenshot(path=c)
            else:
                pg.screenshot(path=c, full_page=cheia)
            feitos.append(nome)

        def ir(aba):
            pg.evaluate(f"irPara('{aba}')")
            time.sleep(0.9)

        ir("inicio")
        shot("01_inicio", cheia=True)

        # mesa no jeito da tela original
        ir("mesa")
        pg.evaluate("S.formato='grade'; S.ordem='natural'; M.lado='tecnica'; M.ladoEscolhido=true;")
        pg.evaluate("renderMesa()")
        time.sleep(1)
        pg.evaluate("aplicarNumeros('3, 14, 22, 31, 40, 59'); M.linhas.push({pontos:[0.12,0.22,0.62,0.78],cor:'#8fb3d9'}); desenharLinhas();")
        shot("02_mesa_grade_tecnica", cheia=True)

        # galeria de formatos (um recorte da matriz de cada)
        pg.evaluate("M.linhas=[]")
        pecas = []
        for fmt in ["grade", "retangulo", "circulo3", "hexagono", "pentagono", "quadrado_fixo", "hexagonal", "piramide", "diamante", "espiral", "fibo", "cruz", "onda", "ampulheta", "triangulo", "circulo", "aneis", "piramide_inv", "dispersao"]:
            pg.evaluate(f"S.formato='{fmt}'; renderMesa()")
            time.sleep(0.8)
            pg.evaluate("M.marc=[]; aplicarNumeros('3, 14, 22, 31, 40, 59');")
            c = os.path.join(SAIDA, f"_fmt_{fmt}.png")
            pg.locator("#palco").screenshot(path=c)
            pecas.append((fmt, pg.evaluate(f"S.inicio.formatos['{fmt}']"), c))
        W, H, col = 720, 470, 3
        linhas = (len(pecas) + col - 1) // col
        folha = Image.new("RGB", (W * col, (H + 36) * linhas), (28, 33, 39))
        d = ImageDraw.Draw(folha)
        try:
            fonte = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 24)
        except Exception:
            fonte = ImageFont.load_default()
        for i, (k, nome, c) in enumerate(pecas):
            im = Image.open(c).convert("RGB")
            im.thumbnail((W - 12, H))
            x, y = (i % col) * W + 6, (i // col) * (H + 36)
            d.text((x + 4, y + 2), f"{nome}", fill=(233, 237, 242), font=fonte)
            folha.paste(im, (x, y + 34))
            os.remove(c)
        folha.save(os.path.join(SAIDA, "03_formatos_da_mesa.png"))
        feitos.append("03_formatos_da_mesa")

        pg.evaluate("S.formato='grade'; M.marc=[]; renderMesa()")
        time.sleep(1)
        pg.evaluate("aplicarNumeros('3, 14, 22, 31, 40, 59'); M.lado='chute'; renderLado();")
        time.sleep(0.8)
        shot("04_mesa_meus_chutes", cheia=True)
        pg.evaluate("M.lado='jogos'; renderLado();")
        time.sleep(0.8)
        pg.evaluate("document.querySelector('#ladoCorpo .jg').click()")
        shot("05_mesa_ultimos_jogos", cheia=True)
        pg.evaluate("M.destaque.clear(); pintar(); M.vel=0.4; reproduzir();")
        time.sleep(2.6)
        shot("06_mesa_reproduzindo", cheia=True)
        pg.evaluate("M.anim && (M.anim.parar = true)")
        time.sleep(1.2)

        # treino selado
        ir("inicio")
        pg.evaluate("document.querySelector('#fTam').value=20; document.querySelector('#fHip').value='marco melhor na grade pela manhã'")
        pg.evaluate("document.querySelector('#bIniciar').click()")
        time.sleep(1.5)
        pg.evaluate("M.marc=[]; aplicarNumeros('2, 11, 19, 27, 33, 38, 44, 49, 55, 60'); M.lado='treino'; renderLado();")
        time.sleep(0.8)
        shot("07_treino_marcando", cheia=True)
        pg.evaluate("document.querySelector('#bSelar').click()")
        time.sleep(1.5)
        shot("08_treino_revelado", cheia=True)
        pg.evaluate("api('fechar', {cansaco: 'normal'}).then(() => carregarInicio()); S.revelado=null; M.marc=[];")
        time.sleep(1.5)

        # Zener
        ir("simples")
        pg.evaluate("document.querySelector('#zIniciar').click()")
        time.sleep(1.2)
        pg.evaluate("S.simplesSel='estrela'; renderSimples()")
        shot("09_zener_escolhendo", cheia=True)
        pg.evaluate("document.querySelector('#zSelar').click()")
        time.sleep(1.2)
        shot("10_zener_revelado", cheia=True)
        pg.evaluate("api('fechar_simples', {cansaco: 'normal'}).then(() => carregarInicio()); S.tentSimples=null;")
        time.sleep(1.2)

        ir("precisao")
        shot("11_precisao", cheia=True)
        ir("condicoes")
        shot("12_condicoes", cheia=True)
        ir("contas")
        pg.evaluate("document.querySelector('#cTexto').value='Maria'; document.querySelector('#cData').value='2026-12-01'; document.querySelector('#cConc').value='3090'; document.querySelector('#bCalc').click()")
        time.sleep(1.2)
        pg.evaluate("document.querySelector('#bMedir').click()")
        pg.wait_for_function("document.querySelector('#resMedir table')", timeout=60000)
        shot("13_banco_de_contas", cheia=True)
        ir("blocos")
        pg.evaluate("document.querySelector('#aba-blocos .lin').click()")
        time.sleep(1)
        shot("14_blocos_feitos", cheia=True)
        ir("aprendizado")
        shot("15_aprendizado", cheia=True)
        ir("ajuda")
        shot("16_ajuda", cheia=True)

        # M6: módulos simbólicos
        ir("simbolos")
        pg.evaluate("document.querySelector('#icMet').value='varetas'; document.querySelector('#icBtn').click()")
        time.sleep(1.2)
        shot("17_simbolos_iching", cheia=True)
        pg.evaluate("SIM.sub='runas'; renderSimbolos()")
        time.sleep(1.2)
        pg.evaluate("document.querySelector('#rnQ').value=4; document.querySelector('#rnBtn').click(); document.querySelector('#rnTxt').value='Maria'; document.querySelector('#rnEsc').click()")
        time.sleep(1.2)
        shot("18_simbolos_runas", cheia=True)
        pg.evaluate("SIM.sub='cabala'; renderSimbolos()")
        time.sleep(1.2)
        pg.evaluate("document.querySelector('#gmTxt').value='אהבה'; document.querySelector('#gmBtn').click()")
        time.sleep(1.2)
        shot("19_simbolos_cabala", cheia=True)
        pg.evaluate("SIM.sub='sigilos'; renderSimbolos()")
        time.sleep(1.2)
        pg.evaluate("document.querySelector('#sgFrase').value='eu tenho calma e foco'; document.querySelector('#sgBtn').click()")
        time.sleep(1.2)
        shot("20_simbolos_sigilos", cheia=True)
        pg.evaluate("SIM.sub='geometria'; renderSimbolos()")
        time.sleep(1.5)
        pg.evaluate("document.querySelector('#gmForma').value='metatron'; document.querySelector('#gmGer').click()")
        time.sleep(1.2)
        shot("21_simbolos_geometria", cheia=True)

        # M5: ligação com o MCR (exporta e confere pelo núcleo do MCR)
        ir("contas")
        pg.evaluate("document.querySelector('#mcExp').click()")
        time.sleep(6)
        pg.evaluate("document.querySelector('#mcConf').click()")
        pg.wait_for_function("document.querySelector('#mcRes table')", timeout=400000)
        time.sleep(1)
        pg.evaluate("document.querySelector('.fita').style.position='static'")
        shot("22_ligacao_mcr", elemento="#boxMCR")

        # numerologia completa do ASTRAL no banco de contas
        pg.evaluate("document.querySelector('#nmNome').value='Maria da Silva'; document.querySelector('#nmNasc').value='1990-05-17'; document.querySelector('#nmHoje').value='2026-12-01'; document.querySelector('#nmCalc').click()")
        pg.wait_for_function("document.querySelector('#nmRes table')", timeout=60000)
        time.sleep(0.8)
        pg.evaluate("document.querySelector('#nmMedir').click()")
        pg.wait_for_function("document.querySelector('#nmMed table')", timeout=60000)
        time.sleep(1.5)
        shot("23_numerologia_astral", elemento="#boxNum")

        # minha técnica (combinar contas) e pausas para a vista
        pg.evaluate("document.querySelector('.fita').style.position='static'")
        pg.evaluate("for (const v of ['data','semana','hex_data']) document.querySelector('.mtB[value=' + v + ']').checked = true; document.querySelector('#mtMap').value='mesma_raiz'; document.querySelector('#mtOp').value='uniao'; document.querySelector('#mtMedir').click()")
        pg.wait_for_function("document.querySelector('#mtRes table')", timeout=120000)
        time.sleep(1)
        shot("24_minha_tecnica", elemento="#boxMinha")
        ir("condicoes")
        pg.evaluate("document.querySelector('.fita').style.position='static'")
        time.sleep(1.2)
        pg.evaluate("document.querySelector('#bPausa20').click()")
        time.sleep(2.2)
        shot("25_pausas_para_a_vista", elemento="#boxVista")
        nav.close()
    print("prints:", len(feitos), "| erros de página:", erros[:5])
    for f in feitos:
        print(" ", f)


main()
