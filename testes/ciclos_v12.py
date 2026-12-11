"""Nova rodada de invariantes e máquinas de estado, reproduzível por semente."""
import argparse, json, math, random, sys, time
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lab import estatistica as E, entrada_http as H, treino_local as T
from lab.sessoes_mobile import Sessoes

def executar(n,seed):
    rnd=random.Random(seed); checks=Counter(); errors=[]; failures=0; start=time.perf_counter()
    def check(name,fn,i):
        nonlocal failures
        checks[name]+=1
        try:
            if not fn(): raise AssertionError('invariante')
        except Exception as e:
            failures+=1
            if len(errors)<100:errors.append({'ciclo':i,'bancada':name,'erro':repr(e)})
    def reject(raw):
        try:H.decodificar(raw)
        except ValueError:return True
        return False
    invalid=[b'{"a":1,"a":2}',b'{"a":1e999}',b'{"a":NaN}',b'[]',b'{"a":"\\ud800"}',b'{"a":'+b'['*50+b'0'+b']'*50+b'}',b'\xff',b'{']
    for i in range(1,n+1):
        k=rnd.randrange(0,101); p=rnd.choice([0.,1.,.2,1/6,rnd.random(),1e-12,1-1e-12]); pmf=E.pmf_binomial(k,p)
        check('binomial_normalizacao',lambda:abs(math.fsum(pmf)-1)<1e-12 and min(pmf)>=0,i)
        check('binomial_momento',lambda:abs(math.fsum(j*x for j,x in enumerate(pmf))-k*p)<1e-9,i)
        check('binomial_oraculo',lambda:max(abs(v-math.comb(k,j)*p**j*(1-p)**(k-j)) for j,v in enumerate(pmf))<1e-12,i)
        value={'acao':'teste','dados':{'n':i,'x':rnd.random(),'texto':'á漢字'+str(i)}}
        check('json_roundtrip',lambda:H.decodificar(json.dumps(value,ensure_ascii=False).encode())==value,i)
        check('json_adversarial',lambda:reject(rnd.choice(invalid)),i)
        def session():
            s=Sessoes(idle=10,absoluto=30,maximo=2);s.reset('123456');now=rnd.randint(0,100000)
            status,t=s.autenticar('123456','a',now)
            if status!=200 or not s.validar(t,now+5):return False
            if i%3==0:s.revogar(t);return not s.validar(t,now+6)
            if i%3==1:return not s.validar(t,now+15)
            s.reset('654321');return not s.validar(t,now+6)
        check('sessao_transicoes',session,i)
        def throttle():
            s=Sessoes();s.reset('123456');a=rnd.randint(0,100000)
            return all(s.autenticar('000000','a',a+j)[0]==403 for j in range(5)) and s.autenticar('123456','a',a+6)[0]==429 and s.autenticar('123456','a',a+305)[0]==200
        check('pin_bloqueio_recuperacao',throttle,i)
        if i%100==0:
            big=rnd.randint(1100,10000); pp=rnd.choice([.2,.5,.99,1e-9]);out=E.pmf_binomial(big,pp)
            check('historico_extenso',lambda:abs(math.fsum(out)-1)<1e-12 and abs(math.fsum(j*v for j,v in enumerate(out))-big*pp)<1e-7,i)
            def blind():
                b=T.novo_bloco('doug','zener',5,'normal','');v=T.vista_bloco(b)
                if any('alvo' in x or 'sal' in x for x in v['tentativas']):return False
                T.selar_palpite(b,1,'circulo',3,'',0,0,[])
                b['tentativas'][1]['impressao']='alterado'
                try:T.selar_palpite(b,2,'circulo',3,'',0,0,[])
                except ValueError:return not b['tentativas'][1]['selado']
                return False
            check('alvos_e_selos',blind,i)
    return {'tipo':'ciclos automatizados de propriedades e transições; não agentes IA independentes','seed':seed,'ciclos_executados':n,'verificacoes':sum(checks.values()),'por_bancada':dict(checks),'falhas':failures,'amostras_falhas':errors,'duracao_segundos':round(time.perf_counter()-start,3),'ok':failures==0}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--ciclos',type=int,default=100000);p.add_argument('--seed',type=int,default=20261212);p.add_argument('--saida',default='relatorios/ciclos_v12.json');a=p.parse_args();r=executar(a.ciclos,a.seed);Path(a.saida).write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(r,ensure_ascii=False));sys.exit(not r['ok'])
