import unittest, tempfile, json, math, threading, http.client, os
from pathlib import Path
from unittest.mock import patch
from lab import estatistica as E, armazem, entrada_http
from lab.sessoes_mobile import Sessoes
from runtime_local import Programa

class RegressoesV12(unittest.TestCase):
    def test_binomial_grande(self):
        v=E.pmf_binomial(10000,.2);self.assertAlmostEqual(math.fsum(v),1);self.assertAlmostEqual(math.fsum(i*x for i,x in enumerate(v)),2000)
    def test_sessoes_absoluto_e_global(self):
        s=Sessoes(idle=10,absoluto=20);s.reset('123456');_,t=s.autenticar('123456','a',0)
        for now in (5,10,15):self.assertTrue(s.validar(t,now))
        self.assertFalse(s.validar(t,20))
        for i in range(30):self.assertEqual(s.autenticar('0',str(i),30)[0],403)
        self.assertEqual(s.autenticar('123456','novo',31)[0],429)
    def test_backup_interrupcao(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'d.json';armazem.gravar(p,{'v':1});armazem.gravar(p,{'v':2})
            original=os.replace
            def fail(src,dst):
                if str(dst)==str(p):raise OSError('simulação de interrupção')
                return original(src,dst)
            with patch('lab.armazem.os.replace',side_effect=fail):
                with self.assertRaises(OSError):armazem.gravar(p,{'v':3})
            self.assertEqual(armazem.ler(p),{'v':2});self.assertEqual(armazem.ler(str(p)+'.bak'),{'v':2});self.assertFalse(list(Path(d).glob('.lab-*.tmp')))
    def test_json_duplicado(self):
        for v in (b'{"x":1,"x":2}',b'{"x":1e999}',b'{"x":"\\ud800"}'):
            with self.assertRaises(ValueError):entrada_http.decodificar(v)
    def test_http_sessao_e_entrada(self):
        with tempfile.TemporaryDirectory() as d, patch.dict(os.environ,{'LAB_HOME':d,'LAB_DADOS':d+'/dados','LAB_SAIDA':d+'/saida'}):
            class P(Programa):
                def api(self,rota,d):return {'ok':True}
            p=P('teste','Teste',Path(__file__).resolve().parents[1],0)
            from http.server import ThreadingHTTPServer
            try:srv=ThreadingHTTPServer(('127.0.0.1',0),p._handler(True))
            except OSError:self.skipTest('Sockets indisponíveis')
            p._sessoes.reset('123456');t=threading.Thread(target=srv.serve_forever,daemon=True);t.start()
            def req(path,body,typ='application/json',cookie=None,extra=None):
                c=http.client.HTTPConnection('127.0.0.1',srv.server_port,timeout=5);h={'Content-Type':typ};h.update(extra or {})
                if cookie:h['Cookie']=cookie
                try:c.request('POST',path,body,h);r=c.getresponse();r.read();return r.status,r.getheader('Set-Cookie')
                finally:c.close()
            try:
                self.assertEqual(req('/api/lab','{}')[0],401)
                st,cookie=req('/entrar','pin=123456','application/x-www-form-urlencoded');self.assertEqual(st,302);cookie=cookie.split(';')[0]
                self.assertEqual(req('/api/lab','{}',cookie=cookie)[0],200)
                self.assertEqual(req('/api/lab','{"x":1,"x":2}',cookie=cookie)[0],400)
                self.assertEqual(req('/api/lab','{}',cookie=cookie,extra={'Origin':'http://example.org'})[0],403)
                self.assertEqual(req('/sair','sair=1','application/x-www-form-urlencoded',cookie)[0],200)
                self.assertEqual(req('/api/lab','{}',cookie=cookie)[0],401)
            finally:srv.shutdown();srv.server_close();t.join(5)
