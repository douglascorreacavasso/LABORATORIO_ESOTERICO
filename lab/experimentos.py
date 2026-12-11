"""Protocolos locais de percepção, com plano fixo, alvos ocultos e controle aleatório.
O selo permite verificar alterações depois da revelação, não prova ausência de fraude local.
"""
import hashlib
import hmac
import json
import math
import secrets
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from .entrada import inteiro
from .estatistica import p_ao_menos_binomial

MODALIDADES = {'cores': ['Vermelho','Azul','Verde','Amarelo','Roxo'],
               'formas': ['Círculo','Quadrado','Triângulo','Losango','Estrela'],
               'direcoes': ['Cima','Direita','Baixo','Esquerda'],
               'numeros': [str(i) for i in range(10)]}

def agora():
    return datetime.now(timezone.utc).isoformat()

def selo(plano, alvos, controle, sal):
    bruto=json.dumps([plano,alvos,controle,sal],ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)
    return hashlib.sha256(bruto.encode('utf-8')).hexdigest()

def wilson(k,n):
    if not 0<=k<=n or n<=0: raise ValueError('Contagem inválida.')
    z=1.959963984540054; p=k/n; den=1+z*z/n
    centro=(p+z*z/(2*n))/den; raio=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return [max(0.,centro-raio), min(1.,centro+raio)]

def novo(modalidade,n,hipotese,randbelow=secrets.randbelow):
    if modalidade not in MODALIDADES: raise ValueError('Modalidade desconhecida.')
    n=inteiro(n,'tentativas',None,10,1000)
    if not isinstance(hipotese,str) or not hipotese.strip() or len(hipotese)>500: raise ValueError('Informe uma hipótese de até 500 caracteres.')
    op=list(MODALIDADES[modalidade]); m=len(op)
    plano={'versao':1,'modalidade':modalidade,'opcoes':op,'n':n,'hipotese':hipotese.strip(),'teste':'binomial unilateral de excesso de acertos','alpha':0.05,'criado':agora(),'id':secrets.token_hex(16)}
    alvos=[randbelow(m) for _ in range(n)]; controle=[randbelow(m) for _ in range(n)]; sal=secrets.token_hex(32)
    return {'plano':plano,'alvos':alvos,'controle':controle,'sal':sal,'selo':selo(plano,alvos,controle,sal),'respostas':[],'estado':'aberto'}

def responder(x,indice,escolha,confianca):
    p=x['plano']; r=x['respostas']; i=inteiro(indice,'índice',None,0,p['n']-1)
    e=inteiro(escolha,'escolha',None,0,len(p['opcoes'])-1); c=inteiro(confianca,'confiança',None,0,100)
    # Reenvio idêntico é seguro mesmo após a conclusão; alteração é rejeitada.
    if i<len(r):
        if (r[i]['escolha'],r[i]['confianca'])!=(e,c): raise ValueError('Resposta já selada; não pode ser alterada.')
        return False
    if x['estado']!='aberto' or i!=len(r): raise ValueError('Experimento encerrado ou resposta fora de ordem.')
    r.append({'escolha':e,'confianca':c})
    if len(r)==p['n']: x['estado']='completo'
    return True

def publico(x,detalhe=False):
    p=x['plano']; r=x['respostas']; n=len(r); m=len(p['opcoes'])
    v={'id':p['id'],'plano':dict(p,opcoes=list(p['opcoes'])),'criado':p['criado'],'tipo':'Experimento: '+p['modalidade'],'estado':x['estado'],'feitas':n,'selo':x['selo']}
    if x['estado']=='aberto': return v
    if not hmac.compare_digest(x['selo'],selo(p,x['alvos'],x['controle'],x['sal'])): raise ValueError('Selo inválido: dados alterados.')
    k=sum(a['escolha']==b for a,b in zip(r,x['alvos'])); kc=sum(a==b for a,b in zip(x['controle'][:n],x['alvos']))
    v.update(acertos=k,controle_acertos=kc,esperado=n/m,intervalo95=wilson(k,n) if n else None,
             p_valor=p_ao_menos_binomial(k,n,1/m) if x['estado']=='completo' else None,
             brier=math.fsum((a['confianca']/100-(a['escolha']==b))**2 for a,b in zip(r,x['alvos']))/n if n else None)
    if detalhe: v['revelacao']={k:x[k] for k in ('alvos','controle','sal','respostas')}
    return v

class Experimentos:
    def __init__(self,dados,perfil_ok):
        self.path=Path(dados)/'experimentos_v1.sqlite'; self.perfil_ok=perfil_ok
        with closing(self._con()) as c, c:
            c.execute('CREATE TABLE IF NOT EXISTS experimentos (id TEXT PRIMARY KEY, perfil TEXT NOT NULL, estado TEXT NOT NULL, criado TEXT NOT NULL, conteudo TEXT NOT NULL)')
            c.execute('CREATE INDEX IF NOT EXISTS exp_perfil ON experimentos(perfil, criado)')
            c.execute("CREATE UNIQUE INDEX IF NOT EXISTS exp_aberto ON experimentos(perfil) WHERE estado='aberto'")
    def _con(self):
        return sqlite3.connect(self.path,timeout=10)
    def iniciar(self,pf,d):
        self.perfil_ok(pf); x=novo(d.get('modalidade'),d.get('n'),d.get('hipotese')); p=x['plano']
        with closing(self._con()) as c,c:
            try: c.execute('INSERT INTO experimentos VALUES(?,?,?,?,?)',(p['id'],pf,x['estado'],p['criado'],json.dumps(x,ensure_ascii=False)))
            except sqlite3.IntegrityError: raise ValueError('Já existe um experimento aberto neste perfil.') from None
        return publico(x)
    def _obter(self,c,pf,id):
        if not isinstance(id,str) or len(id)!=32: raise ValueError('Identificador inválido.')
        row=c.execute('SELECT conteudo FROM experimentos WHERE id=? AND perfil=?',(id,pf)).fetchone()
        if not row: raise ValueError('Experimento não encontrado.')
        return json.loads(row[0])
    def alterar(self,pf,d,encerrar=False):
        self.perfil_ok(pf)
        with closing(self._con()) as c,c:
            c.execute('BEGIN IMMEDIATE'); x=self._obter(c,pf,d.get('id'))
            if encerrar:
                if x['estado']=='aberto': x['estado']='incompleto'
            else: responder(x,d.get('indice'),d.get('escolha'),d.get('confianca'))
            v=publico(x)
            c.execute('UPDATE experimentos SET estado=?, conteudo=? WHERE id=? AND perfil=?',(x['estado'],json.dumps(x,ensure_ascii=False),x['plano']['id'],pf))
        return v
    def ver(self,pf,d):
        self.perfil_ok(pf,gravar=False)
        with closing(self._con()) as c: return publico(self._obter(c,pf,d.get('id')),True)
    def listar(self,pf,d):
        self.perfil_ok(pf,gravar=False); offset=inteiro(d.get('offset'),'página',0,0,1000000)
        with closing(self._con()) as c:
            rows=c.execute('SELECT conteudo FROM experimentos WHERE perfil=? ORDER BY criado DESC,id DESC LIMIT 51 OFFSET ?',(pf,offset)).fetchall()
        return {'experimentos':[publico(json.loads(row[0])) for row in rows[:50]],'mais':len(rows)>50}
