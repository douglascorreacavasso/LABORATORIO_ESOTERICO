"""Alternativa local de numerologia pitagórica; não é cópia do ASTRAL."""
import datetime,re
from .contas import PITAGORICA as LETRAS, sem_acento, reducao_mestra as red

def numerologia(nome,data,hoje,particulas):
    d=datetime.date.fromisoformat(data); h=hoje if isinstance(hoje,datetime.date) else datetime.date.fromisoformat(hoje)
    palavras=[]
    for p in re.findall('[A-Z]+',sem_acento(nome)):
        if not particulas and p in {'DE','DA','DO','DAS','DOS','E'}: continue
        ls=[(c,LETRAS[c]) for c in p]; palavras.append(dict(palavra=p,letras=ls,soma=sum(v for c,v in ls)))
    ls=[(c,v) for p in palavras for c,v in p['letras']]; total=sum(v for c,v in ls)
    def campo(vals):
        vals=list(vals); n=sum(vals); return dict(valor=red(n),conta=' + '.join(map(str,vals))+f' = {n} → {red(n)}')
    a=campo([red(d.day),red(d.month),red(h.year)]); m=campo([a['valor'],h.month]); dia=campo([m['valor'],h.day])
    return dict(regra='Numerologia pitagórica local; números mestres 11, 22 e 33. Tradição simbólica.',palavras=palavras,total=total,expressao=campo([total]),alma=campo(v for c,v in ls if c in 'AEIOU'),personalidade=campo(v for c,v in ls if c not in 'AEIOU'),caminho_de_vida=campo([red(d.day),red(d.month),red(d.year)]),ano_pessoal=a,mes_pessoal=m,dia_pessoal=dia,origem='laboratorio_local')
