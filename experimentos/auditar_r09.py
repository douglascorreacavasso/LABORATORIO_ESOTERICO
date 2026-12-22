"""Banco sintético offline, executado pelo fluxo nativo dos blocos."""
import json
import random
from lab import experimentos as exp
from lab.auditoria_confianca_r09 import extrair, ajustar, auditar
TIPO,NOVO='cores','formas'

def gerar(seed,tipo,novo):
    alvos=random.Random(seed)
    r=random.Random(seed+10000)
    b=exp.novo(tipo,40,'Fixture nula',randbelow=alvos.randrange)
    testar_aberto(b)
    for i in range(40):
        exp.responder(b,i,r.randrange(len(b['plano']['opcoes'])),r.choice((30,50,70,90) if novo else (30,50,70)))
    native=exp.publico(b)
    dados=extrair(b)
    assert all(dados[3][k]==native[k] for k in dados[3])
    raw=[(t['confianca']/100-(t['escolha']==a))**2 for t,a in zip(b['respostas'],b['alvos'])]
    return dados,raw

def testar_aberto(bloco):
    try:
        extrair(bloco)
    except ValueError:
        return
    raise AssertionError('bloco aberto aceito')


def comparar(blocos,modelo):
    fs,raw=[],[]
    for dados,erros in blocos:
        result=auditar(dados,modelo)
        elegiveis={f['faixa'] for f in result['faixas'] if not f['abstencao']}
        fs.extend(result['faixas'])
        if erros is not None:
            raw.extend(x for (f,_),x in zip(dados[2],erros) if f in elegiveis)
    aceita=[f for f in fs if not f['abstencao']]
    n=sum(f['n'] for f in aceita)
    assert not raw or len(raw)==n
    return dict(blocos=len(blocos),aceitas=n,abstencoes=sum(f['n'] for f in fs if f['abstencao']),
                brier_candidato=sum(f['erro_estudo'] for f in aceita)/n if n else None,
                brier_nulo_nativo=sum(f['erro_acaso'] for f in aceita)/n if n else None,
                brier_declarado_nas_mesmas_linhas=sum(raw)/len(raw) if raw else None)


if __name__=='__main__':
    train=[gerar(s,TIPO,False)[0] for s in range(9300,9340)]
    valid=[gerar(s,TIPO,True) for s in range(9400,9460)]
    unknown=[gerar(s,NOVO,True) for s in range(9500,9515)]
    modelo=ajustar(train)
    r,u=comparar(valid,modelo),comparar(unknown,modelo)
    assert 0<r['aceitas']<2400 and u['aceitas']==0 and u['abstencoes']==600
    print(json.dumps(dict(blocos_treino=40,reserva=r,modalidade_nova=u),indent=2))
