# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO (projeto 30) · treino de percepção de números e de contas simbólicas, medido contra o acaso.
Abre como PROGRAMA do Windows (janela própria) na base comum _NUCLEO_ROBOS. Escrito pelo Claude em 01/12/2026 (infraestrutura minha, não é aprendizado do Nerael).
Uso:  LAB.bat   |   python main.py --sem-janela   (só o servidor, para testes: http://127.0.0.1:47875/)
Grafos (contrato GEP V1, nunca no cérebro): E:\\NERAEL_GEP\\laboratorio.gep.sqlite e E:\\NERAEL_GEP\\motor_treino.gep.sqlite.
Não escreve na pasta da Mega, nem na do MCR, nem na do Tarô. Aviso em toda tela: o resultado esperado é igual ao acaso."""
import io
import json
import os
import sys
import threading

AQUI = os.path.dirname(os.path.abspath(__file__))
NUCLEO = os.getenv('LAB_NUCLEO_GEP') or os.path.abspath(os.path.join(AQUI, '..', '..', '_COMUM', '_NUCLEO_ROBOS'))
sys.path.insert(0, NUCLEO)
sys.path.insert(0, AQUI)
from runtime_local import Programa, FioGEP as FioAusente, preparar_saida_sem_console, ja_aberto, janela_edge  # noqa: E402
try:
    from nucleo_app import FioGEP  # contrato externo, quando instalado
except ImportError:
    FioGEP = FioAusente
from lab.grafo_local import FioLocal
from lab.experimentos import Experimentos
from lab.entrada import inteiro  # noqa: E402
from lab import contas as CT  # noqa: E402
from lab import simbolos as SB, ponte_mcr as PM, ponte_astral as PA, cuidados_vista as CV  # noqa: E402
from lab import armazem  # noqa: E402
from lab import qr_simples, rede_local  # noqa: E402
from lab import sigilos_mesa as SG, padroes_sigilos as PS, pendulo_mesa as PN  # noqa: E402
from lab import sigilos_v2 as SG2
from lab import simbolos_v2 as SB2  # noqa: E402  # noqa: E402  (07/12: motor 2.0 de sigilos)
from lab import AVISO_ACASO, VERSAO, dados_mega, estatistica as E, formatos as F, ponte_taro, treino_lab as TL, gep_lab  # noqa: E402

PORTA = int(os.environ.get('LAB_PORTA', '47875'))
ACOES_SO_NO_PC = {'abrir_manual', 'mcr_conferir', 'mcr_exportar', 'celular_info', 'celular_ligar', 'celular_desligar'}      # no celular (porta de rede) voltam 403
GET_SO_NO_PC = ('/saida/', '/ref/')


class ProgramaLab(Programa):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        if os.environ.get('LAB_DADOS'):              # só para testes isolados (não suja os dados reais)
            self.dados = os.environ['LAB_DADOS']
            os.makedirs(self.dados, exist_ok=True)
        if os.environ.get('LAB_SAIDA'):
            self.saida = os.environ['LAB_SAIDA']
            os.makedirs(self.saida, exist_ok=True)
        self.gep = self._fio('laboratorio', VERSAO)
        self.gep_treino = self._fio('motor_treino', '1.0')     # grafo comum do motor de treino (11, 12 e 30)
        self.meta_dados = dados_mega.copiar_fonte(self.dados)
        self.res = dados_mega.Resultados(self.dados)
        self.lab = TL.Lab(self.dados, self.res, self.gep, self.gep_treino)
        self.experimentos = Experimentos(self.dados, self.lab._perfil_ok)
        self.sig_bib = SG.Biblioteca(self.dados, self.lab._perfil_ok)       # 06/12: mesa de sigilos e pontos riscados
        self.pen = PN.MesaPendulo(self.dados, self.lab._perfil_ok)          # 06/12: mesa de pêndulo (gráficos e teste cego)

    def _fio(self,nome,versao):
        if FioGEP is not FioAusente and os.getenv('LAB_GEP_EXTERNO') == '1':
            fio=FioGEP(nome,versao); fio.start()
            if fio.ok: return fio
        fio=FioLocal(nome,versao,self.dados); fio.start(); return fio

    def _do_celular(self):
        return bool(getattr(getattr(self, '_remoto', None), 'fora', False))

    def api(self, rota, d):
        if rota != '/api/lab':
            return super().api(rota, d)
        L = self.lab
        ac = d.get('acao')
        pf = d.get('perfil') or 'doug'
        dd = d.get('dados') if d.get('dados') is not None else {}
        if not isinstance(ac, str) or not isinstance(pf, str) or not isinstance(dd, dict):
            raise ValueError('Pedido inválido: ação, perfil e dados precisam ter o tipo certo.')
        if self._do_celular() and ac in ACOES_SO_NO_PC:
            raise PermissionError('Esta ação fica no PC (abre o Word, conferência pesada do MCR ou painel do celular).')
        if self._do_celular():
            permitido = self._perfil_celular
            if ac == 'inicio': pf = permitido
            elif pf != permitido: raise PermissionError('PIN vinculado a outro perfil.')
        L._perfil_ok(pf, gravar=False)
        if ac == 'inicio':
            return {'aviso': AVISO_ACASO, 'versao': VERSAO, 'aprende': self.gep.ok, 'motor_grafo': getattr(self.gep,'origem','GEP externo'), 'aprende_treino': self.gep_treino.ok, 'celular': self._do_celular(), 'perfil_autorizado': pf, 'perfis': [p for p in L.perfis() if p['id'] == pf] if self._do_celular() else L.perfis(),
                    'bloco_aberto': None if pf == 'visitante' else L.ver(pf), 'bloco_simples': None if pf == 'visitante' else L.ver_simples(pf) if not ponte_taro.verificar() else None,
                    'cansaco': TL.CANSACO, 'modos': TL.MODOS, 'formatos': F.FORMATOS, 'ordens': F.ORDENS, 'dados': self._info_dados(),
                    'semana': [] if pf == 'visitante' else [s for s in L.precisao(pf) if s['n']],
                    'zener_dado': not ponte_taro.verificar(), 'problemas_taro': ponte_taro.verificar(),
                    'formatos_originais': F.FORMATOS_ORIGINAIS, 'proximo_concurso': self.res.ultimo + 1}
        acoes = {
            'exp_iniciar': lambda: self.experimentos.iniciar(pf, dd),
            'exp_responder': lambda: self.experimentos.alterar(pf, dd),
            'exp_encerrar': lambda: self.experimentos.alterar(pf, dd, True),
            'exp_ver': lambda: self.experimentos.ver(pf, dd),
            'exp_listar': lambda: self.experimentos.listar(pf, dd),
            'mesa': lambda: L.mesa(pf, str(d.get('formato', 'hexagonal')), str(d.get('ordem', 'natural')), inteiro(d.get('semente'), 'semente', 1, 0, 10 ** 9)),
            'formatos': lambda: {'formatos': F.FORMATOS, 'ordens': F.ORDENS, 'originais': F.FORMATOS_ORIGINAIS, 'miniaturas': {k: {'pontos': [list(p) for p in F.posicoes(k)['pontos']], 'hw': F.posicoes(k)['meio_largura'], 'hh': F.posicoes(k)['meio_altura']} for k in F.FORMATOS}},
            'iniciar': lambda: L.iniciar(pf, dd),
            'bloco': lambda: {'bloco': L.ver(pf)},
            'selar': lambda: L.selar(pf, dd),
            'revisar': lambda: {'ok': L.revisar(pf, d.get('n'), d.get('texto', ''))},
            'fechar': lambda: L.fechar(pf, str(d.get('cansaco'))),
            'resultado': lambda: L.resultado(str(d.get('id')), perfil=pf),
            'blocos': lambda: {'blocos': L.lista_blocos(pf)},
            'precisao': lambda: {'series': L.precisao(pf)},
            'iniciar_simples': lambda: L.iniciar_simples(pf, dd),
            'bloco_simples': lambda: {'bloco': L.ver_simples(pf)},
            'selar_simples': lambda: L.selar_simples(pf, dd),
            'fechar_simples': lambda: L.fechar_simples(pf, str(d.get('cansaco'))),
            'poder': lambda: self._poder(d),
            'condicoes': lambda: L.condicoes(pf),
            'contas_lista': lambda: {'tecnicas': [{k: v for k, v in t.items()} for t in CT.tecnicas().values()], 'cifras': {k: v[0] for k, v in CT.CIFRAS.items()}, 'mapeamentos': {k: v[0] for k, v in CT.MAPEAMENTOS.items()},
                                     'cifras_do_doug': self._cifras(pf)},
            'contas_calcular': lambda: CT.calcular(str(dd.get('texto', ''))[:200], str(dd.get('data', '')), None if dd.get('concurso') in (None, '') else inteiro(dd.get('concurso'), 'concurso', None, 1, 100000),
                                                  str(dd.get('cifra', 'pitagorica')) if str(dd.get('cifra', 'pitagorica')) in CT.CIFRAS else 'pitagorica', dd.get('mapa_proprio')),
            'contas_medir': lambda: self._medir_contas(dd),
            'contas_numerologia': lambda: self._numerologia(dd),
            'contas_minha_tecnica': lambda: CT.medir_tecnica_do_doug(self.res, CT.datas_dos_concursos(self.dados)[0], self.dados, dd.get('bases'), str(dd.get('mapeamento', '')), str(dd.get('operacao', 'uniao'))),
            'contas_recortes': lambda: self._recortes(),
            'contas_medir_pessoal': lambda: CT.medir_pessoal(self.res, CT.datas_dos_concursos(self.dados)[0], str(dd.get('nascimento', '')), PA),
            'cifra_salvar': lambda: self._salvar_cifra(pf, dd),
            # ligação com o MCR (M5): entrega em SAIDA\para_o_MCR e conferência independente pelo núcleo do MCR
            'mcr_exportar': lambda: PM.exportar(self.dados, os.path.join(self.saida, 'para_o_MCR'), self.res),
            'mcr_conferir': lambda: PM.conferir(self.dados, inteiro(dd.get('embaralhamentos'), 'embaralhamentos', 1000, 100, 5000)),
            'mcr_ultima': lambda: {'conferencia': armazem.ler(os.path.join(self.dados, 'ultima_conferencia_mcr.json'), None)},
            # módulos simbólicos (M6)
            'simbolo_iching': lambda: self._iching(dd),
            'iching_moedas': lambda: SB2.iching_moedas(),
            'cabala_pt': lambda: SB2.cabala(dd),
            'cabala_fichas': lambda: {'sefirot': SB2.sefirot_fichas(), 'caminhos': SB2.caminhos_fichas()},
            'runas_sigilo': lambda: SB2.runas_sigilo(dd),
            'runas_fichas': lambda: {'runas': SB2.runas_fichas()},
            'sigilo_sobreposto': lambda: SB2.sobreposto(dd),
            'simbolo_hexagramas': lambda: {'hexagramas': [SB.ficha_hexagrama(n) for n in range(1, 65)], 'trigramas': SB.TRIGRAMAS, 'explicacao': SB.explicacao_iching()},
            'simbolo_runas': lambda: self._runas(dd),
            'simbolo_runas_tabela': lambda: {'runas': SB.tabela_runas()},
            'simbolo_runas_escrever': lambda: {'runas': SB.escrever_em_runas(str(dd.get('texto', ''))[:200])},
            'simbolo_gematria': lambda: SB.gematria(str(dd.get('texto', ''))[:200], str(dd.get('metodo', 'padrao'))),
            'simbolo_arvore': lambda: SB.arvore_da_vida(),
            'simbolo_sigilo': lambda: SB.sigilo(str(dd.get('frase', ''))[:200], bool(dd.get('manter_vogais'))),
            'simbolo_geometria': lambda: SB.geometria(str(dd.get('forma', 'flor')), inteiro(dd.get('camadas'), 'camadas', 2, 1, 3)),
            # mesa livre da tela original: técnicas anotadas e chutes selados para concursos futuros
            'tecnica_salvar': lambda: L.livre.salvar_tecnica(pf, dd),
            'tecnicas': lambda: {'tecnicas': L.livre.listar_tecnicas(pf)},
            'tecnica_ver': lambda: {'tecnica': L.livre.ver_tecnica(pf, d.get('id'))},
            'tecnica_arquivar': lambda: {'ok': L.livre.arquivar_tecnica(pf, d.get('id'))},
            'chute_selar': lambda: L.livre.selar_chute(pf, dd),
            'chutes': lambda: dict(L.livre.conferir(pf), chutes=L.livre.lista_chutes(pf), proximo=self.res.ultimo + 1),
            'chute_arquivar': lambda: {'ok': L.livre.arquivar_chute(pf, d.get('id'))},
            'resultado_colar': lambda: self._colar_resultado(pf, d),
            'atualizar_fonte': lambda: self._atualizar_fonte(pf),
            'ultimos': lambda: {'jogos': [{'concurso': c, 'dezenas': dz} for c, dz in reversed(self.res.lista[-inteiro(d.get('n'), 'n', 10, 1, 60):])]},
            'aprendizado': lambda: self._aprendizado(),
            'aprendizado_ligacoes': lambda: gep_lab.ligacoes(self.gep.caminho, 15) if self.gep.ok else {'episodios': 0, 'ligacoes': []},
            # mesa de sigilos e pontos riscados (06/12)
            'sig_catalogo': lambda: {'metodos': SG.METODOS, 'finalidades': PS.FINALIDADES, 'planetas': PS.PLANETAS, 'linhas': PS.LINHAS, 'elementos': PS.ELEMENTOS,
                                     'aviso_sigilo': PS.AVISO_SIGILO, 'aviso_ponto': PS.AVISO_PONTO},
            'sig_gerar': lambda: SG.gerar(dd),
            'sig2_catalogo': lambda: SG2.catalogo(),
            'sig2_gerar': lambda: SG2.gerar_conjunto(dd),
            'sig2_mandala': lambda: SG2.mandala(dd),
            'sig_galeria': lambda: {'itens': SG.galeria()},
            'sig_comparar': lambda: SG.comparar(),
            'sig_salvar': lambda: self.sig_bib.salvar(pf, dd),
            'sig_lista': lambda: {'itens': self.sig_bib.listar(pf)},
            'sig_ver': lambda: self.sig_bib.ver(pf, str(d.get('id', ''))),
            'sig_arquivar': lambda: {'ok': self.sig_bib.arquivar(pf, str(d.get('id', '')))},
            # mesa de pêndulo (06/12)
            'pen_catalogo': lambda: dict(PN.catalogo(), proprios=[dict(g, info=PN.info(g)) for g in self.pen.proprios(pf)]),
            'pen_previa': lambda: PN.previa(dd),
            'pen_grafico': lambda: PN.grafico(dd, self.pen.proprios(pf)),
            'pen_comparar': lambda: PN.comparar(),
            'pen_proprio_salvar': lambda: self.pen.salvar_proprio(pf, dd),
            'pen_proprio_arquivar': lambda: {'ok': self.pen.arquivar_proprio(pf, str(d.get('id', '')))},
            'pen_iniciar': lambda: self.pen.iniciar(pf, dd, self.pen.proprios(pf)),
            'pen_ver': lambda: {'sessao': self.pen.ver(pf)},
            'pen_selar': lambda: self.pen.selar(pf, dd),
            'pen_fechar': lambda: self.pen.fechar(pf),
            'pen_historico': lambda: {'sessoes': self.pen.historico(pf)},
            'pen_precisao': lambda: {'series': self.pen.precisao(pf)},
            'abrir_manual': lambda: self._abrir_manual(),
            'celular_info': lambda: self._celular_info(),
            'celular_ligar': lambda: (self.ligar_celular(pf), self._celular_info())[1],
            'celular_desligar': lambda: (self.desligar_celular(), self._celular_info())[1],
            'exercicios_vista': lambda: {'exercicios': CV.EXERCICIOS, 'aviso': CV.AVISO},
        }
        if ac not in acoes:
            raise ValueError('ação desconhecida: ' + str(ac)[:40])
        try:
            return acoes[ac]()
        except (TypeError, AttributeError, KeyError, OverflowError) as e:          # entrada com tipo errado: erro de entrada (400), não do programa
            print(f'aviso: entrada inválida em {ac}: {e!r}', flush=True)
            raise ValueError('Dados inválidos para esta ação.')

    def _info_dados(self):
        m = self.meta_dados
        return {'concursos': len(self.res.lista), 'ultimo': self.res.ultimo, 'origem': m.get('origem'), 'sha256': (m.get('sha256') or '')[:16],
                'copiado_em': m.get('copiado_em')}

    def _colar_resultado(self, pf, d):
        L = self.lab
        L._perfil_ok(pf)
        dz = d.get('dezenas')
        if not isinstance(dz, list):
            raise ValueError('Mande a lista de 6 dezenas.')
        c = self.res.adicionar_resultado(inteiro(d.get('concurso'), 'concurso'), dz)
        return dict(L.livre.conferir(pf), concurso=c, ultimo=self.res.ultimo)

    def _atualizar_fonte(self, pf):
        antes = self.res.ultimo
        self.meta_dados = dados_mega.copiar_fonte(self.dados)
        self.res.recarregar()
        return dict(self.lab.livre.conferir(pf), ultimo=self.res.ultimo, novos=self.res.ultimo - antes, dados=self._info_dados())

    def _grafo_simbolo(self, entrada, nos):
        """uma consulta simbólica vira um episódio de USO no grafo (sem feedback: não há acerto a medir). Sem grafo, o programa segue."""
        try:
            self.gep.pedir({'acao': 'episodio', 'origem': 'uso_programa', 'nos': nos[:40], 'entrada': entrada[:300]})
        except Exception as e:
            self.lab.aviso_gep = str(e)

    def _iching(self, dd):
        if dd.get('valores') is not None:
            if not isinstance(dd['valores'], list):
                raise ValueError('Mande seis valores (6, 7, 8 ou 9) de baixo para cima.')
            r = SB.consulta_iching(dd['valores'])
            r['metodo'] = 'manual'
        else:
            r = SB.sortear_iching(str(dd.get('metodo', 'moedas')))
        nos = [{'nome': f"iching_hex_{r['primario']['numero']:02d}", 'texto': f"hexagrama {r['primario']['numero']}", 'camada': 'iching'}]
        if r['relacionado']:
            nos.append({'nome': f"iching_hex_{r['relacionado']['numero']:02d}", 'texto': f"hexagrama {r['relacionado']['numero']}", 'camada': 'iching'})
        self._grafo_simbolo(f"I Ching {r['metodo']}: hexagrama {r['primario']['numero']}", nos)
        return r

    def _runas(self, dd):
        r = SB.sortear_runas(inteiro(dd.get('quantas'), 'quantas', 3, 1, 24))
        self._grafo_simbolo('runas: ' + ' '.join(x['nome'] for x in r['runas']), [{'nome': 'runa_' + x['nome'].lower(), 'texto': 'runa ' + x['nome'], 'camada': 'runas'} for x in r['runas']])
        return r

    def _recortes(self):
        k = len(set(CT.registro_de_recortes(self.dados)) | set(CT.tecnicas()))          # as 99 do banco contam desde o começo
        return {'recortes_olhados': k, 'bases': {k: v[0] for k, v in CT.BASES.items()}, 'mapeamentos': {k: v[0] for k, v in CT.MAPEAMENTOS.items()}, 'operacoes': CT.OPERACOES,
                'chance_de_ao_menos_uma_parecer_especial_so_por_sorte': round(E.prob_algum_falso(k), 4)}

    def _celular_info(self):
        """painel "Usar no celular" (só no PC): endereço, PIN e QR. O acesso em si é o main.py --celular (INICIAR_CELULAR.bat), peça comum _COMUM\\CELULAR."""
        ligado = self._mobile is not None
        porta = self._mobile.server_port if ligado else int(os.getenv('CELULAR_PORTA', self.porta + 1000))
        pin = self._pin if ligado else None
        urls = [f'http://{ip}:{porta}/' for ip in rede_local.ips_da_rede()]
        return {'ligado': ligado, 'enderecos': urls, 'pin': pin if ligado else None, 'perfil_celular': self._perfil_celular if ligado else None, 'qr_svg': qr_simples.svg(urls[0], 'L', 5) if urls and ligado else None, 'porta': porta,
                'como_ligar': 'Ative o acesso nesta janela. Use somente Wi-Fi privado.',
                'avisos': ['O celular e o PC precisam estar no mesmo Wi-Fi.', 'Na primeira vez o Windows pergunta sobre a rede: marque "Redes privadas".',
                           'O PIN muda a cada ativação e autoriza somente o perfil selecionado no PC. Ao desligar, todas as sessões expiram. 5 PINs errados bloqueiam o aparelho por 5 minutos.',
                           'O endereço é HTTP puro, só para a rede de casa: não abra essa porta no roteador.']}

    @staticmethod
    def _abrir_manual():
        """abre o manualzinho em documento (padrão de todos os programas). Em teste (NUCLEO_SEM_EXPLORER) só devolve o caminho."""
        arq = os.path.join(AQUI, 'MANUAL_LABORATORIO_ESOTERICO.docx')
        if not os.path.exists(arq):
            raise ValueError('O manual ainda não foi gerado.')
        if os.name == 'nt' and not os.environ.get('NUCLEO_SEM_EXPLORER'):
            os.startfile(arq)
        return {'arquivo': arq}

    @staticmethod
    def _numerologia(dd):
        """numerologia completa do português pelo ASTRAL (só leitura). A data de nascimento não é guardada."""
        if not isinstance(dd.get('nome', ''), str) or not isinstance(dd.get('nascimento', ''), str) or not isinstance(dd.get('hoje', '') or '', str):
            raise ValueError('Nome e datas precisam ser texto.')
        problemas = PA.verificar()
        if problemas:
            raise RuntimeError('O contrato com a numerologia do ASTRAL mudou: ' + '; '.join(problemas))
        return PA.numerologia(str(dd.get('nome', '')), str(dd.get('nascimento', '')), str(dd.get('hoje', '')) or None, bool(dd.get('particulas', True)))

    def _cifras(self, pf):
        return armazem.ler(os.path.join(self.dados, 'cifras.json'), {}).get(pf, {})

    def _salvar_cifra(self, pf, dd):
        self.lab._perfil_ok(pf)
        nome = str(dd.get('nome', '')).strip()[:60]
        if not nome:
            raise ValueError('Dê um nome à cifra.')
        mapa = CT.validar_cifra_propria(dd.get('mapa'))
        arq = os.path.join(self.dados, 'cifras.json')
        todas = armazem.ler(arq, {})
        todas.setdefault(pf, {})[nome] = mapa
        if len(todas[pf]) > 50:
            raise ValueError('Cifras demais; apague alguma.')
        armazem.gravar(arq, todas)
        return {'ok': True}

    def _medir_contas(self, dd):
        datas, origem = CT.datas_dos_concursos(self.dados)
        r = CT.medir(self.res, datas, dd.get('ids') if isinstance(dd.get('ids'), list) else None)
        r['datas_conhecidas'] = len(datas)
        r['origem_das_datas'] = origem
        r['concursos_sem_data'] = len(self.res.lista) - sum(1 for c, _ in self.res.lista if c in datas)
        return r

    @staticmethod
    def _poder(d):
        m = inteiro(d.get('m'), 'm', 10, 1, 60)
        return {'m': m, 'esperado_por_jogo': E.esperado_jogo(m), 'chance_ao_menos_1': round(E.p_ao_menos(m, 1), 4),
                'chance_ao_menos_2': round(E.p_ao_menos(m, 2), 4), 'chance_ao_menos_3': round(E.p_ao_menos(m, 3), 4),
                'sorteios_para_ver': {str(g): E.sorteios_para_ver_ganho(m, g) for g in (0.1, 0.2, 0.3)},
                'zener_20_para_25': E.tentativas_para_ver_taxa(0.2, 0.25), 'dado_16_para_20': E.tentativas_para_ver_taxa(1 / 6, 0.2),
                'recortes': {'14': round(E.prob_algum_falso(14), 4), '154': round(E.prob_algum_falso(154), 4)}}

    def _aprendizado(self):
        out = {'aprende': self.gep.ok, 'motor_grafo': getattr(self.gep,'origem','GEP externo'), 'erro_gep': self.gep.erro or self.lab.aviso_gep, 'grafos': []}
        for nome, fio in (('laboratorio', self.gep), ('motor_treino', self.gep_treino)):
            if not fio.ok:
                out['grafos'].append({'nome': nome, 'erro': fio.erro or 'desligado'})
                continue
            try:
                info = fio.pedir({'acao': 'resumo'})
                info['nome'] = nome + ' · ' + getattr(fio,'origem','GEP externo')
                out['grafos'].append(info)
            except Exception as e:
                out['grafos'].append({'nome': nome, 'erro': str(e)})
        return out


def semear_grafo():
    try:
        gep_lab.semear()
        gep_lab.semear_simbolos()
    except Exception as e:
        print('aviso: grafo GEP não semeado:', e, flush=True)


if __name__ == '__main__':
    preparar_saida_sem_console('laboratorio')
    if '--desktop-test' in sys.argv:
        from scripts.desktop_test import executar as executar_desktop
        pos=sys.argv.index('--desktop-test')
        if len(sys.argv)<=pos+1: sys.exit(2)
        sys.exit(executar_desktop(ProgramaLab,AQUI,VERSAO,sys.argv[pos+1]))
    if '--self-test' in sys.argv:
        from scripts.autoteste import executar
        pos=sys.argv.index('--self-test')
        destino=sys.argv[pos+1] if len(sys.argv)>pos+1 else 'autoteste.json'
        sys.exit(executar(ProgramaLab,AQUI,VERSAO,destino))
    if ja_aberto(PORTA, 'laboratorio') and '--celular' in sys.argv:
        if os.name=='nt':
            import ctypes
            ctypes.windll.user32.MessageBoxW(None,'O Laboratório já está aberto. Clique no botão Celular no cabeçalho para ligar o acesso.', 'Laboratório Esotérico', 0x40)
        else: print('O Laboratório já está aberto. Use o botão Celular.', flush=True)
        sys.exit(0)
    if ja_aberto(PORTA, 'laboratorio') and '--sem-janela' not in sys.argv:
        janela_edge(f'http://127.0.0.1:{PORTA}/', 'laboratorio')
        sys.exit(0)
    if os.getenv("LAB_GEP_SEMEAR") == "1": semear_grafo()
    ProgramaLab('laboratorio', 'Laboratório Esotérico · Treino de Números', AQUI, PORTA, versao=VERSAO).rodar(sem_janela='--sem-janela' in sys.argv)
