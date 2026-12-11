"""Cenários de propriedades do motor, não ciclos de edição por agentes IA."""
import argparse,json,math,random,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lab.experimentos import novo,responder,publico,selo,wilson,MODALIDADES

def executar(n,seed):
    rng=random.Random(seed);c={};t=time.monotonic()
    def chk(nome,ok):
        c[nome]=c.get(nome,0)+1
        if not ok:raise AssertionError(f'{nome} ciclo {i}')
    for i in range(n):
        modo=rng.choice(list(MODALIDADES));m=len(MODALIDADES[modo]);x=novo(modo,10,'Hipótese de teste',rng.randrange);v=publico(x,True)
        chk('ocultacao',not any(k in v for k in ('revelacao','acertos','p_valor','sal','alvos','controle')))
        e=rng.randrange(m);conf=rng.randrange(101);chk('primeira_resposta',responder(x,0,e,conf) and len(x['respostas'])==1)
        chk('idempotencia',not responder(x,0,e,conf) and len(x['respostas'])==1)
        try:responder(x,0,(e+1)%m,conf);rejeitou=False
        except ValueError:rejeitou=True
        chk('rejeita_alteracao',rejeitou)
        try:responder(x,2,e,conf);rejeitou=False
        except ValueError:rejeitou=True
        chk('rejeita_salto',rejeitou)
        if i%2:
            for j in range(1,10):responder(x,j,rng.randrange(m),rng.randrange(101))
            v=publico(x,True);k=v['acertos'];ref=sum(math.comb(10,j)*(1/m)**j*(1-1/m)**(10-j) for j in range(k,11))
            chk('binomial_referencia',abs(v['p_valor']-ref)<1e-12 and v['estado']=='completo')
        else:
            x['estado']='incompleto';v=publico(x,True);chk('sem_inferencia_parcial',v['p_valor'] is None)
        r=v['revelacao'];chk('selo',v['selo']==selo(v['plano'],r['alvos'],r['controle'],r['sal']))
        chk('controle_e_calibracao',v['controle_acertos']==sum(a==b for a,b in zip(r['controle'][:v['feitas']],r['alvos'])) and 0<=v['brier']<=1)
        nn=rng.randrange(1,10001);kk=rng.randrange(nn+1);lo,hi=wilson(kk,nn);chk('wilson_limites',0<=lo<=kk/nn+1e-14 and kk/nn<=hi+1e-14 and hi<=1)
    return {'ciclos':n,'seed':seed,'verificacoes':sum(c.values()),'por_bancada':c,'falhas':0,'segundos':round(time.monotonic()-t,3),'escopo':'propriedades do motor experimental; não são agentes de IA nem auditoria visual'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--ciclos',type=int,default=100000);p.add_argument('--seed',type=int,default=1302026);p.add_argument('--saida',default='relatorios/ciclos_v13.json');a=p.parse_args();r=executar(a.ciclos,a.seed);Path(a.saida).write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(r,ensure_ascii=False))
