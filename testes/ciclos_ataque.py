"""Bancadas automatizadas, reproduzíveis, não agentes de IA independentes.
Cada ciclo executa um conjunto de invariantes em dados variados. As falhas são registradas e a saída é não zero. Não modifica o código durante a execução.
"""
import argparse,datetime,hashlib,json,math,random,sys,time,xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lab import estatistica as E, formatos as F, contas as C, entrada as I, simbolos as S, treino_local as T, sigilos_mesa as SG

def executar(n,seed):
    rnd=random.Random(seed); counts=Counter(); failures=[]; falhas=0; inicio=time.perf_counter(); tecs=list(C.tecnicas().values()); ordens=list(F.ORDENS); datas=datetime.date(1996,3,11); expected=list(range(1,61)); formats=[f for f in F.FORMATOS if f!='dispersao'];
    def check(nome,fn,i):
        nonlocal falhas
        counts[nome]+=1
        try:
            if not fn():raise AssertionError('invariante violada')
        except Exception as e:
            falhas+=1
            if len(failures)<100:failures.append({'ciclo':i,'bancada':nome,'erro':repr(e)})
    for i in range(1,n+1):
        m=rnd.randint(1,60); c=rnd.randint(1,3094); dia=datas+datetime.timedelta(days=c*3); seed2=rnd.randrange(10**9); t=rnd.choice(tecs); op=rnd.choice(ordens); pmf=E.pmf_jogo(m); l=rnd.randint(0,6); k=rnd.randrange(1,1001)
        check('probabilidade_normalizacao',lambda:abs(sum(pmf)-1)<1e-12 and min(pmf)>=0,i)
        check('probabilidade_media',lambda:abs(sum(j*v for j,v in enumerate(pmf))-E.esperado_jogo(m))<1e-11,i)
        check('probabilidade_caudas',lambda:0<=E.p_ao_menos(m,l)<=1 and abs(E.p_ao_menos(m,l)-sum(pmf[l:]))<1e-12,i)
        check('ordem_mesa',lambda:sorted(F.ordem_dezenas(op,semente=seed2))==expected,i)
        def conta():
            dz=C.aplicar(t,c,dia);return dz==sorted(set(dz)) and bool(dz) and all(1<=x<=60 for x in dz)
        check('regras_tecnicas',conta,i)
        check('entrada_limites',lambda:I.inteiro(str(k),'teste',minimo=1,maximo=1000)==k,i)
        def invalidos():
            try:I.real(rnd.choice(['NaN','inf','-inf',True,{},[]]),minimo=0,maximo=100)
            except ValueError:return True
            return False
        check('entrada_adversarial',invalidos,i)
        vals=[rnd.choice((6,7,8,9)) for _ in range(6)]
        check('iching',lambda:1<=S.consulta_iching(vals)['primario']['numero']<=64,i)
        al=rnd.choice(T.TIPOS['zener']['opcoes']); salt=f'{seed2:09d}-{i}'
        check('selo_integridade',lambda:T.impressao('b',i,al,salt)==T.impressao('b',i,al,salt) and T.impressao('b',i,al,salt)!=T.impressao('b',i,al,salt+'x'),i)
        check('variancia_zero',lambda:E.p_soma_mista({60:k+301},6*(k+301))[:2]==(1.,1.),i)
        if i%100==0:
            f=rnd.choice(formats)
            check('geometria_mesa',lambda:len(set(F.posicoes(f)['pontos']))==60 and F.posicoes(f)['raio']>0,i)
            def svg():
                d={'frase':'Teste de bancada '+''.join(rnd.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ',k=8)), 'metodo':rnd.choice(['letras','roda','kamea']),'semente':i%10000}
                a=SG.gerar(d);b=SG.gerar(d);return a['assinatura']==b['assinatura'] and ET.fromstring(a['svg']).tag.endswith('svg')
            check('svg_sigilos',svg,i)
    return {'tipo':'ciclos automatizados de invariantes; não são rodadas de agentes IA com edição por ciclo','seed':seed,'ciclos_executados':n,'verificacoes':sum(counts.values()),'por_bancada':dict(counts),'falhas':falhas,'amostras_falhas':failures,'duracao_segundos':round(time.perf_counter()-inicio,2),'ok':falhas==0}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--ciclos',type=int,default=100000);p.add_argument('--seed',type=int,default=20261211);p.add_argument('--saida',default='relatorios/ciclos.json');a=p.parse_args();r=executar(a.ciclos,a.seed);Path(a.saida).parent.mkdir(parents=True,exist_ok=True);Path(a.saida).write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(r,ensure_ascii=False));sys.exit(0 if r['ok'] else 1)
