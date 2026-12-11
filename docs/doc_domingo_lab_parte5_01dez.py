# -*- coding: utf-8 -*-
r"""Acrescenta no documento único da lista de domingo a PARTE 5 do item 30: passo a passo com balões (tour guiado) e manual curto, padrão novo do doug para todos os programas. Claude, 01/12/2026.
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
BACKUP = r'E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_lab_parte5_01dez.docx'
PRINTS = os.path.join(AQUI, 'prints')
EU = 'thread do Laboratório Esotérico (Claude)'
TITULO = '30 – Laboratório Esotérico: acréscimos de 01/12/2026, parte 5 (passo a passo com balões e manual curto)'


def br(x, n=1):
    return f'{x:.{n}f}'.replace('.', ',')


def jpg(nome, larg=720, altura_max=2300):
    src = os.path.join(PRINTS, nome) if not nome.startswith('prints_tour') else os.path.join(AQUI, nome)
    dst = os.path.splitext(src)[0] + '_doc.jpg'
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
    tour = carregar('resultado_bancada_tour.json')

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

    def foto(rel, legenda, cm=15.5):
        d.add_picture(jpg(rel), width=Cm(cm))
        P().add_run(legenda).italic = True

    H1(TITULO)
    P('Escrito pelo Claude em 01/12/2026, pelo padrão novo do doug para todos os programas (passo a passo com balões que apontam cada controle, mais um manual curto em documento), passado pelo coordenador. '
      'Código, textos e manual são infraestrutura minha; nada aqui é aprendizado do Nerael.')
    P('Os prints usam dados de demonstração. Toda tela repete o aviso do acaso.').italic = True

    H2('30.28 Passo a passo com balões (tour guiado)')
    P('O Lab usa a peça COMUM do padrão (E:\\PROJETOS\\_COMUM\\TOUR_GUIADO\\tour.js, copiada para PROGRAMA_V1\\web\\tour.js) e registra os seus passos em web\\tour_lab.js. '
      'Cada balão aponta o controle de verdade, com uma seta, e o texto é uma instrução curta ("Primeiro clique aqui…"). Há quatro passo a passo, 38 passos no total:')
    tabela(['Passo a passo', 'Passos', 'O que ensina'], [
        ['Primeiros passos', '12', 'perfil, as abas, o aviso do acaso, e o formulário do Início na ordem de uso (tipo de sorteio, dezenas por jogo, jogos no bloco, como você está, hipótese, começar), o que o acaso diz, letra maior'],
        ['A Mesa de marcação', '13', 'marcar por clique ou arrasto, cor da marcação, linha, cor da matriz, limpar, formato, ordem, tamanho dos números, reproduzir os 10 últimos jogos, painel lateral, técnica, chutes, treino selado'],
        ['Condições e Banco de contas', '7', 'tela Condições, pausa para a vista, calculadora de contas, medir as técnicas, criar a minha técnica, numerologia do ASTRAL, ligação com o MCR'],
        ['Símbolos', '6', 'os cinco módulos: I Ching, runas, cabala, sigilos, geometria sagrada'],
    ])
    foto('prints_tour/tour_principal_passo1.png', 'Print 26 – Primeiros passos: o balão aponta o seletor de perfil, com a seta e o fundo escurecido em volta (o fundo fica travado enquanto o balão está aberto).')
    foto('prints_tour/tour_mesa_passo2.png', 'Print 27 – Passo a passo da Mesa: o balão aponta o controle MARCAÇÃO.')
    for t in ['Como se abre: botão "Passo a passo" no alto (ao lado do selo) e, na tela Instrução (F1), os quatro botões. Na primeira vez que o programa abre, um aviso discreto lembra do botão; nada abre sozinho nem trava.',
              'Dentro do passo a passo: Próximo e Voltar andam; Esc sai; setas e Enter também andam. Cores suaves (fundo claro acinzentado, texto escuro, borda dourada suave), sem piscar nem pulsar; só um esmaecer curto, que some com a preferência de movimento reduzido do sistema.',
              'Texto instrutivo sem prometer nada: os balões repetem que o resultado esperado é igual ao acaso e que o nascimento digitado não é guardado.']:
        B(t)

    H2('30.29 Manual curto em documento')
    P('Arquivo PROGRAMA_V1\\MANUAL_LABORATORIO_ESOTERICO.docx (o botão "Abrir o manual", na Instrução, abre este arquivo). Tem: o que é, o aviso do acaso, oito primeiros passos numerados, cada tela em poucas linhas, '
      'o passo a passo com balões, atalhos e dicas, avisos importantes, onde ficam os dados e o que fazer se algo não aparecer, com 5 prints. O gerador é docs\\montar_manual.py: rodar de novo atualiza o manual com os prints da hora.')

    H2('30.30 Testes do tour')
    ok = sum(1 for a in atk.values() if a['passou'])
    tabela(['Bateria', 'O que fez', 'Resultado'], [
        ['Tour guiado (Chromium, duas janelas: 1440×900 e 1024×680, o mínimo do programa)', 'para cada passo de cada tour: o alvo existe e está visível; o balão cabe inteiro na janela; o balão não cobre o controle apontado; a seta existe; Voltar só fica apagado no primeiro passo; o fundo fica travado; Esc não deixa resto na tela; o último passo marca "visto"; os botões do alto e da Instrução existem; nenhum erro de página',
         f"{tour['total_de_passos_conferidos']} conferências, " + ('todas passam' if tour['tudo_passou'] else 'HÁ FALHAS')],
        ['Ataque pela porta HTTP', 'mais um ataque: o manual existe e é um .docx de verdade (e em teste a ação só devolve o caminho: o ataque não abre o Word do doug)', f'{ok} de {len(atk)} ataques barrados; 0 erro 500'],
    ])
    P('O teste achou um problema real: na janela pequena, o balão do primeiro passo da Mesa cobria 11% da matriz que ele apontava (a matriz é grande demais para o balão caber ao lado). Corrigi apontando para uma única dezena, em vez da matriz inteira.')
    P('Total do programa até aqui: 137 testes de comportamento, 76 conferências do tour, cerca de 1,24 milhão de cenários simulados de honestidade e mais de 6.000 chamadas de ataque com lixo por rodada, sem erro.')


def main():
    teste = '--teste' in sys.argv
    doc = DOC
    if teste:
        doc = os.path.join(os.environ.get('TEMP', '.'), 'domingo_teste_lab5.docx')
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
            json.dump({'dono': EU, 'desde': time.strftime('%Y-%m-%dT%H:%M:%S'), 'o_que': 'acrescentar parte 5 do item 30 (tour guiado e manual) no fim'}, fh, ensure_ascii=False)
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
