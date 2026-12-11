"""Real HTTP tests for mobile login and resource MIME types."""
import http.client, os, socket, tempfile, unittest, json
from pathlib import Path
from unittest.mock import patch
from main import ProgramaLab

class RedeRC3(unittest.TestCase):
    def test_acesso_movel_completo(self):
        with tempfile.TemporaryDirectory() as d, patch.dict(os.environ,{'LAB_DADOS':d+'/dados','LAB_SAIDA':d+'/saida','CELULAR_PORTA':'0'}):
            with socket.socket() as s:
                s.bind(('127.0.0.1',0)); port=s.getsockname()[1]
            p=ProgramaLab('laboratorio','Teste',Path(__file__).resolve().parents[1],port,versao='1.6.0-rc3')
            p.ligar_celular('doug'); mobile=p._mobile.server_port
            def req(path,body=None,headers=None):
                c=http.client.HTTPConnection('127.0.0.1',mobile,timeout=10)
                try:
                    c.request('POST' if body is not None else 'GET',path,body,headers or {})
                    r=c.getresponse();return r.status,dict(r.getheaders()),r.read()
                finally:c.close()
            try:
                self.assertEqual(req('/')[0],302)
                self.assertEqual(req('/index.html')[0],302)
                self.assertIn(b'PIN',req('/entrar')[2])
                self.assertTrue(req('/login.css')[1]['Content-Type'].startswith('text/css'))
                self.assertEqual(req('/app.js')[0],401)
                st,h,_=req('/entrar','pin='+p._pin,{'Content-Type':'application/x-www-form-urlencoded','Origin':f'http://127.0.0.1:{mobile}'})
                self.assertEqual(st,302)
                headers={'Cookie':h['Set-Cookie'].split(';')[0]}
                self.assertIn(b'bCelular',req('/',headers=headers)[2])
                self.assertTrue(req('/app.js',headers=headers)[1]['Content-Type'].startswith('text/javascript'))
                self.assertEqual(req('/entrar',headers=headers)[0],302)
                api=dict(headers,**{'Content-Type':'application/json'})
                st,_,body=req('/api/lab',json.dumps({'acao':'inicio'}),api)
                self.assertEqual(st,200);self.assertTrue(json.loads(body)['celular'])
                self.assertEqual(req('/api/lab',json.dumps({'acao':'celular_info'}),api)[0],403)
                self.assertEqual(req('/DADOS/mega_resultados.csv',headers=headers)[0],404)
                with self.assertRaises(ValueError):p.ligar_celular('visitante')
                self.assertEqual(req('/sair','sair=1',dict(headers,**{'Content-Type':'application/x-www-form-urlencoded'}))[0],200)
                self.assertEqual(req('/api/lab','{}',api)[0],401)
            finally:p.desligar_celular()
