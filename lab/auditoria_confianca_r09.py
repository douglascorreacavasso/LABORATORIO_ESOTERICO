"""Auditoria retrospectiva da confiança declarada, sem previsão de alvos."""
from .experimentos import publico

def extrair(bloco):
    if bloco.get('estado') != 'completo':
        raise ValueError('Experimento não encerrado ou incompleto')
    s=publico(bloco,detalhe=True)
    p,d=s['plano'],s['revelacao']
    if len(d['respostas'])!=p['n'] or len(d['alvos'])!=p['n']:
        raise ValueError('Contrato incompatível')
    linhas=[]
    for r,alvo in zip(d['respostas'],d['alvos']):
        c=r['confianca']
        if type(c) is not int or not 0<=c<=100:
            raise ValueError('Confiança inválida')
        linhas.append((min(c//20,4),r['escolha']==alvo))
    return p['modalidade'],1/len(p['opcoes']),tuple(linhas),{k:s[k] for k in ('feitas','acertos','p_valor','brier')}

import math

def ajustar(blocos):
    modelo={}
    for serie,p0,linhas,_ in blocos:
        for f in {faixa for faixa,_ in linhas}:
            ys=[int(y) for faixa,y in linhas if faixa==f]
            k,n,b,p=modelo.get((serie,f),(0,0,0,p0))
            if p != p0:
                raise ValueError('contratos incompatíveis')
            modelo[serie,f]=(k+sum(ys),n+len(ys),b+1,p0)
    return modelo


def auditar(bloco, modelo):
    serie,p0,linhas,nativo=bloco
    saida=[]
    for f in sorted({faixa for faixa,_ in linhas}):
        ys=[int(y) for faixa,y in linhas if faixa==f]
        k,n,b,p=modelo.get((serie,f),(0,0,0,p0))
        q=(k+100*p0)/(n+100) if n>=60 and b>=6 and p==p0 else None
        saida.append(dict(faixa=f,n=len(ys),abstencao=q is None,referencia_estudo=q,
                          erro_acaso=math.fsum((y-p0)**2 for y in ys),
                          erro_estudo=math.fsum((y-q)**2 for y in ys) if q is not None else None))
    return dict(nativo=nativo,faixas=saida)
