"""Verify the actual desktop renderer, on isolated data, through the normal launch path."""
import json
import os
import socket
import tempfile
import time
import traceback
from pathlib import Path

def executar(ProgramaLab, raiz, versao, destino):
    report=Path(destino).resolve()
    checks={}
    errors=[]
    expected={'charset','title','tabs','help','aula','mobile','normal','profile','api'}
    try:
        with tempfile.TemporaryDirectory(prefix='lab-desktop-test-') as tmp:
            os.environ['LAB_DADOS']=str(Path(tmp)/'dados')
            os.environ['LAB_SAIDA']=str(Path(tmp)/'saida')
            with socket.socket() as s:
                s.bind(('127.0.0.1',0)); porta=s.getsockname()[1]
            app=ProgramaLab('laboratorio','Laboratório Esotérico',raiz,porta,versao=versao)
            def verify(window):
                try:
                    for _ in range(90):
                        try:
                            # evaluate_js usa eval(), que a CSP do servidor local proíbe; run_js executa direto.
                            raw=window.run_js("""JSON.stringify({
                                charset:document.characterSet==='UTF-8',
                                title:document.title.includes('Esotérico'),
                                tabs:document.querySelectorAll('#abas button').length>=14,
                                help:!!document.querySelector('#bTour'),
                                aula:!!document.querySelector('#bAula'),
                                mobile:!!document.querySelector('#bCelular:not([hidden])'),
                                normal:!!document.querySelector('#aba-inicio.on'),
                                profile:!!document.querySelector('#perfil')?.options.length,
                                api:!!document.querySelector('#fM')
                            })""")
                            checks.update(json.loads(raw) if isinstance(raw,str) else raw)
                            if set(checks)==expected and all(checks.values()):
                                break
                        except Exception as e:
                            if len(errors)<10: errors.append(repr(e))
                        time.sleep(.5)
                finally:
                    try: window.destroy()
                    except Exception as e: errors.append(repr(e))
            app.rodar(verificar_janela=verify)
    except Exception:
        errors.append(traceback.format_exc())
    ok=set(checks)==expected and all(checks.values()) and not any('Traceback' in e for e in errors)
    report.parent.mkdir(parents=True,exist_ok=True)
    report.write_text(json.dumps({'ok':ok,'checks':checks,'errors':errors,'version':versao,'platform':os.name},ensure_ascii=False,indent=2),encoding='utf-8')
    return 0 if ok else 1
