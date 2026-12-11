"""Teste de UI em Chromium. --inline usa documento injetado e ponte HTTP para ambientes que bloqueiam navegação. Não simula armazenamento persistente real nesse modo."""
import argparse, json, os, re, socket, subprocess, sys, tempfile, time, urllib.request, urllib.error
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--inline',action='store_true');parser.add_argument('--saida',default='relatorios/interface_v14.json');args=parser.parse_args()
    results=[]
    with tempfile.TemporaryDirectory() as tmp:
        with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
        url=f'http://127.0.0.1:{port}'
        env=dict(os.environ,LAB_PORTA=str(port),LAB_DADOS=tmp+'/dados',LAB_SAIDA=tmp+'/saida',LAB_GEP_EXTERNO='0',CELULAR_PORTA='0')
        with open(tmp+'/server.log','w',encoding='utf-8') as log:
            proc=subprocess.Popen([sys.executable,str(ROOT/'main.py'),'--sem-janela'],cwd=ROOT,env=env,stdout=log,stderr=log)
            try:
                for _ in range(100):
                    try:urllib.request.urlopen(url+'/api/ping',timeout=1);break
                    except OSError:time.sleep(.1)
                else:raise RuntimeError('Servidor não iniciou')
                def request(path,raw):
                    try:
                        with urllib.request.urlopen(urllib.request.Request(url+path,data=raw.encode() if raw else None,headers={'Content-Type':'application/json'}),timeout=15) as r:return {'status':r.status,'body':r.read().decode()}
                    except urllib.error.HTTPError as e:return {'status':e.code,'body':e.read().decode()}
                with sync_playwright() as p:
                    executable=os.getenv('LAB_CHROMIUM') or ('/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None)
                    browser=p.chromium.launch(executable_path=executable,args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'])
                    for w,h in [(1440,900),(1024,680),(390,844),(320,568),(844,390)]:
                        page=browser.new_page(viewport={'width':w,'height':h}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
                        if args.inline:
                            page.expose_function('labRequest',request)
                            html=(ROOT/'web/index.html').read_text(encoding="utf-8");scripts=re.findall(r'<script src="([^"]+)"',html)
                            html=re.sub(r'<script src="[^"]+"></script>','',html)
                            html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (ROOT/'web'/m[1]).read_text(encoding="utf-8")+'</style>',html)
                            page.set_content(html)
                            page.evaluate('''()=>{const make=()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}};Object.defineProperty(window,'localStorage',{value:make()});Object.defineProperty(window,'sessionStorage',{value:make()});window.fetch=async(path,opts={})=>{const r=await labRequest(path,opts.body||'');return {ok:r.status>=200&&r.status<300,status:r.status,json:async()=>JSON.parse(r.body)}}}''')
                            for script in scripts:page.add_script_tag(content=(ROOT/'web'/script).read_text(encoding="utf-8"))
                        else:page.goto(url)
                        page.wait_for_selector('#fM',timeout=15000)
                        checks=[]
                        def check(label,condition):
                            assert condition,(w,h,label);checks.append(label)
                        check('abertura direta normal',page.locator('#aba-inicio').is_visible() and not page.locator('#labEducacao').is_visible())
                        check('dois botoes visiveis',page.locator('#bTour').is_visible() and page.locator('#bAula').is_visible())
                        page.locator('#bCelular').wait_for(state='visible')
                        page.locator('#bCelular').click()
                        page.locator('#alternarCelular').wait_for()
                        check('painel de conexao opcional',page.locator('#labCelular').is_visible())
                        page.locator('#alternarCelular').click()
                        page.locator('.celular-pin').wait_for()
                        check('PIN real', 'PIN:' in page.locator('.celular-pin').inner_text())
                        page.locator('#alternarCelular').click()
                        page.wait_for_function("document.querySelector('#alternarCelular')?.textContent.includes('Ativar')")
                        page.locator('#celularFechar').click()
                        check('retorno ao programa',page.locator('#aba-inicio').is_visible())
                        check('sem aula na navegacao normal',not page.locator('#abas [data-aba="ajuda"]').is_visible() and page.locator('#navCompacta option[value="ajuda"]').count()==0)
                        check('cabecalho sem sobreposicao',page.evaluate('''()=>{const es=['#bTour','#bAula','#bCelular','#perfil','#bLetra'].map(s=>document.querySelector(s).getBoundingClientRect());return es.every(r=>r.left>=0&&r.right<=innerWidth+1)&&es.every((a,i)=>es.every((b,j)=>i===j||Math.min(a.right,b.right)<=Math.max(a.left,b.left)+1||Math.min(a.bottom,b.bottom)<=Math.max(a.top,b.top)+1))}'''))
                        page.locator('#fHip').fill('rascunho preservado');page.locator('#bTour').click();check('guia 13 areas',page.locator('[data-curso]').count()==13);page.locator('#eduAtual').click();check('guia contextual',page.locator('#eduTitulo').inner_text()=='Primeiros passos');page.locator('#eduFechar').click();check('rascunho intacto',page.locator('#fHip').input_value()=='rascunho preservado')
                        page.locator('#bAula').click();check('aula separada 13 areas',page.locator('[data-curso]').count()==13);check('dialogo dentro da tela',page.evaluate('''()=>{const r=document.querySelector('#labEducacao').getBoundingClientRect();return r.left>=0&&r.right<=innerWidth+1&&r.top>=0&&r.bottom<=innerHeight+1}'''))
                        page.locator('[data-curso="inicio"]').click();page.locator('#eduLer').click();page.locator('[data-op="0"]').click();check('erro explica', 'Ainda não' in page.locator('.edu-feedback').inner_text());page.locator('[data-op="1"]').click();page.locator('#eduAvancar').click();page.locator('[data-op="0"]').click();page.locator('#eduAvancar').click();page.locator('[data-num="0"]').fill('9');page.locator('[data-num="1"]').fill('20');page.locator('#eduCorrigir').click();check('pratica invalida rejeitada','Ainda não' in page.locator('.edu-feedback').inner_text());page.locator('[data-num="0"]').fill('10');page.locator('#eduCorrigir').click();page.locator('#eduFim').click();check('80 XP', '80 XP' in page.locator('#eduCorpo').inner_text());page.locator('#eduCatalogo').click();page.locator('[data-curso="inicio"]').click();page.locator('#eduLer').click();page.locator('[data-op="1"]').click();page.locator('#eduAvancar').click();page.locator('[data-op="0"]').click();page.locator('#eduAvancar').click();page.locator('[data-num="0"]').fill('10');page.locator('[data-num="1"]').fill('20');page.locator('#eduCorrigir').click();page.locator('#eduFim').click();check('sem XP duplicado','80 XP' in page.locator('#eduCorpo').inner_text());page.keyboard.press('Escape');check('retorno sem perder rascunho',not page.locator('#labEducacao').is_visible() and page.locator('#fHip').input_value()=='rascunho preservado');page.locator('#bAula').click();check('progresso reaberto','80' in page.locator('.edu-metrics').inner_text());page.locator('#eduFechar').click()
                        if w==1440:
                            page.keyboard.press('F1');check('F1 abre guia opcional',page.locator('#eduTitulo').inner_text()=='Como funciona?');page.keyboard.press('Escape')
                            catalog=page.evaluate('window.LabCursos');page.locator('#bAula').click()
                            for c in catalog:
                                if c['id']=='inicio':continue
                                page.locator('[data-curso="'+c['id']+'"]').click();page.locator('#eduLer').click()
                                for q in c['questoes']:
                                    page.locator('[data-op="'+str(q[2])+'"]').click();page.locator('#eduAvancar').click()
                                practice=c['pratica'];nums={'dado':[10],'media':[.6],'setores':[20],'contas':[2]};pick={'condicoes':0,'sigilos':1,'blocos':1,'aprendizado':2,'historico-local':0}
                                if practice in nums:
                                    for i,x in enumerate(nums[practice]):page.locator('[data-num="'+str(i)+'"]').fill(str(x))
                                elif practice in pick:page.locator('[data-pick="'+str(pick[practice])+'"]').click()
                                elif practice=='ordem':
                                    for i in range(4):page.locator('[data-seq="'+str(i)+'"]').click()
                                else:
                                    for i in range(6 if practice=='linhas' else 3):page.locator('[data-mark="'+str(i)+'"]').click()
                                page.locator('#eduCorrigir').click();check('pratica '+c['id'],page.locator('#eduFim').is_visible());page.locator('#eduFim').click();page.locator('#eduCatalogo').click()
                            check('13 aulas completas e 1040 XP','1040' in page.locator('.edu-metrics').inner_text() and '52/52' in page.locator('.edu-metrics').inner_text());page.locator('#eduFechar').click()
                        if not args.inline:
                            xp=1040 if w==1440 else 80
                            page.reload();page.wait_for_selector('#fM',timeout=15000)
                            page.locator('#bAula').click()
                            check('XP persistente apos reload',str(xp) in page.locator('.edu-metrics').inner_text())
                            page.locator('#eduFechar').click()
                        check('sem erro JS',not errors)
                        if w in [1440,390]:page.screenshot(path=str(ROOT/'relatorios'/f'rc3-normal{w}.png'));page.locator('#bAula').click();page.screenshot(path=str(ROOT/'relatorios'/f'rc3-aula{w}.png'));page.locator('#eduFechar').click()
                        results.append({'viewport':[w,h],'checks':checks,'erros':errors});page.close()
                    browser.close()
                out={'modo':'DOM Chromium injetado + HTTP real via ponte; armazenamento em memória' if args.inline else 'navegação HTTP real + armazenamento do navegador','janelas':results,'total':sum(len(x['checks']) for x in results),'ok':True};(ROOT/args.saida).write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(out,ensure_ascii=False))
            finally:proc.terminate();proc.wait(timeout=10)
if __name__=='__main__':main()
