# -*- coding: utf-8 -*-
r"""Acrescenta no documento único da lista de domingo a PARTE 3 do item 30: numerologia do ASTRAL no banco de contas, textos próprios de hexagramas e runas e a correção pedida pelo MCR. Claude, 01/12/2026.
Mesmas regras da parte 1: só ACRESCENTA no fim, não duplica, trava FORJA\TRAVA_DOCUMENTO_DOMINGO.json, Word fechado, backup antes, --teste trabalha numa cópia."""
import json
import os
import shutil
import subprocess
import sys
import time

import docx
from docx.shared import Cm
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
TESTES = os.path.join(AQUI, '..', 'testes')
DOC = r'C:\Users\Douglas\Downloads\LISTA DESENVOLVER DOMINGO 9.00 - DESENVOLVIMENTO.docx'
TRAVA = r'C:\Users\Douglas\Downloads\ARCH-NEURAL 3D-MNLS v3\FORJA\TRAVA_DOCUMENTO_DOMINGO.json'
BACKUP = r'E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_lab_parte3_01dez.docx'
PRINTS = os.path.join(AQUI, 'prints')
EU = 'thread do Laboratório Esotérico (Claude)'
TITULO = '30 – Laboratório Esotérico: acréscimos de 01/12/2026, parte 3 (numerologia do ASTRAL, textos próprios e correção do catálogo do MCR)'


def br(x, n=1):
    return f'{x:.{n}f}'.replace('.', ',')


def jpg(nome, larg=720, altura_max=2300):
    src = os.path.join(PRINTS, nome)
    dst = os.path.join(PRINTS, os.path.splitext(nome)[0] + '_doc.jpg')
    im = Image.open(src).convert('RGB')
    if im.height > altura_max:
        im = im.crop((0, 0, im.width, altura_max))
    im = im.resize((larg, int(im.height * larg / im.width)))
    im.save(dst, quality=82)
    return dst


def carregar(nome):
    with open(os.path.join(TESTES, nome), encoding='utf-8') as f:
        return json.load(f)


