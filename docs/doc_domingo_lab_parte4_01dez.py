# -*- coding: utf-8 -*-
r"""Acrescenta no documento único da lista de domingo a PARTE 4 do item 30: técnica criada pelo doug com registro cumulativo de recortes, pausas para a vista, faixa do Zener e ligações aprendidas. Claude, 01/12/2026.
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
BACKUP = r'E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_lab_parte4_01dez.docx'
PRINTS = os.path.join(AQUI, 'prints')
EU = 'thread do Laboratório Esotérico (Claude)'
TITULO = '30 – Laboratório Esotérico: acréscimos de 01/12/2026, parte 4 (minha técnica, pausas para a vista e faixa do Zener)'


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
    P('Escrito pelo Claude em 01/12/2026, a pedido do doug (desenvolver sem pausa) pelo coordenador do projeto. Código e telas são infraestrutura minha; nada aqui é aprendizado do Nerael. '
      'Fecha três itens que estavam em "continua faltando" nas partes anteriores: a faixa de 95% em Zener e dado, a biblioteca de exercícios para a vista e a criação de técnicas pelo doug com correção honesta.')
    P('Os prints usam dados de demonstração. Toda tela repete o aviso do acaso.').italic = True

    H2('30.23 Banco de contas: criar a minha técnica, com registro cumulativo de recortes')
    foto('24_minha_tecnica.png', 'Print 24 – Criar a minha técnica: de 1 a 3 contas do banco (nove bases, incluindo as de I Ching e runas), como elas viram dezenas e, com mais de uma conta, união ou interseção. A tela mostra quantas técnicas já foram olhadas, a chance de alguma parecer especial só por sorte e o p ajustado por TODAS as olhadas.')
    for t in ['O problema que isto resolve: o doug pode inventar combinações à vontade, e quem olha muita coisa sempre acha algo. Por isso o programa guarda o registro cumulativo das técnicas olhadas (arquivo recortes_olhados.json) e a correção de Benjamini–Hochberg usa o registro inteiro, não só a técnica da vez.',
              'As 99 técnicas do banco contam como olhadas desde o começo (na primeira técnica do doug o programa mede as 99 que faltarem no registro): sem isso, a primeira combinação criada seria medida como se fosse a única. Refazer a mesma combinação não conta duas vezes.',
              'Combinações novas que o banco fixo não tinha: três bases juntas, e a interseção (só as dezenas que todas as bases apontam). Combinação que deixa menos de 30 concursos aplicáveis é recusada, em vez de dar número sem sentido.',
              'Exemplo da própria tela: data + dia da semana + hexagrama da data → mesma raiz digital, em 3.089 concursos: 5.634 acertos contra 5.584,8 esperados (+49,2), p = 0,412, p ajustado por 100 técnicas olhadas = 0,766: igual ao acaso.',
              'Testes: validação das entradas; a interseção é subconjunto de cada base e a união contém todas; o registro cresce em 1 por técnica nova e não por repetida; sem efeito injetado quase nunca destaca; com efeito injetado, destaca; combinação sem concursos suficientes é recusada.']:
        B(t)

    H2('30.24 Pausas e exercícios para a vista (aba Condições)')
    foto('25_pausas_para_a_vista.png', 'Print 25 – Pausas e exercícios para a vista, com a pausa guiada de 20 segundos (contagem regressiva na tela) e, em cada exercício, o nível de evidência e a fonte.')
    for t in ['Biblioteca LOCAL e fixa (nada é buscado na internet quando o programa roda), com seis itens: regra 20-20-20, piscar de propósito, distância e altura da tela, trocar o foco de perto para longe, descansar com as palmas, conforto de luz e contraste.',
              'Cada item mostra o nível de evidência com franqueza: "recomendação de oftalmologistas" (regra 20-20-20, piscar, distância, luz, a partir de notas da American Academy of Ophthalmology e do Harvard Health) ou "sem evidência forte (conforto)" (foco perto-longe e palmas, de guias de conforto). A tela diz que o óculos de luz azul não é recomendado pela AAO para cansaço de tela.',
              'Aviso: são cuidados de conforto, não tratam doença nem corrigem a visão; se o incômodo continuar, procure um oftalmologista. O teste reprova textos com "cura", "tratamento", "melhora a visão", "garante" ou qualquer ligação com acertar números.',
              'Pesquisa online de hoje: https://aao.org/newsroom/news-releases/detail/protect-your-eyes-in-home-office · https://aao.org/newsroom/news-releases/detail/protect-your-eyes-from-too-much-screen-time · https://www.health.harvard.edu/staying-healthy/effective-tips-for-reducing-eye-strain · https://www.which.co.uk/news/article/quick-and-easy-ways-to-reduce-digital-eye-strain-aShNu2j1JEd2. A busca não achou página do NHS; a nota da imprensa especializada diz que há pouca pesquisa sobre o efeito exato da regra 20-20-20 e que exercícios "de ioga ocular" têm evidência fraca, e a tela repete isso.']:
        B(t)

    H2('30.25 Faixa de 95% em Zener e dado, e ligações aprendidas pelo grafo')
    foto('11_precisao.png', 'Print 11 (atualizado) – Precisão: as curvas de Zener e do dado agora têm a faixa exata de 95% (binomial) e a linha do acaso, como as de dezenas.')
    foto('15_aprendizado.png', 'Print 15 (atualizado) – Aprendizado: além dos dois grafos, a tabela das ligações que o uso mais reforçou ou enfraqueceu, com o número de vezes e o aviso de que poucas vezes não é padrão.')
    for t in ['A faixa dos gráficos de Zener (20%) e dado (16,7%) vem da conta binomial exata em até 40 pontos da curva; o teste confere cada ponto contra a conta direta e que a faixa sempre contém a linha do acaso.',
              'As ligações vêm do arquivo do grafo do Lab (só leitura): as mais mexidas pelos treinos e chutes conferidos, com o peso, o número de usos e quantas vezes ficaram acima ou abaixo do acaso. O mesmo cuidado das Condições vale: recorte pequeno é só descrição.']:
        B(t)

    H2('30.26 Testes desta parte')
    ok = sum(1 for a in atk.values() if a['passou'])
    tabela(['Bateria', 'O que fez', 'Resultado'], [
        ['8 testes novos (teste_extras)', 'faixa exata no Zener e no dado; ligações aprendidas pelo grafo (episódios com feedback); biblioteca de exercícios (fonte, nível, textos sem promessa); minha técnica (validação, união e interseção, registro cumulativo, sem efeito e com efeito injetado, recusa por poucos concursos)', 'todos passam'],
        ['Isolamento corrigido', 'o teste de que o Lab não escreve fora de si comparava a pasta inteira do Tarô, que é viva (outra conversa edita e roda testes ali); agora compara os arquivos que o Lab importa e a pasta de dados dele, além do MCR e da planilha da Mega', 'passa'],
        ['Ataque pela porta HTTP', 'mais dois ataques: entradas ruins da "minha técnica" (7 casos) e entradas boas das ações novas (o registro de recortes passa de 99 para 100)', f'{ok} de {len(atk)} ataques barrados; 0 erro 500'],
    ])
    P('Total do programa até aqui: 137 testes de comportamento, cerca de 1,24 milhão de cenários simulados de honestidade e mais de 6.000 chamadas de ataque com lixo por rodada, sem erro.')

    H2('30.27 O que continua faltando')
    for t in ['O MCR incorporar as colunas c_<técnica> e n_<técnica> como família própria nos seus testes (a entrega está pronta; é da conversa do MCR).',
              'Perfis com senha do Tarô (hoje o Lab lista só os sem senha; o esquema de senha é do Tarô e eu não quero copiá-lo).',
              'Textos longos de interpretação, se o doug quiser.']:
        B(t)


def main():
    teste = '--teste' in sys.argv
    doc = DOC
    if teste:
        doc = os.path.join(os.environ.get('TEMP', '.'), 'domingo_teste_lab4.docx')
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
            json.dump({'dono': EU, 'desde': time.strftime('%Y-%m-%dT%H:%M:%S'), 'o_que': 'acrescentar parte 4 do item 30 (minha técnica, vista, Zener) no fim'}, fh, ensure_ascii=False)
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
