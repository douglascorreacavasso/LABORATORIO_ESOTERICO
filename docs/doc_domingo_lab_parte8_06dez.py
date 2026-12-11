# -*- coding: utf-8 -*-
r"""Acrescenta no documento único da lista de domingo a PARTE 7 do item 30: versão de celular (deitado), acesso por PIN (peça comum), design e testes. Claude, 01/12/2026.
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
BACKUP = r'E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_lab_parte8_06dez.docx'
PRINTS = os.path.join(AQUI, 'prints')
EU = 'thread do Laboratório Esotérico (Claude)'
TITULO = '30 – Laboratório Esotérico: acréscimos de 06/12/2026, parte 8 (mesas de sigilos, pontos riscados e pêndulo)'


def br(x, n=1):
    return f'{x:.{n}f}'.replace('.', ',')


def jpg(nome, larg=720, altura_max=2300):
    src = os.path.join(PRINTS, nome) if not nome.startswith('prints_') else os.path.join(AQUI, nome)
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
    cel = carregar('resultado_bancada_celular.json')
    aca = carregar('resultado_bancada_pendulo_acaso.json')

    def tabela(cab, linhas):
        t = d.add_table(rows=1, cols=len(cab))
        if estilo_tab:
            t.style = estilo_tab
        for i, c in enumerate(cab):
            t.rows[0].cells[i].text = c
            for run in t.rows[0].cells[i].paragraphs[0].runs:
                run.bold = True
        for l in linhas:
            cel_ = t.add_row().cells
            for i, c in enumerate(l):
                cel_[i].text = str(c)
        d.add_paragraph('')

    def foto(rel, legenda, cm=15.5):
        d.add_picture(jpg(rel), width=Cm(cm))
        P().add_run(legenda).italic = True

    H1(TITULO)
    P('Escrito pelo Claude em 06/12/2026, a pedido do doug: uma mesa para criar e desenvolver pontos riscados e sigilos e outra para os gráficos de vibração (radiestesia, pêndulo), com vários padrões prontos para várias finalidades, a comparação de qual é melhor e pesquisa antes. '
      'Código e telas são infraestrutura minha; nada aqui é aprendizado do Nerael.')
    P('Os prints usam dados de demonstração. Sigilo, ponto riscado e radiestesia são prática tradicional: o programa trata como tradição e não promete efeito.').italic = True

    H2('30.39 Onde as mesas ficam (decisão)')
    P('O doug pediu que as duas mesas ficassem num programa só e deixou para mim analisar qual: o Feitiço Guiado ou outro, lembrando que o Guiado tem cara de grimório. Decidi pelo Laboratório Esotérico. Motivos: visual neutro; já tem o motor do teste cego com alvo trancado e conta exata do acaso (o que o pêndulo precisa para ser honesto); já tem a aba Símbolos (I Ching, runas, cabala, sigilo simples); '
      'já tem o celular deitado, o passo a passo com balões e o manual. O Feitiço Guiado tem pilha própria, visual de grimório e nenhum motor estatístico. As mesas ficaram em abas novas ("Sigilos e pontos" e "Pêndulo"); a aba Símbolos > Sigilos continua, com um aviso apontando a mesa nova. '
      'Os módulos de dados e de motor são independentes e podem ser levados para o Feitiço Guiado se o doug preferir (o coordenador avisou o Feitiço para não duplicar).')

    H2('30.40 Mesa de sigilos e pontos riscados')
    tabela(['Peça', 'O que faz'], [
        ['Intenções prontas', '16: calma, foco, memória, coragem, proteção, limites, sono, trabalho, dinheiro, relações, comunicação, criatividade, saúde, intuição, gratidão, recomeço (frase, planeta e linha de ponto sugeridos)'],
        ['Métodos', 'letras condensadas (Spare/Carroll): tira repetidas e vogais e junta o traço de cada letra num monograma; roda de letras (versão A–Z); quadrado planetário: o caminho da frase sobre os 7 quadrados de Agrippa; estudo de ponto riscado: formas da literatura dentro de um círculo'],
        ['Quadrados de Agrippa', 'Saturno 3×3 a Lua 9×9, todos conferidos por conta no teste (números de 1 a n², soma igual em linhas, colunas e diagonais, constante n(n²+1)/2)'],
        ['Ponto riscado', '18 elementos e 8 linhas (símbolos básicos, mar, lua e amor, mata, universo, luz, proteção, cura). Cada elemento traz a sua leitura na tradição e a fonte; onde a fonte é fraca (páginas de divulgação), o texto diz. Rosa de Mager ficou de fora: não achei fonte. É estudo de composição: na Umbanda o ponto é traçado com pemba pela entidade, no culto, e o significado é dado pela casa'],
        ['Desenho', 'determinístico (sha256 da frase, do método e da variação); SVG escuro (pastel, sem brilho) e para imprimir (fundo claro); roda e quadrado dependem só da frase, letras e ponto têm variação'],
        ['Padrões prontos', '16 intenções × 4 métodos = 64 desenhos, clicáveis para abrir na mesa'],
        ['Qual é melhor', 'mede, nas 16 frases: unicidade (frases diferentes, desenhos diferentes), sensibilidade (trocar uma letra muda o desenho), segmentos, cruzamentos, comprimento, se revela a frase e se é fácil refazer à mão. O ponto fica fora da conta porque não nasce da frase. Não mede se "funciona": isso não é mensurável'],
        ['Biblioteca', 'por perfil (visitante só olha), até 300 itens, com opção de esconder a frase; arquivar não apaga'],
    ])
    foto('prints_mesas/01_sigilos_criar.png', 'Print 33 – Mesa de sigilos: criar com letras condensadas.')
    foto('prints_mesas/02_sigilos_ponto.png', 'Print 34 – Estudo de ponto riscado, com o que cada forma costuma significar e o aviso.')
    foto('prints_mesas/04_sigilos_prontos.png', 'Print 35 – Padrões prontos: 16 intenções por 4 métodos.')
    foto('prints_mesas/05_sigilos_comparar.png', 'Print 36 – Qual método é melhor: só o que se pode medir.')

    H2('30.41 Mesa de pêndulo e gráficos de radiestesia')
    P('Pesquisei na internet gráficos de radiestesia e a lógica de construção. Achei bastante material de divulgação e pouca fonte detalhada sobre a construção original (Chaumery e Bélizal, Bovis); por isso o programa reproduz só o que se sustenta: setores iguais (180° ÷ N no leque, 360° ÷ N na rosa), ponto de partida no centro, rótulos na borda, e marca cada gráfico com a fonte e o grau de confiança. '
      'Regras que praticantes citam (tamanho mínimo de 15 × 15 cm, alinhamento norte-sul) ficam registradas como alegação da prática. Os números do biômetro de Bovis vêm de divulgação sem verificação independente e ficam com confiança baixa.')
    tabela(['Peça', 'O que faz'], [
        ['19 gráficos', 'perguntas (sim/não, sim/não/reformule), medidas (porcentagem, escala 0 a 10, números 0 a 9, alfabeto), tempo (relógio, dias, meses, turno, fases da Lua), lugar (direções), símbolos (cores, chakras, elementos, estado de ânimo), vibração (baixa/média/alta, polaridade, Bovis); cada um com para quê, como usar, fonte e confiança'],
        ['Números de cada gráfico', 'posições, acaso (1 ÷ posições), bits por resposta, largura do setor em graus (abaixo de 10° o programa avisa "difícil de ler") e quantas tentativas um teste cego precisa (poder de 80%) para mostrar o dobro do acaso ou 10 pontos acima dele'],
        ['Montar o meu', 'de 2 a 24 posições, leque ou rosa; prévia sem guardar; até 100 por perfil'],
        ['Teste cego', 'o programa sorteia a posição certa de cada tentativa e a tranca; a tela só recebe um selo (sha256 de sessão, número, alvo e sal); o alvo só chega depois do palpite selado, e o selo pode ser conferido. Instrumento: pêndulo, varetas, só intuição ou dedo. Bloco de 5 a 100 tentativas, um aberto por perfil'],
        ['Leitura honesta', 'placar contra o acaso exato (binomial), faixa de 95% de quem só chuta e a frase em palavras ("dentro da faixa de quem só chuta: igual ao acaso"); acumulado por gráfico e instrumento'],
        ['Qual é melhor', 'compara posições, bits, setor e tentativas; não compara qual "funciona", porque testes controlados de pêndulo ficam no acaso (efeito ideomotor)'],
    ])
    foto('prints_mesas/11_pendulo_alfabeto.png', 'Print 37 – Gráficos: o alfabeto, com os números do que se pode medir.')
    foto('prints_mesas/14_pendulo_teste_tentativa.png', 'Print 38 – Teste cego: só o selo da tentativa aparece; o alvo está trancado.')
    foto('prints_mesas/16_pendulo_resultado.png', 'Print 39 – Resultado do teste contra o acaso exato.')
    foto('prints_mesas/c4_pendulo_graficos.png', 'Print 40 – Pêndulo no celular deitado (844×390).')

    H2('30.42 Testes das mesas')
    ok = sum(1 for a in atk.values() if a['passou'])
    novos = [k for k in atk if k.startswith(('5k', '5l', '5m', '5n', '5o', '5p'))]
    casos = aca['casos']
    linhas_aca = ['%s: acerto médio %s (acaso %s), %s dos testes chamados "acima do acaso"' % (k.replace(':', ' · '), br(v['acerto_medio'] * 100, 1) + '%', br(v['acaso'] * 100, 1) + '%', br(v['testes_chamados_acima_do_acaso'] * 100, 1) + '%') for k, v in casos.items()]
    tabela(['Bateria', 'O que fez', 'Resultado'], [
        ['Comportamento (testes\\teste_mesas.py, 18 testes)', 'os 7 quadrados são mágicos; desenho determinístico, sensível à frase e à variação; 16 intenções × 4 métodos geram SVG válido; entradas inválidas dão erro; o alvo nunca aparece antes do palpite e o selo confere depois; placar contra o acaso exato; alvos sorteados de verdade (100 tentativas); visitante não grava; ações pelo servidor de verdade', '18 de 18 passam'],
        ['Ataque pela porta HTTP', 'entradas ruins e boas das 20 ações novas, visitante, o alvo não vaza por nenhuma resposta, 40 selagens simultâneas da mesma tentativa (só 1 passa), frase de 100 mil letras, arquivos íntegros, e o fuzz de 6.000 chamadas incluindo as ações novas', f'{ok} de {len(atk)} ataques barrados ({len(novos)} novos das mesas); 0 erro 500'],
        ['Pendulista que só chuta (testes\\bancada_pendulo_acaso.py)', f"{aca['sessoes_por_caso']} testes de {aca['tentativas_por_sessao']} tentativas por caso, chutando ao acaso ou sempre a mesma posição, em 3 gráficos: o programa só pode chamar de 'acima do acaso' perto de 5% das vezes e o acerto médio tem de ficar em 1 ÷ posições", 'passa; ' + '; '.join(linhas_aca)],
        ['Passo a passo (testes\\bancada_tour.py)', 'agora 6 passo a passo (2 novos das mesas), em quatro janelas de PC e celular', f"{tour['total_de_passos_conferidos']} conferências, " + ('todas passam' if tour['tudo_passou'] else 'HÁ FALHAS')],
        ['Celular (testes\\bancada_celular.py)', 'as duas abas novas entraram na volta por todas as telas nos seis tamanhos; sem rolagem lateral e sem botão pequeno', f"{cel['conferencias']} conferências, " + ('todas passam' if cel['tudo_passou'] else 'HÁ FALHAS')],
        ['Testes anteriores', 'teste_lab, simbolos, extras, condições, contas, mesa livre, astral, celular', 'todos continuam passando (51+28+8+9+14+12+17+13)'],
    ])
    P('Achados durante o desenvolvimento: guardar um sigilo sem informar a variação gravava "nulo" e o item não abria depois (corrigido; coberto pelo teste da biblioteca); a mesma frase em lista era aceita (agora é recusada); o botão "Outra variação" não fazia nada nos métodos que só dependem da frase (a tela agora esconde a variação neles e diz por quê); '
      'o cabeçalho com 12 abas ocupava três linhas no PC (agora duas). Na primeira conta do comparativo, trocar a vogal da frase não mudava os métodos que tiram vogais; passei a trocar uma consoante.')

    H2('30.43 Limites e o que continua em aberto')
    for t in ['Nada aqui mede ou promete efeito de sigilo, ponto riscado ou pêndulo; o programa diz isso nas telas. O comparativo dos sigilos mede só propriedades do desenho.',
              'Fonte fraca: a construção original dos gráficos de radiestesia (Chaumery, Bélizal, Bovis) não foi achada em detalhe; as leituras de vários elementos de ponto riscado vêm de páginas de divulgação e da literatura acadêmica citada (Lody); o texto marca a confiança. Se o doug tiver material melhor, entra.',
              'Teste no celular de verdade do doug (só emulação), e a pasta de impressão em papel dos gráficos (tamanho real) não foi conferida numa impressora.',
              'Intenções e gráficos que o doug quiser a mais (cura, abertura de caminhos, afastar inveja…) entram como dados novos, sem mexer no motor.',
              'A parte 7 (celular) e esta parte 8 só foram para este documento quando o Word estava fechado; a página de feedback está em Downloads\\Feedbacks, pasta 14.']:
        B(t)


def main():
    teste = '--teste' in sys.argv
    doc = DOC
    if teste:
        doc = os.path.join(os.environ.get('TEMP', '.'), 'domingo_teste_lab8.docx')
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
            json.dump({'dono': EU, 'desde': time.strftime('%Y-%m-%dT%H:%M:%S'), 'o_que': 'acrescentar parte 8 do item 30 (mesas de sigilos e pêndulo) no fim'}, fh, ensure_ascii=False)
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