def montar(d):
    estilo_tab = next((t.style.name for t in d.tables if t.style is not None), None)
    H1, H2 = (lambda t: d.add_heading(t, 1)), (lambda t: d.add_heading(t, 2))
    P = d.add_paragraph
    B = lambda t: d.add_paragraph(t, style='List Bullet')
    atk = carregar('resultado_bancada_ataque.json')['ataques']

    def tabela(cab, linhas):
        t = d.add_table(rows=1, cols=len(cab))
        if estilo_tab:
            t.style = estilo_tab
        for i, c in enumerate(cab):
            t.rows[0].cells[i].text = c
            for run in t.rows[0].cells[i].paragraphs[0].runs:
                run.bold = True
        for l in linhas:
            cel = t.add_row().cells
            for i, c in enumerate(l):
                cel[i].text = str(c)
        d.add_paragraph('')

    def foto(nome, legenda, cm=15.5):
        d.add_picture(jpg(nome), width=Cm(cm))
        P().add_run(legenda).italic = True

    H1(TITULO)
    P('Escrito pelo Claude em 01/12/2026, a pedido do coordenador do projeto e, no item 30.20, do MCR. Código e textos são infraestrutura minha; nada aqui é aprendizado do Nerael. '
      'Atualiza o fim da parte 2: a numerologia completa do ASTRAL e os textos de interpretação, que estavam em "continua faltando", agora existem.')
    P('As telas repetem o aviso: tradição simbólica, calculada assim; não indica dezena, não prevê sorteio e não promete nada. Os prints usam dados de demonstração.').italic = True

    H2('30.18 Numerologia completa do ASTRAL no banco de contas')
    P('O plano do Lab mandava reaproveitar, não refazer, a numerologia do português que o ASTRAL (item 28) já tem. O Lab agora IMPORTA a função numerologia(nome, data, hoje, particulas) do arquivo astral/tradicoes.py '
      'em só leitura (sem copiar código, sem escrever na pasta do ASTRAL, nem arquivos de bytecode) pela ponte lab/ponte_astral.py, que confere o contrato: nome e ordem dos parâmetros, a tabela de letras igual à do Lab e um resultado de referência. '
      'Se o ASTRAL mudar, a tela avisa em vez de calcular errado.')
    foto('23_numerologia_astral.png', 'Print 23 – Numerologia completa (pelo ASTRAL) no Banco de contas: nome de registro, nascimento, dia de referência e a opção de contar ou não as partículas; mostra cada palavra letra por letra, a soma, o caminho de vida, a expressão, a alma, a personalidade e os ciclos pessoais, sempre com a conta à vista. Embaixo, a medida de ano, mês e dia pessoais contra o acaso.')
    for t in ['Regras do ASTRAL (as mesmas que a tela mostra): tira o acento, Ç conta como C, apóstrofo e hífen somem, partículas (da, de, do, dos, das, e) contam ou não conforme a caixa, Y é consoante, números mestres 11, 22 e 33 não se reduzem.',
              'Conferido à mão nos testes: "Ana", nascida em 31/01/2000, dá soma 7 (1+5+1) e caminho de vida 7 (31→4, 1→1, 2000→2: 4+1+2); "Maria da Silva" dá 24 + 5 + 18 = 47 com as partículas (expressão 11, número mestre) e 42 sem elas (expressão 6). A soma do ASTRAL bate com a conta pitagórica do próprio Lab em 5 nomes com acento, ç, hífen e apóstrofo.',
              'Medida contra o acaso: o ano, o mês e o dia pessoais (que dependem do nascimento e da data do concurso) viram 3 bases × 3 mapeamentos = 9 técnicas, aplicadas só aos concursos depois do nascimento. Com um nascimento de teste, nos 3.089 concursos nenhuma das 9 passa na correção (p ajustado 0,69), igual ao acaso.',
              'Privacidade: a data de nascimento digitada NÃO é guardada (nem arquivo, nem grafo, nem registro do servidor). O teste de ataque faz as chamadas e depois varre todos os arquivos da sessão atrás da data; não acha.',
              'Aviso na própria tela: cada data de nascimento experimentada é outro conjunto de 9 técnicas; testar várias datas aumenta a chance de achar algo só por sorte.']:
        B(t)

    H2('30.19 Textos próprios curtos para hexagramas e runas')
    foto('17_simbolos_iching.png', 'Print 17 – I Ching com o texto curto e a pergunta para refletir de cada hexagrama (o consultado e o relacionado) e, na tabela dos 64, a leitura simbólica de cada um.')
    foto('18_simbolos_runas.png', 'Print 18 – Runas com o sentido curto, uma pergunta de reflexão por runa e a ætt.')
    for t in ['64 hexagramas: uma frase que evoca a situação do símbolo e uma pergunta de reflexão. 24 runas: uma pergunta de reflexão cada. Todos escritos do zero por mim, a partir do nome tradicional e da imagem dos trigramas.',
              'NÃO são tradução nem paráfrase de Wilhelm-Baynes, Legge ou outro livro com dono, e a tela diz isso. O teste confere que nenhuma abertura famosa de tradução aparece.',
              'Não falam de futuro nem de resultado: o teste reprova qualquer texto com "vai acontecer", "garante", "certeza", "aposta", "dezena", "sorteio", "ganhar", "prever" e semelhantes; também exige texto de 10 a 130 letras, pergunta terminada em "?" e nenhum texto repetido.']:
        B(t)

    H2('30.20 Correção pedida pelo MCR no arquivo de entrega')
    P('O MCR, ao varrer o arquivo tecnicas_por_concurso.csv, pediu (1) uma coluna n_<técnica> com quantas dezenas cada técnica marcou em cada concurso, porque o esperado muda por concurso, e (2) conferir sete técnicas cuja média de acertos era cerca do dobro do esperado do catálogo. Os dois pontos estavam certos.')
    for t in ['Causa do ponto 2: o catálogo antigo guardava o número de dezenas de UM concurso (o 3089). Nele, as duas bases de cada cruzamento davam o mesmo grupo e a união ficava com 6 dezenas; mas essas técnicas marcam de 6 a 14 dezenas conforme o concurso. Nas sete, o n médio real é 12,9 (mesma_raiz) e 11,4 (mesma_terminacao): esperado real cerca de 1,29 e 1,14, e a média de acertos observada bate (1,307 e 1,121).',
              'Correção: o arquivo ganhou as colunas n_<técnica> (206 colunas, 3.089 linhas) e o catálogo passou a trazer n médio, mínimo e máximo, o esperado médio por jogo e a média de acertos observada. O LEIA-ME traz a conta do esperado por concurso: n × 6/60, com variância n × (6/60) × (54/60) × (60 − n)/59.',
              'Teste novo: nenhuma das 99 técnicas pode ficar a mais de 4,5 desvios-padrão do esperado do catálogo (um erro de fator 2 daria mais de 30), e as sete técnicas apontadas têm de ter n médio acima de 11 e n máximo maior que o mínimo.',
              'O veredito do Lab não muda: a medida do Lab já usava o n certo por concurso (probabilidade exata com número variável de dezenas), e nenhuma técnica passa na correção, nem pela conta exata nem pelo embaralhamento do núcleo do MCR.']:
        B(t)

    H2('30.21 Testes desta parte')
    ok = sum(1 for a in atk.values() if a['passou'])
    tabela(['Bateria', 'O que fez', 'Resultado'], [
        ['15 testes novos (teste_astral_textos)', 'contrato com o ASTRAL, tabela de letras igual, contas à mão (Ana; Maria da Silva com e sem partículas), ciclos pessoais, entradas ruins, não-escrita na pasta do ASTRAL, contrato quebrado detectado, medida pessoal sem efeito e com efeito injetado, só concursos depois do nascimento, 64 textos e 24 reflexões', 'todos passam'],
        ['1 teste novo na ligação com o MCR', 'esperado do catálogo contra a média observada nas 99 técnicas; n_<técnica> bate com a conta direta', 'passa'],
        ['Ataque pela porta HTTP', 'mais um ataque: privacidade da data de nascimento (varre arquivos, grafo e registro) e entradas ruins das contas novas (nome como lista, data inválida, nome vazio)', f'{ok} de {len(atk)} ataques barrados; 0 erro 500'],
    ])
    P('Total do programa até aqui: 129 testes de comportamento, cerca de 1,24 milhão de cenários simulados de honestidade e mais de 6.000 chamadas de ataque com lixo por rodada, sem erro.')

    H2('30.22 O que continua faltando')
    for t in ['O MCR incorporar as colunas c_<técnica> e n_<técnica> como família própria nos seus testes (a entrega está pronta e corrigida; é da conversa do MCR).',
              'Perfis com senha do Tarô; faixa de 95% nos gráficos de Zener e dado; biblioteca local de exercícios de visão.',
              'Textos mais longos de interpretação, se o doug quiser (hoje são frases curtas e perguntas, para não copiar texto com dono).']:
        B(t)


