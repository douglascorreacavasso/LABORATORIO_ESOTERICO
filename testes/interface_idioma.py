"""Real browser checks for language preference, lessons and control guides."""
import json, os, socket, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]

def main():
    with tempfile.TemporaryDirectory(prefix='lab-i18n-') as tmp:
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]
        url=f'http://127.0.0.1:{port}'
        env=dict(os.environ,LAB_PORTA=str(port),LAB_DADOS=tmp+'/dados',LAB_SAIDA=tmp+'/saida',LAB_GEP_EXTERNO='0')
        proc=subprocess.Popen([sys.executable,str(ROOT/'main.py'),'--sem-janela'],cwd=ROOT,env=env)
        checks=[]
        try:
            for _ in range(100):
                try:
                    with urllib.request.urlopen(url+'/health',timeout=1):break
                except OSError:time.sleep(.1)
            else:raise RuntimeError('server unavailable')
            with sync_playwright() as p:
                b=p.chromium.launch()
                for width,height in [(1440,900),(390,844),(844,390)]:
                    page=b.new_page(viewport={'width':width,'height':height})
                    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
                    page.on('dialog',lambda d:d.accept())
                    page.goto(url)
                    expect(page.locator('#fM')).to_be_visible()
                    expect(page.locator('html')).to_have_attribute('lang','pt-BR')
                    expect(page.locator('#bAula')).to_have_text('Modo aula')
                    page.locator('#labIdioma').select_option('en')
                    expect(page.locator('html')).to_have_attribute('lang','en')
                    expect(page.locator('#bAula')).to_have_text('Lesson mode')
                    expect(page.locator('#bTour')).to_have_text('How does it work?')
                    expect(page.locator('#fM')).to_be_visible()
                    expect(page.locator('#aba-inicio')).to_be_visible()
                    # Translated text must not become the value submitted to the engine.
                    expect(page.locator('#fCans option[value="descansado"]')).to_have_text('rested')
                    expect(page.locator('#fCans option[value="exausto"]')).to_have_text('exhausted')
                    page.locator('#fCans').select_option('descansado')
                    expect(page.locator('#fCans')).to_have_value('descansado')
                    page.locator('#fHip').fill('Nome')
                    page.locator('#bTour').click()
                    expect(page.locator('#eduTitulo')).to_have_text('How does it work?')
                    expect(page.locator('[data-curso]')).to_have_count(13)
                    courses=page.evaluate('window.LabCursos.map(c=>({id:c.id,controls:c.controles.length,title:c.titulo}))')
                    for course in courses:
                        page.locator('[data-curso="'+course['id']+'"]').click()
                        expect(page.locator('#eduTitulo')).to_have_text(course['title'])
                        expect(page.locator('#eduDetalhado')).to_be_visible()
                        expect(page.locator('#eduCorpo ol').last.locator('li')).to_have_count(course['controls'])
                        page.locator('#eduVoltar').click()
                    page.locator('#eduFechar').click()
                    expect(page.locator('#fHip')).to_have_value('Nome')
                    page.locator('#bAula').click()
                    page.locator('[data-curso="inicio"]').click()
                    page.locator('#eduLer').click()
                    page.locator('[data-op="0"]').click()
                    expect(page.locator('.edu-feedback')).to_contain_text('Not yet')
                    page.locator('[data-op="1"]').click()
                    expect(page.locator('.edu-feedback')).to_contain_text('Correct')
                    page.locator('#eduAvancar').click()
                    page.locator('[data-op="0"]').click()
                    page.locator('#eduAvancar').click()
                    page.locator('[data-num="0"]').fill('10')
                    page.locator('[data-num="1"]').fill('20')
                    page.locator('#eduCorrigir').click()
                    page.locator('#eduFim').click()
                    expect(page.locator('#eduCorpo')).to_contain_text('80 XP')
                    page.locator('#eduFechar').click()
                    page.reload()
                    expect(page.locator('#fM')).to_be_visible()
                    expect(page.locator('html')).to_have_attribute('lang','en')
                    page.locator('#bAula').click()
                    expect(page.locator('.edu-metrics')).to_contain_text('80')
                    page.locator('#eduFechar').click()
                    page.locator('#bTour').click()
                    page.locator('[data-curso="inicio"]').click()
                    page.locator('#eduDetalhado').click()
                    expect(page.locator('.tour-meta')).to_contain_text('step 1')
                    expect(page.locator('.tour-bal h3')).to_have_text('Profile')
                    page.locator('.tour-bal button.principal').click()
                    expect(page.locator('.tour-meta')).to_contain_text('step 2')
                    page.keyboard.press('Escape')
                    page.locator('#bTour').click()
                    page.locator('[data-curso="inicio"]').click()
                    page.locator('#eduBusca').fill('Fatigue')
                    idx=page.evaluate("window.LabCursos.find(c=>c.id==='inicio').controles.findIndex(c=>c.alvo==='#fCans')")
                    assert idx>=0
                    selected=page.locator(f'[data-edu-passo="{idx}"]')
                    expect(selected).to_be_visible()
                    selected.click()
                    expect(page.locator('.tour-meta')).to_contain_text(f'step {idx+1}')
                    expect(page.locator('.tour-bal h3')).to_contain_text('Fatigue')
                    page.keyboard.press('Escape')
                    # Use the actual symbolic tabs, not an isolated HTML copy.
                    page.evaluate("irPara('simbolos')")
                    page.locator('#subSim [data-s="runas"]').click()
                    expect(page.locator('.rn-ficha')).to_have_count(24)
                    expect(page.locator('.rn-ficha').first).to_contain_text('wealth in circulation')
                    page.locator('#subSim [data-s="iching"]').click()
                    page.locator('#aba-simbolos details summary').last.click()
                    expect(page.locator('#icLista tr')).to_have_count(65)
                    expect(page.locator('#icLista')).to_contain_text('The Creative')
                    expect(page.locator('#icLista')).to_contain_text('Before completion')
                    page.locator('#labIdioma').select_option('pt-BR')
                    expect(page.locator('html')).to_have_attribute('lang','pt-BR')
                    page.locator('#bAula').click()
                    expect(page.locator('.edu-metrics')).to_contain_text('80')
                    page.locator('#eduFechar').click()
                    assert not errors, errors
                    checks.append({'viewport':[width,height],'modules':len(courses),'controls':sum(c['controls'] for c in courses),'locale_switch':True,'progress_preserved':True,'tour_advanced':True})
                    page.close()
                b.close()
            out={'ok':True,'checks':checks}
            (ROOT/'relatorios/interface-i18n-ci.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
            print(json.dumps(out))
        finally:proc.terminate();proc.wait(timeout=10)
if __name__=='__main__':main()
