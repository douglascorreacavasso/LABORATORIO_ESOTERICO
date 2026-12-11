"""Grafo local autônomo, separado do GEP externo. Registra somente episódios e feedback reais."""
import itertools,json,os,secrets,sqlite3,threading
from pathlib import Path
from contextlib import closing
class FioLocal:
    def __init__(self,nome,versao,pasta):
        self.nome=nome;self.versao=versao;self.caminho=str(Path(pasta)/f'{nome}.local.sqlite');self.ok=False;self.erro='';self.trava=threading.RLock();self.origem='grafo local (não GEP)'
    def start(self):
        try:
            with closing(sqlite3.connect(self.caminho)) as c, c:
                c.executescript('''CREATE TABLE IF NOT EXISTS gep_nos(id TEXT PRIMARY KEY,texto TEXT NOT NULL); CREATE TABLE IF NOT EXISTS gep_episodios(id TEXT PRIMARY KEY,nos TEXT NOT NULL,origem TEXT NOT NULL,nota REAL); CREATE TABLE IF NOT EXISTS gep_arestas(de TEXT,para TEXT,tipo TEXT,peso REAL,usos INTEGER,sucessos INTEGER,falhas INTEGER,PRIMARY KEY(de,para,tipo));''')
            self.ok=True
        except Exception as e:self.erro=str(e)
    def pedir(self,pedido):
        if not self.ok:return None
        with self.trava, closing(sqlite3.connect(self.caminho)) as c, c:
            ac=pedido.get('acao')
            if ac=='resumo':return {k:c.execute(f'SELECT COUNT(*) FROM gep_{k}').fetchone()[0] for k in ('nos','arestas','episodios')} | {'motor':self.origem}
            if ac=='episodio':
                ids=[]
                for n in pedido.get('nos',[])[:40]:
                    nid=self.nome+':'+str(n['nome'])[:120];ids.append(nid);c.execute('INSERT OR IGNORE INTO gep_nos VALUES (?,?)',(nid,str(n.get('texto',nid))[:300]))
                ep=secrets.token_hex(16);c.execute('INSERT INTO gep_episodios VALUES (?,?,?,NULL)',(ep,json.dumps(sorted(set(ids))),str(pedido.get('origem','uso_programa'))));return {'episodio':ep}
            if ac=='feedback':
                nota=float(pedido['nota']);ep=str(pedido['episodio'])
                if not 0<=nota<=1:raise ValueError('Nota fora do intervalo')
                row=c.execute('SELECT nos,nota FROM gep_episodios WHERE id=?',(ep,)).fetchone()
                if not row or row[1] is not None:return {'ok':False}
                c.execute('UPDATE gep_episodios SET nota=? WHERE id=?',(nota,ep))
                for a,b in itertools.combinations(json.loads(row[0]),2):
                    c.execute('''INSERT INTO gep_arestas VALUES (?,?,'coativacao',?,1,?,?) ON CONFLICT(de,para,tipo) DO UPDATE SET peso=(peso*usos+excluded.peso)/(usos+1),usos=usos+1,sucessos=sucessos+excluded.sucessos,falhas=falhas+excluded.falhas''',(a,b,nota,int(nota>.5),int(nota<.5)))
                return {'ok':True}
            return None
