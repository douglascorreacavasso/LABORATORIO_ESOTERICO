# -*- coding: utf-8 -*-
r"""Acrescenta no documento único da lista de domingo a PARTE 9 do item 30: retorno do doug de 06/12 aplicado (Sigilos motor 2.0 pelas receitas do GPT,
aba Símbolos refeita, pêndulo ampliado). Claude, 07/12/2026.
Mesmas regras das partes anteriores: só ACRESCENTA no fim, não duplica, trava FORJA\TRAVA_DOCUMENTO_DOMINGO.json, Word fechado, backup antes, --teste trabalha numa cópia."""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import doc_domingo_lab_parte8_06dez as P8  # noqa: E402  (reaproveita trava, backup, jpg e main)

P8.BACKUP = r'E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_lab_parte9_07dez.docx'
P8.TITULO = '30 – Laboratório Esotérico: acréscimos de 07/12/2026, parte 9 (retorno do doug aplicado: Sigilos 2.0, Símbolos refeitos, pêndulo ampliado)'


def montar(d):
    estilo_tab = next((t.style.name for t in d.tables if t.style is not None), None)
    H1, H2 = (lambda t: d.add_heading(t, 1)), (lambda t: d.add_heading(t, 2))
    P = d.add_paragraph
    B = lambda t: d.add_paragraph(t, style='List Bullet')
    banc = P8.carregar('resultado_bancada_sigilos_v2.json')
    tour = P8.carregar('resultado_bancada_tour.json')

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
        d.add_picture(P8.jpg(rel), width=P8.Cm(cm))
        P().add_run(legenda).italic = True

    H1(P8.TITULO)
    P('Escrito pelo Claude em 07/12/2026. O doug avisou que a aba de Sigilos tinha ignorado as receitas e regras do GPT que ele mandou, e que Símbolos, Cabala, Runas e I Ching estavam incompletos. '
      'Recuperei da conversa a especificação inteira e o retorno dele palavra por palavra e refiz. Código e telas são infraestrutura minha; nada aqui é aprendizado do Nerael.')

    H2('30.44 Sigilos: motor 2.0 pelas receitas do GPT')
    for s in ['Intérprete da frase em três modos (literal, por conceito, composto): núcleo, ação, qualificador e complemento com pesos; 16 intenções com planeta, molde, receita, onda, polígono e conector próprios.',
              'Motor 01, monograma: receitas M01-A a D (haste, curva, diagonal, bilateral) e fusão de traços parecidos (ângulo < 8°, distância < 3%, sobreposição > 65%), com registro de qual letra cedeu.',
              'Motor 02, roda modular: um percurso por palavra, 7 padrões de arranjo, laço para letra dobrada, conector de menor custo C = 0,35D + 0,30I + 0,20A + 0,15O.',
              'Motor 03, quadrados planetários: as 7 matrizes conferidas por conta, receitas QP-01 a QP-07, casas compartilhadas marcadas.',
              'Motor 04, composição integrada em 7 camadas (contorno, eixos, geometria sagrada, núcleo, módulos, conexões, terminações), 12 moldes, 10 receitas INT-01 a INT-10, 5 níveis de complexidade, de 5 a 10 candidatos com nota Q = 0,25L + 0,20U + 0,20F + 0,15S + 0,10H + 0,10R menos P = 0,35I + 0,25D + 0,20O + 0,20V.',
              'Tela com quatro colunas e, em cada uma, Ver receita, Ver camadas, Animar a construção, Baixar colorido e Baixar para imprimir; escolha de quais métodos entram na composição; módulos em JSON com a origem de cada traço.',
              'Pedido do doug aplicado: contorno em círculo perfeito ou onda suave pela frequência da frase, geometria sagrada alinhada dentro do círculo e uma letra no centro que representa a frase inteira.']:
        B(s)
    foto('prints_07dez/ui_sig2_sono.png', 'Print 40 – Motor 2.0: as quatro colunas (Sono e sonhos, complexo).')

    H2('30.45 Aba Símbolos refeita')
    for s in ['Desenhar a intenção: escreve o que quer; a soma das letras vira a frequência simbólica, que escolhe a forma da geometria sagrada e as ondas do contorno; cada palavra vira um anel; letra-síntese no centro.',
              'Sigilo de palavras: duas ou três palavras viram monogramas sobrepostos no mesmo centro, girados pelo polígono da frase, ligados por uma curva.',
              'Cabala: português → hebraico (tradução pelo dicionário pequeno ou transliteração pelo som, com a regra à vista), gematria, letras marcadas nos caminhos da Árvore da Vida, traço do nome na Árvore, rosa de 22 pétalas e quadrado do planeta da sefirá; fichas das 10 sefirot (na vida, número, nome divino, arcanjo, coro de anjos, planeta, dia, pedra, planta, metal, cor, sombra, caminhos) e tabela dos 22 caminhos (letra, valor, astro, arcano).',
              'Runas: até 3 palavras viram runas desenhadas por traços, com a letra embaixo; modo resumo (cada runa uma vez, tamanho pela repetição, as outras em volta quase ligadas num polígono) ou modo todas (na ordem, ligadas por estrela regular); as 24 runas explicadas à vista.',
              'I Ching: explicação simples do que é; jogada linha a linha com as 3 moedas à vista; treino de chute (inteira ou partida) com placar contra o acaso de 50%; no fim, a figura do agora e a de para onde caminha.']:
        B(s)
    foto('prints_07dez/ui_simb_cabala.png', 'Print 41 – Cabala a partir do português.')
    foto('prints_07dez/ui_simb_runas.png', 'Print 42 – Sigilo de runas e as 24 runas.')

    H2('30.46 Pêndulo ampliado')
    for s in ['Montar o meu: caixa grande para escrever até 120 palavras, em meia-lua ou círculo; acima de 32 o desenho usa anéis; modo por regiões ("Região: item, item"); aviso de palavra repetida.',
              'Gráfico do corpo por regiões com o quadro "foto do consulente 3 x 4" no centro, também em círculo e por sistemas; aviso de que não diagnostica.',
              '18 gráficos novos (de 19 para 37) e dois grupos novos de botões: Corpo e Vida.']:
        B(s)

    H2('30.47 Testes')
    c = banc['criterios']
    banc.setdefault('total_ciclos', sum(v['ciclos'] for v in banc['categorias'].values()))
    banc.setdefault('total_falhas', sum(v['falhas'] for v in banc['categorias'].values()))
    tabela(['Teste', 'O que confere', 'Resultado'], [
        ['Bancada de 100 mil (testes\\bancada_sigilos_v2.py)', 'fusão, monogramas, roda, conexões, quadrados, pontos, integração e exportação, com as metas da especificação',
         f"{banc['total_ciclos']} ciclos, {banc['total_falhas']} falhas; matrizes {c['matrizes_validas_pct']}%, sequência {c['sequencia_preservada_pct']}%, origem {c['origem_preservada_pct']}%, repetição {c['repetibilidade_pct']}%, "
         f"cruzamentos acidentais {c['cruzamentos_acidentais_no_otimizado']}, cortados {c['elementos_cortados']}, traços redundantes {c['tracos_redundantes']}, atribuições religiosas {c['atribuicoes_religiosas_inventadas']}"],
        ['Comportamento (testes\\teste_simbolos_v2.py)', '16 intenções × 4 colunas; repetível e sensível à frase; nada cortado; Cabala (transliteração, gematria conferida à mão, fichas); runas; palavras sobrepostas; moedas do I Ching com chances 1/8, 3/8, 3/8, 1/8', '18 de 18 passam'],
        ['Passo a passo (testes\\bancada_tour.py)', 'passos novos de Símbolos e Sigilos 2.0, em quatro janelas', f"{tour['total_de_passos_conferidos']} conferências, " + ('todas passam' if tour['tudo_passou'] else 'HÁ FALHAS')],
        ['Anteriores', 'teste_simbolos, teste_mesas, teste_lab', '28 de 28; 18 de 18; 50 de 51 (o erro foi o Tarô aberto em outro programa travando um arquivo que o teste lê; não é do Lab)']])
    P('Na primeira rodada de 100 mil deram 5 falhas: 1 traço que sobrava depois da fusão (a fusão agora roda de novo depois de ajustar a escala) e 4 alarmes falsos do detector de palavras proibidas, que achava "exu" dentro de palavra sorteada (agora procura palavra inteira e ignora o que veio da frase digitada).')

    H2('30.48 O que ainda não fiz')
    for s in ['Editar as conexões à mão em cima do desenho.', 'Aprender com as imagens de referência de pontos riscados (as 7 que o doug mandou).',
              'Pêndulo: o doug disse que ainda falta ajustar; preciso que ele diga o que viu de errado (se era a janela antiga aberta, basta fechar e abrir o Lab).',
              'Conferir no celular de verdade (só emulação).']:
        B(s)


P8.montar = montar

if __name__ == '__main__':
    sys.exit(P8.main())
