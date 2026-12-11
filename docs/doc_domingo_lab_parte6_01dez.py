# -*- coding: utf-8 -*-
r"""Acrescenta no documento único da lista de domingo a PARTE 6 do item 30: textos de interpretação mais completos (I Ching e runas). Claude, 01/12/2026.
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
BACKUP = r'E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_lab_parte6_01dez.docx'
PRINTS = os.path.join(AQUI, 'prints')
EU = 'thread do Laboratório Esotérico (Claude)'
TITULO = '30 – Laboratório Esotérico: acréscimos de 01/12/2026, parte 6 (textos de interpretação do I Ching e das runas)'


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
    P('Escrito pelo Claude em 01/12/2026. Os textos novos são palavras minhas (infraestrutura minha, não aprendizado do Nerael), escritas do zero a partir do nome tradicional e da imagem de cada símbolo; '
      'não são tradução nem paráfrase de livro com dono.')
    P('Os prints usam dados de demonstração. Toda tela repete o aviso do acaso.').italic = True

    H2('30.31 Textos de interpretação mais completos (I Ching e runas)')
    P('Até a parte 3 cada hexagrama tinha uma frase e uma pergunta, e cada runa uma pergunta. Agora cada símbolo ganhou o seu "outro lado", para a leitura não ficar só otimista:')
    tabela(['Símbolo', 'Texto novo', 'Quantos', 'Exemplo de forma'], [
        ['Trigrama (os 8)', 'qualidade e o risco da qualidade', '8', 'Céu: iniciativa e constância; o risco é a rigidez de quem nunca descansa'],
        ['Hexagrama (os 64)', 'Atenção: o lado que pede cuidado', '64', 'sempre começa por "Cuidado…" e fecha com um motivo'],
        ['Runa (as 24)', 'Sombra: o excesso ou a armadilha do símbolo', '24', 'sempre começa por "Sombra:"'],
    ])
    for t in ['Onde aparece: na ficha do hexagrama (principal e relacionado), logo abaixo da pergunta, com um "Os dois trigramas" que abre as qualidades de cima e de baixo; na tabela dos 64; nas runas sorteadas e na tabela das 24.',
              'Sem promessa: nenhum texto fala do futuro como certeza, de ganho, de sorteio ou de número. O aviso de que são leituras simbólicas do Claude, e não tradução, continua em toda tela.',
              'Arquivo: lab\textos_simbolos2.py. As fichas (API) trazem os campos cuidado, qualidade_baixo, qualidade_cima e sombra.']:
        B(t)
    foto('17_simbolos_iching.png', 'Print 17 (refeito) – I Ching: hexagrama e relacionado com "Para refletir", "Atenção" e "Os dois trigramas".')
    foto('18_simbolos_runas.png', 'Print 18 (refeito) – Runas: cada runa sorteada mostra a reflexão e a sombra.')

    H2('30.32 Testes dos textos')
    ok = sum(1 for a in atk.values() if a['passou'])
    tabela(['Bateria', 'O que fez', 'Resultado'], [
        ['Textos próprios (2 testes novos)', 'os 64 cuidados, as 24 sombras e as 8 qualidades existem, são únicos entre si, têm o tamanho e a abertura combinados, não usam palavras de promessa (acaso, ganho, sorteio, número, previsão), não repetem aberturas de traduções conhecidas; as fichas da API trazem os textos certos para os 64 hexagramas e as 24 runas', 'passam'],
        ['Todo o conjunto de comportamento', 'as sete suítes juntas (Lab, mesa livre, condições, contas, símbolos, ASTRAL e textos, extras)', '139 testes, todos verdes'],
        ['Ataque pela porta HTTP', 'os mesmos ataques e o fuzz de 6.000 chamadas, de novo, com os textos novos no ar', f'{ok} de {len(atk)} ataques barrados; 0 erro 500'],
        ['Passo a passo com balões', 'as conferências do tour de novo, porque a tela de Símbolos ficou maior', f"{tour['total_de_passos_conferidos']} conferências, " + ('todas passam' if tour['tudo_passou'] else 'HÁ FALHAS')],
    ])
    P('O teste de palavras proibidas pegou uma frase minha na primeira passada ("ganhar a discussão", que soava como ganho). Troquei por "vencer a discussão". É para isso que o teste serve: o texto não pode escorregar para linguagem de aposta.')
    P('Total do programa até aqui: 139 testes de comportamento, 76 conferências do tour, cerca de 1,24 milhão de cenários simulados de honestidade e mais de 6.000 chamadas de ataque com lixo por rodada, sem erro.')

    H2('30.33 O que continua em aberto')
    for t in ['O MCR incorporar as colunas n_<técnica> como família própria (a entrega está pronta em SAIDA\para_o_MCR; incorporar é da conversa do MCR).',
              'Perfis com senha do Tarô (o esquema de senha é do Tarô; o Lab lista só perfis sem senha).',
              'Textos de interpretação ainda mais longos, só se o doug quiser: os atuais são curtos de propósito, para provocar reflexão e não para prescrever.']:
        B(t)


def main():
    teste = '--teste' in sys.argv
    doc = DOC
    if teste:
        doc = os.path.join(os.environ.get('TEMP', '.'), 'domingo_teste_lab6.docx')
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
            json.dump({'dono': EU, 'desde': time.strftime('%Y-%m-%dT%H:%M:%S'), 'o_que': 'acrescentar parte 6 do item 30 (textos de interpretação) no fim'}, fh, ensure_ascii=False)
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
