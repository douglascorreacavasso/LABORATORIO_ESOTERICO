"""Verify all source reference texts have exact English entries, without modifying the engine."""
import json
import unittest
from pathlib import Path
from lab import simbolos as S
from lab import textos_simbolos2 as T
ROOT=Path(__file__).resolve().parents[1]

class TesteTraducaoSimbolos(unittest.TestCase):
    def test_catalogo_integral_dos_textos_de_iching_e_runas(self):
        raw=(ROOT/'web/i18n_simbolos.js').read_text(encoding='utf-8')
        pairs=json.loads(raw.split('window.LabSymbolTranslations=',1)[1].strip().removesuffix(';'))
        translations=dict(pairs)
        self.assertEqual(len(translations),len(pairs))
        for n in range(1,65):
            h=S.ficha_hexagrama(n)
            for k in ('nome','texto','pergunta','cuidado','qualidade_baixo','qualidade_cima'):
                self.assertIn(h[k],translations,(n,k))
                self.assertTrue(translations[h[k]])
        for r in S.tabela_runas():
            for k in ('sentido','reflexao','sombra','aett_nome'):
                self.assertIn(r[k],translations,(r['n'],k))
                self.assertTrue(translations[r[k]])
        for value in T.TRIGRAMA_QUALIDADE.values():
            self.assertIn(value,translations)
        self.assertEqual(len(S.tabela_runas()),24)
