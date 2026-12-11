import concurrent.futures, tempfile, unittest, os, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lab import sigilos_mesa as S, armazem, estatistica as E, dados_mega, treino_lab, formatos, gep_lab
from lab.grafo_local import FioLocal
class TesteRegressaoV11(unittest.TestCase):
    def test_sigilo_privado_concorrente(self):
        with tempfile.TemporaryDirectory() as d:
            b=S.Biblioteca(d,lambda p:p)
            def criar(n): return b.salvar('doug',{'frase':'segredo privado '+str(n),'metodo':'roda','esconder_frase':True})['item']
            with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool: itens=list(pool.map(criar,range(32)))
            self.assertEqual(len({i['id'] for i in itens}),32);self.assertEqual(len(b.listar('doug')),32)
            self.assertNotIn('segredo privado',json.dumps(b.listar('doug')))
            r=b.ver('doug',itens[0]['id']);self.assertNotIn('segredo privado',json.dumps(r));self.assertEqual(r['item']['pedido']['frase'],'(escondida)')
            with self.assertRaises(ValueError):b.ver('outro',itens[0]['id'])
    def test_recuperacao_e_corrupcao_visivel(self):
        with tempfile.TemporaryDirectory() as d:
            p=str(Path(d)/'d.json');armazem.gravar(p,{'a':1});armazem.gravar(p,{'a':2});Path(p).write_text('quebrado');self.assertEqual(armazem.ler(p),{'a':1});armazem.gravar(p,{'a':3});self.assertEqual(armazem.ler(p+'.bak'),{'a':1});Path(p).write_text('x');Path(p+'.bak').write_text('x')
            with self.assertRaises(ValueError):armazem.ler(p,{})
    def test_fonte_local_e_variancia_zero(self):
        with tempfile.TemporaryDirectory() as d:
            dados_mega.copiar_fonte(d);r=dados_mega.Resultados(d);n=r.ultimo;self.assertGreaterEqual(n,3000);dados_mega.copiar_fonte(d,fonte=str(Path(d)/'ausente.csv'));self.assertEqual(dados_mega.Resultados(d).ultimo,n)
        self.assertEqual(E.p_soma_mista({60:500},3000)[:2],(1.,1.));self.assertEqual(E.p_soma_mista({60:500},3001)[:2],(0.,1.))
    def test_grafo_episodio_real_feedback_idempotente(self):
        with tempfile.TemporaryDirectory() as d:
            f=FioLocal('teste','1',d);f.start();self.assertTrue(f.ok);e=f.pedir({'acao':'episodio','nos':[{'nome':'a'},{'nome':'b'}]})['episodio'];f.pedir({'acao':'feedback','episodio':e,'nota':.8});self.assertFalse(f.pedir({'acao':'feedback','episodio':e,'nota':.2})['ok']);self.assertEqual(f.pedir({'acao':'resumo'})['episodios'],1);self.assertEqual(gep_lab.ligacoes(f.caminho)['ligacoes'][0]['peso'],.8)
    def test_propriedade_resultado(self):
        with tempfile.TemporaryDirectory() as d:
            dados_mega.copiar_fonte(d);l=treino_lab.Lab(d,dados_mega.Resultados(d));v=l.iniciar('doug',{'m':10,'tamanho':5,'modo':'sistema','cansaco':'normal'});l.fechar('doug','normal');self.assertEqual(l.resultado(v['id'],perfil='doug')['id'],v['id']);
            with self.assertRaises(ValueError):l.resultado(v['id'],perfil='visitante')