def main():
    teste = '--teste' in sys.argv
    doc = DOC
    if teste:
        doc = os.path.join(os.environ.get('TEMP', '.'), 'domingo_teste_lab3.docx')
        shutil.copy2(DOC, doc)
    else:
        fim = time.time() + 40 * 60
        while os.path.exists(TRAVA):
            try:
                with open(TRAVA, encoding='utf-8') as fh:
                    t = json.load(fh)
            except (ValueError, OSError):
                t = {}
            if t.get('dono') == EU or time.time() - os.path.getmtime(TRAVA) >= 20 * 60:
                break
            if time.time() > fim:
                print('TRAVADO por', t.get('dono'), '- esperei 40 min e não mexi')
                return 2
            time.sleep(20)
        r = subprocess.run(['powershell', '-NoProfile', '-Command', '(Get-Process WINWORD -ErrorAction SilentlyContinue | Measure-Object).Count'], capture_output=True, text=True)
        if r.stdout.strip() not in ('0', ''):
            print('Word aberto - não mexi')
            return 3
        with open(TRAVA, 'w', encoding='utf-8') as fh:
            json.dump({'dono': EU, 'desde': time.strftime('%Y-%m-%dT%H:%M:%S'), 'o_que': 'acrescentar parte 3 do item 30 (numerologia ASTRAL, textos, catálogo MCR) no fim'}, fh, ensure_ascii=False)
    try:
        d = docx.Document(doc)
        if any(p.text.startswith(TITULO) for p in d.paragraphs):
            print('seção já existe - não dupliquei')
            return 0
        if not teste:
            os.makedirs(os.path.dirname(BACKUP), exist_ok=True)
            shutil.copy2(DOC, BACKUP)
        n0 = len(d.paragraphs)
        montar(d)
        d.save(doc)
        d2 = docx.Document(doc)
        ok = sum(1 for p in d2.paragraphs if p.text.startswith(TITULO))
        print(f'{"TESTE em cópia" if teste else "documento"}: parágrafos {n0} → {len(d2.paragraphs)}; imagens {len(d2.inline_shapes)}; seção nova {ok}/1')
        return 0 if ok == 1 else 1
    finally:
        if not teste and os.path.exists(TRAVA):
            try:
                with open(TRAVA, encoding='utf-8') as fh:
                    dono = json.load(fh).get('dono')
                if dono == EU:
                    os.remove(TRAVA)
            except Exception:
                pass


if __name__ == '__main__':
    sys.exit(main())
