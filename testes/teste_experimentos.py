import tempfile, unittest, threading
from lab.experimentos import Experimentos, novo, publico, selo, wilson

class TestExperimentos(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.e=Experimentos(self.tmp.name,lambda pf,gravar=True: pf)
    def inicio(self,pf='a'):
        return self.e.iniciar(pf,{'modalidade':'cores','n':10,'hipotese':'Teste previamente definido'})
    def test_ocultacao_conclusao_reenvio(self):
        x=self.inicio(); i=x['id'];self.assertNotIn('revelacao',self.e.ver('a',{'id':i}));self.assertNotIn('acertos',x)
        for n in range(10):
            d={'id':i,'indice':n,'escolha':0,'confianca':20};v=self.e.alterar('a',d);self.assertEqual(v,self.e.alterar('a',d));self.assertEqual(v['feitas'],n+1)
        x=self.e.ver('a',{'id':i});r=x['revelacao'];self.assertEqual(x['selo'],selo(x['plano'],r['alvos'],r['controle'],r['sal']));self.assertEqual(x['estado'],'completo');self.assertIsNotNone(x['p_valor'])
    def test_isolamento(self):
        i=self.inicio()['id'];self.assertEqual(self.e.listar('b',{})['experimentos'],[])
        for f in (self.e.ver,self.e.alterar):
            with self.assertRaises(ValueError):f('b',{'id':i})
    def test_encerramento(self):
        i=self.inicio()['id'];x=self.e.alterar('a',{'id':i},True);self.assertEqual(x['estado'],'incompleto');self.assertIsNone(x['p_valor']);self.assertIsNone(x['intervalo95']);self.inicio()
    def test_persistencia(self):
        i=self.inicio()['id'];self.e.alterar('a',{'id':i,'indice':0,'escolha':1,'confianca':60});e=Experimentos(self.tmp.name,lambda pf,gravar=True:pf);self.assertEqual(e.ver('a',{'id':i})['feitas'],1)
    def test_concorrencia(self):
        i=self.inicio()['id'];rs=[]
        def enviar(n):
            try:rs.append(self.e.alterar('a',{'id':i,'indice':0,'escolha':n,'confianca':50})['feitas'])
            except ValueError:rs.append('rejeitado')
        ts=[threading.Thread(target=enviar,args=(n,)) for n in range(2)]
        for t in ts:t.start()
        for t in ts:t.join()
        self.assertCountEqual(rs,[1,'rejeitado']);self.assertEqual(self.e.ver('a',{'id':i})['feitas'],1)
    def test_um_aberto(self):
        self.inicio()
        with self.assertRaises(ValueError):self.inicio()
    def test_adulteracao(self):
        x=novo('cores',10,'teste');x['estado']='incompleto';x['alvos'][0]=(x['alvos'][0]+1)%5
        with self.assertRaises(ValueError):publico(x)
    def test_wilson(self):
        lo,hi=wilson(5,10);self.assertAlmostEqual(lo,.236593,places=5);self.assertAlmostEqual(hi,.763407,places=5)
