"""Motor local compatível com as assinaturas de treino usadas pelo laboratório.
Não depende do Tarô. Baralhos balanceados conforme os testes legados.
"""
import datetime, hashlib, secrets
from .entrada import inteiro, real
TIPOS={'zener':{'nome':'Cartas de Zener','acaso':1/5,'opcoes':['circulo','cruz','ondas','quadrado','estrela']}, 'dado':{'nome':'Número do dado','acaso':1/6,'opcoes':list('123456')}}
CANSACO={'descansado','normal','cansado','exausto'}
def agora(): return datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
def impressao(bloco_id,n,alvo,sal): return hashlib.sha256(f'{bloco_id}|{n}|{alvo}|{sal}'.encode()).hexdigest()[:16].upper()
def nota_pelo_acaso(acertou,acaso): return max(0,min(1,.5+(int(bool(acertou))-acaso)/2))
def novo_bloco(perfil,tipo,tamanho,cansaco_antes,hipotese):
    if tipo not in TIPOS or cansaco_antes not in CANSACO: raise ValueError('Tipo ou condição inválidos')
    t=TIPOS[tipo]; n=inteiro(tamanho,'tamanho',minimo=5,maximo=100)
    op=t['opcoes']; rng=secrets.SystemRandom(); alvos=op*(n//len(op))+rng.sample(op,n%len(op)); rng.shuffle(alvos)
    bid='sl'+secrets.token_hex(16); tent=[]
    for i,a in enumerate(alvos,1):
        sal=secrets.token_hex(24); tent.append(dict(n=i,alvo=a,sal=sal,impressao=impressao(bid,i,a,sal),selado=None))
    return dict(id=bid,perfil=perfil,tipo=tipo,tamanho=n,acaso=t['acaso'],criado=agora(),cansaco_antes=cansaco_antes,cansaco_fim=None,hipotese=str(hipotese or '')[:300],estado='aberto',tentativas=tent)
def vista_bloco(b):
    feitas=[t for t in b['tentativas'] if t['selado']]; prox=next((t['n'] for t in b['tentativas'] if not t['selado']),None)
    # Só transmite o selo, nunca alvo ou sal de tentativa ainda não respondida.
    return {k:v for k,v in b.items() if k!='tentativas'} | dict(tipo_nome=TIPOS[b['tipo']]['nome'],opcoes=TIPOS[b['tipo']]['opcoes'],feitas=len(feitas),acertos=sum(t['acertou'] for t in feitas),proxima=prox,tentativas=[dict(t) if t['selado'] else {k:t[k] for k in ('n','impressao','selado')} for t in b['tentativas']])
def selar_palpite(b,n,palpite,confianca,nota,tempo_s,pausas_s,cartas):
    if b['estado']!='aberto': raise ValueError('Bloco fechado')
    t=next((t for t in b['tentativas'] if not t['selado']),None)
    if not t or inteiro(n,'n')!=t['n'] or not isinstance(palpite,str) or palpite not in TIPOS[b['tipo']]['opcoes']: raise ValueError('Palpite ou tentativa inválida')
    if impressao(b["id"],t["n"],t["alvo"],t["sal"])!=t["impressao"]: raise ValueError("Selo inconsistente")
    conf=inteiro(confianca,'confiança',3,1,5); tempo=real(tempo_s,'tempo',0,0,86400); pausas=real(pausas_s,'pausas',0,0,86400)
    t.update(selado=agora(),palpite=palpite,acertou=palpite==t['alvo'],confianca=conf,nota=str(nota or '')[:300],tempo_s=tempo,pausas_s=pausas)
    if all(x['selado'] for x in b['tentativas']): b['estado']='completo_aguardando_cansaco'
    return dict(t)
def fechar_bloco(b,cansaco_fim,incompleto=False):
    if cansaco_fim not in CANSACO: raise ValueError('Condição inválida')
    b['estado']='completo' if all(t['selado'] for t in b['tentativas']) else 'incompleto'; b['cansaco_fim']=cansaco_fim
    return resultado_bloco(b)
def resultado_bloco(b): return vista_bloco(b)
