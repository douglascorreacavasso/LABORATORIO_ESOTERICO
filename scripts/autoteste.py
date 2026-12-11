"""Autoteste de instalação. Sem alterar o perfil real."""
import json, os, socket, tempfile, threading, urllib.request
from pathlib import Path

def executar(ProgramaLab, raiz, versao, destino):
    with tempfile.TemporaryDirectory(prefix='lab-autoteste-') as tmp:
        os.environ['LAB_DADOS']=str(Path(tmp)/'dados'); os.environ['LAB_SAIDA']=str(Path(tmp)/'saida')
        with socket.socket() as s:
            s.bind(('127.0.0.1',0)); porta=s.getsockname()[1]
        prog=ProgramaLab('laboratorio','Laboratório Esotérico',raiz,porta,versao=versao)
        srv=prog.criar_servidor(); t=threading.Thread(target=srv.serve_forever,daemon=True);t.start()
        checks={}
        try:
            def get(path):
                with urllib.request.urlopen(f'http://127.0.0.1:{porta}'+path,timeout=10) as r:return r.read()
            def api(acao,**extras):
                req=urllib.request.Request(f'http://127.0.0.1:{porta}/api/lab',data=json.dumps({'acao':acao,**extras}).encode(),headers={'Content-Type':'application/json'})
                with urllib.request.urlopen(req,timeout=10) as r:return json.load(r)
            checks['html']=b'LABORAT' in get('/')
            checks['icone']=b'<svg' in get('/icon.svg') and (Path(raiz)/'assets'/'laboratorio.ico').is_file()
            checks['manual']=(Path(raiz)/'MANUAL_LABORATORIO_ESOTERICO.docx').is_file()
            i=api('inicio');checks['base']=i['dados']['concursos']>=3000;checks['treino']=i['zener_dado']
            checks['sigilo']='svg' in api('sig_gerar',dados={'frase':'teste de instalacao','metodo':'roda'})
            checks['numerologia']=api('contas_numerologia',dados={'nome':'Ana','nascimento':'2000-01-31','hoje':'2026-12-01'})['total']==7
            checks['grafo']=bool(i['aprende'])
            x=api('exp_iniciar',dados={'modalidade':'cores','n':10,'hipotese':'Autoteste local'})
            v=api('exp_ver',dados={'id':x['id']}); checks['experimento_oculto']='revelacao' not in v and 'acertos' not in v
            for j in range(10): v=api('exp_responder',dados={'id':x['id'],'indice':j,'escolha':0,'confianca':20})
            checks['experimento_concluido']=v['estado']=='completo' and v['p_valor'] is not None
        finally:srv.shutdown();srv.server_close();t.join(5)
        result={'versao':versao,'checks':checks,'ok':all(checks.values()),'ambiente':os.name}
        Path(destino).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8'); return 0 if result['ok'] else 1
