# -*- coding: utf-8 -*-
r"""Acrescenta no documento único da lista de domingo a PARTE 2 do item 30: ligação com o MCR (M5) e módulos simbólicos (M6). Claude, 01/12/2026.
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
BACKUP = r'E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_lab_parte2_01dez.docx'
PRINTS = os.path.join(AQUI, 'prints')
EU = 'thread do Laboratório Esotérico (Claude)'
TITULO = '30 – Laboratório Esotérico: acréscimos de 01/12/2026, parte 2 (ligação com o MCR e módulos simbólicos)'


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
    mcr = carregar('../DADOS/ultima_conferencia_mcr.json') if os.path.exists(os.path.join(TESTES, '..', 'DADOS', 'ultima_conferencia_mcr.json')) else None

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
    P('Escrito pelo Claude em 01/12/2026, a pedido do coordenador do projeto, depois da parte 1 desta seção. Código e telas são infraestrutura minha; nada aqui é aprendizado do Nerael. '
      'Muda o estado de duas linhas da tabela 30.2: "Ligação com o MCR" passa de FALTA para TEM (exportação e conferência), e os módulos I Ching, runas, cabala, sigilos e geometria sagrada passam de FALTA para TEM. '
      'Continua faltando a chamada à numerologia completa do ASTRAL e a incorporação das colunas pelo próprio MCR (que é da conversa do MCR).')
    P('Todas as telas novas repetem o aviso: tradição simbólica e cultural, calculada assim; não indica dezena, não prevê sorteio e não promete nada. Os prints usam dados de demonstração.').italic = True

    H2('30.11 Ligação com o MCR (M5)')
    P('O Lab nunca escreve nas pastas do MCR. A ligação tem duas partes, no painel "Ligação com o MCR" do Banco de contas:')
    for t in ['Exportar: gera em PROGRAMA_V1\\SAIDA\\para_o_MCR a tabela tecnicas_por_concurso.csv (um concurso por linha, data, as 6 dezenas e uma coluna c_<técnica> com os acertos de cada uma das 99 técnicas), o catálogo tecnicas_catalogo.csv e um LEIA-ME. Os nomes de coluna são únicos (o teste achou que "concurso_data+x" e "concurso&data+x" colidiam; corrigido).',
              'Conferir: roda a mesma medida pelo núcleo de acaso do próprio MCR (E:\\PROJETOS\\_COMUM\\_NUCLEO_MCR\\mcr_nucleo.py, só leitura, v1.4) num subprocesso com NumPy: embaralha os sorteios entre os concursos, calcula p_embaralhado e corrige com o bh do MCR, e compara com a conta exata do Lab.']:
        B(t)
    if mcr:
        P(f"Resultado da conferência de hoje ({mcr['embaralhamentos']} embaralhamentos, {mcr['tecnicas']} técnicas, 3.089 concursos): {mcr['com_diferenca_mcr']} técnica passa na correção pelo MCR e {mcr['com_diferenca_lab']} pela conta exata. "
          f"Correlação dos dois p: {br(mcr['correlacao_dos_p'], 2)}; diferença média de p: {br(mcr['diferenca_media_de_p'], 3)}. Os dois métodos contam a mesma história: nenhuma técnica se destaca do acaso.")
    P('Os dois nulos não são idênticos, e isso é informação: a conta exata supõe as 60 dezenas igualmente frequentes; o embaralhamento do MCR fixa a frequência que cada dezena de fato teve no histórico '
      '(a dezena 10 saiu 364 vezes contra 309 esperadas, a 26 saiu 250). Por isso, em técnicas cujas dezenas coincidem com as mais frequentes, o p do embaralhamento fica menor que o exato '
      '(o menor, mes_dia&semana+mesma_raiz, tem p exato 0,035 e p do MCR 0,002), mas depois da correção por 99 técnicas o menor q do MCR é 0,20. Quem quiser investigar a frequência desigual das dezenas é tarefa do MCR.')
    P('Também achei, ao usar o p_embaralhado do MCR, que ele é unilateral (quanto maior, mais forte): a primeira versão da conferência o usou como bilateral e dava p ridiculamente baixo para uma técnica. '
      'Corrigido aplicando nos dois lados e dobrando o menor. Isso foi erro meu de uso, não do MCR.')
    foto('22_ligacao_mcr.png', 'Print 22 – Painel da ligação com o MCR: exportar e conferir, com as 12 técnicas de menor p (p exato do Lab, média dos sorteios embaralhados, p e q do MCR).')

    H2('30.12 Módulos simbólicos (M6): aba Símbolos')
    P('Cada módulo diz "tradição X, calculado assim". Tabelas são fatos públicos (nomes e ordens tradicionais) conferidos por testes de estrutura; os textos curtos de sentido são palavras minhas, '
      'não de livro com dono (Wilhelm-Baynes, Faubion e outros ficaram de fora). Nenhum código de terceiros.')
    foto('17_simbolos_iching.png', 'Print 17 – I Ching: consulta por três moedas ou varetas, hexagrama com linhas velhas marcadas (ouro) e o hexagrama relacionado, com a imagem dos trigramas (ex.: "Terra sobre Lago"); tabela dos 64 hexagramas.')
    for t in ['Estrutura: 8 trigramas (linhas de baixo para cima), tabela de 8×8 da sequência do Rei Wen e 64 nomes. Conferência: na sequência tradicional, cada par (2k−1, 2k) é o mesmo desenho de cabeça para baixo, e só 1, 27, 29 e 61 ficam iguais de cabeça para baixo (aí o par é o complemento); o teste exige exatamente isso, além de casos à mão (11 Paz = Terra sobre Céu; 63 = Água sobre Fogo).',
              'Chances: moedas 1/8, 3/8, 3/8, 1/8 para 6, 7, 8, 9 (conferido por enumeração das 8 combinações); varetas 1/16, 5/16, 7/16, 3/16. Nos dois a linha é yin ou yang meio a meio, então cada hexagrama tem chance 1/64; só muda a frequência das linhas mutáveis. Simulação de 12.800 consultas confirma.',
              'Hexagrama relacionado: as linhas velhas viram o oposto (6 e 9). Exemplo à mão: seis 9 (todas yang velhas) = hexagrama 1 que muda para o 2; uma yin velha embaixo de Kun leva ao 24.']:
        B(t)
    foto('18_simbolos_runas.png', 'Print 18 – Runas do Elder Futhark: sorteio sem repor (cada uma com chance 1/24), sentido curto, ætt; "escrever em runas" (transliteração simples) e a tabela das 24.')
    B('24 runas em três ættir de 8 (Fehu a Wunjo, Hagalaz a Sowilo, Tiwaz a Othala); os 6 primeiros nomes formam "futhark"; símbolos no bloco Runic do Unicode (U+16A0 em diante). As ættir são convenção de estudiosos e os nomes são reconstruídos; os sentidos variam entre fontes.')
    foto('19_simbolos_cabala.png', 'Print 19 – Cabala: gematria (letras hebraicas por toque ou colando texto; padrão, grande, ordinal e reduzido) e a Árvore da Vida com 10 sefirot e 22 caminhos, uma letra por caminho.')
    for t in ['Gematria padrão (Mispar Hechrachi): aleph 1 … tav 400, letras finais valem como as normais; o método grande (500 a 900 nas finais) é separado, porque as fontes divergem sobre qual é o "padrão". À mão: אהבה (amor) = 13 = אחד (um); יהוה = 26; חי = 18; שלום = 376 (e 936 no método grande).',
              'Árvore: atribuição hermética da Golden Dawn (caminho 11 = aleph, de Keter a Chokhmah, até o 32 = tav, de Yesod a Malkhut); o teste confere 22 caminhos, 22 letras na ordem, nenhum repetido e todas as sefirot ligadas. Outras escolas numeram diferente (uma fonte lista o caminho 11 como Tet), e a tela avisa.']:
        B(t)
    foto('20_simbolos_sigilos.png', 'Print 20 – Sigilos pelo método da letra: frase de intenção, letras únicas sem vogais ligadas em ordem sobre a roda de 26 letras (começo = círculo verde, fim = traço rosado), com download em SVG.')
    B('O método é atribuído a Austin Osman Spare (The Book of Pleasure, 1913); a pesquisa não achou um passo a passo original, só reconstruções, e a tela diz isso. "Eu quero paz" dá Q R P Z; o SVG é determinístico (mesma frase, mesmo desenho) e os pontos ficam exatamente sobre a roda.')
    foto('21_simbolos_geometria.png', 'Print 21 – Geometria sagrada gerada por fórmula: semente da vida (7 círculos), flor da vida (19 ou 37), vesica piscis (lente com altura √3 vezes a largura), cubo de Metatron (13 círculos e 78 linhas) e espiral áurea; SVG para baixar.')
    B('Nenhum modelo 3D ou desenho de terceiros foi usado (a pesquisa de 30/11 achou licenças incertas ou não comerciais): tudo sai de fórmula. Testes: 7, 19 e 37 círculos, 13 círculos com C(13,2) = 78 linhas, cada círculo da flor passa pelo centro de um vizinho, espiral com razão áurea.')

    H2('30.13 Bases simbólicas no banco de contas')
    P('O I Ching e as runas entraram como três bases novas medíveis (hexagrama do concurso, hexagrama da data, runa da data), com os mesmos mapeamentos e cruzamentos; o banco foi de 48 para 99 técnicas. '
      'Cada técnica nova é mais um recorte olhado, e a correção de Benjamini–Hochberg passou a cobrir as 99. Resultado nos 3.089 concursos: nenhuma passa na correção; a de menor p ajustado tem q em torno de 0,4 pela conta exata.')

    H2('30.14 Fontes e estilos das telas novas')
    tabela(['Peça', 'Fonte / cor', 'Por quê'], [
        ['Letras hebraicas (gematria, Árvore)', 'fonte do sistema: Segoe UI cobre o hebraico; tamanho 1,1 a 1,4 rem nos botões e 15 px na árvore', 'sem baixar fonte; leitura da direita para a esquerda (dir=rtl)'],
        ['Símbolos rúnicos', 'Segoe UI Historic (seguihis.ttf) e Segoe UI Symbol, instaladas no Windows', 'o bloco Runic do Unicode só aparece em fontes históricas'],
        ['Letras da roda do sigilo', 'Arial 11 px; letras usadas em #d9c9a0, as outras em #6c7a89', 'a roda mostra o que ficou e o que saiu'],
        ['Linhas do hexagrama', 'yang inteira e yin partida em #cfd8e3; linhas velhas em #d9c9a0 com a legenda "○ yang velho" ou "× yin velha"', 'a mudança não depende só da cor: tem símbolo e texto'],
        ['Geometria e Árvore', 'traço #d9c9a0 (círculos) e #8fb3d9 (linhas) sobre o fundo escuro, sem preenchimento brilhante', 'conforto visual do doug: nada de neon, nada que pisque'],
    ])

    H2('30.15 Testes desta parte')
    ok = sum(1 for a in atk.values() if a['passou'])
    tabela(['Bateria', 'O que fez', 'Resultado'], [
        ['27 testes novos (teste_simbolos)', 'I Ching (64 hexagramas distintos, regra dos pares do Rei Wen, casos à mão, chances por enumeração e por simulação), runas (24, ættir, sorteio sem repor e uniforme), gematria à mão, Árvore da Vida, sigilos, geometria, bases novas do banco de contas, exportação para o MCR, não-escrita nas pastas do MCR e conferência pelo núcleo do MCR', 'todos passam'],
        ['Ataque pela porta HTTP, ampliado', 'mais 14 entradas ruins nos módulos novos (valores errados, runas 0 ou 99, método inexistente, frase vazia, forma inexistente, cifra com valor 1000, data inválida, 99.999.999 embaralhamentos), 10 entradas boas, frase de 100 mil letras; os módulos novos entraram no fuzz', f'{ok} de {len(atk)} ataques barrados; 0 erro 500'],
    ])
    P('Total do programa até aqui: 113 testes de comportamento, cerca de 1,24 milhão de cenários simulados de honestidade e mais de 6.000 chamadas de ataque com lixo por rodada, sem erro.')

    H2('30.16 Pesquisa online desta parte')
    tabela(['Assunto', 'O que foi usado', 'Fonte'], [
        ['I Ching: moedas e varetas', 'chances 1/8, 3/8, 3/8, 1/8 e 1/16, 5/16, 7/16, 3/16; a tabela de varetas e a de moedas dão as mesmas chances de yin e yang', 'https://en.wikipedia.org/wiki/I_Ching_divination'],
        ['Runas e Unicode', '24 runas, três ættir, bloco Runic U+16A0 a U+16FF; nomes reconstruídos; sentidos variam entre fontes', 'https://en.wikipedia.org/wiki/Elder_Futhark · https://www.unicode.org/charts/PDF/U16A0.pdf'],
        ['Gematria', 'padrão: 1 a 400 e finais iguais às normais; o método grande conta finais como 500 a 900; as fontes divergem sobre o nome do que é "padrão"', 'https://www.torahcalc.com/info/gematria · https://www.jewishvirtuallibrary.org/gematria'],
        ['Árvore da Vida', '10 sefirot e 22 caminhos; caminho 11 = aleph (Keter a Chokhmah) na atribuição da Golden Dawn; outras numerações existem', 'https://en.wikipedia.org/wiki/Tree_of_life_(Kabbalah)'],
        ['Sigilos', 'método da letra atribuído a Spare, The Book of Pleasure (1913); os passos em circulação são reconstruções', 'https://en.wikipedia.org/wiki/Sigil · https://sacred-texts.com/bos/bos286.htm'],
        ['Sequência do Rei Wen', 'a pesquisa não achou uma tabela citável; a tabela do programa foi validada pela regra dos pares (e por 8 casos à mão), não por cópia de fonte', '(sem fonte única; validação por propriedade)'],
    ])

    H2('30.17 O que continua faltando')
    for t in ['Chamada à numerologia completa do ASTRAL (tradicoes.py) dentro do banco de contas.',
              'O MCR incorporar as colunas c_<técnica> como família própria nos seus testes (a entrega está pronta; é da conversa do MCR).',
              'Interpretações textuais por hexagrama e por runa (só estrutura e sentidos curtos foram feitos, para não copiar texto com dono). Se o doug quiser, escrevo textos próprios.',
              'Perfis com senha do Tarô; faixa de 95% nos gráficos de Zener e dado; biblioteca local de exercícios de visão.']:
        B(t)


def main():
    teste = '--teste' in sys.argv
    doc = DOC
    if teste:
        doc = os.path.join(os.environ.get('TEMP', '.'), 'domingo_teste_lab2.docx')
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
            json.dump({'dono': EU, 'desde': time.strftime('%Y-%m-%dT%H:%M:%S'), 'o_que': 'acrescentar parte 2 do item 30 (MCR e símbolos) no fim'}, fh, ensure_ascii=False)
    try:
        d = docx.Document(doc)
        if any(p.text.startswith(TITULO[:60]) for p in d.paragraphs):
            print('seção já existe - não dupliquei')
            return 0
        if not teste:
            os.makedirs(os.path.dirname(BACKUP), exist_ok=True)
            shutil.copy2(DOC, BACKUP)
        n0 = len(d.paragraphs)
        montar(d)
        d.save(doc)
        d2 = docx.Document(doc)
        ok = sum(1 for p in d2.paragraphs if p.text.startswith(TITULO[:60]))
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
