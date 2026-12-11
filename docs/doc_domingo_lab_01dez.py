# -*- coding: utf-8 -*-
r"""Acrescenta no documento único da lista de domingo a seção "30 – Laboratório Esotérico: acréscimos de 01/12/2026" (Claude, 01/12/2026).
Regra do doug: o programa é conferido contra o documento e o que foi feito a mais entra aqui, com print de cada tela, explicação, fontes, estilos e pesquisa online.
- Só ACRESCENTA no fim; não mexe no texto existente; não duplica.
- Trava FORJA\TRAVA_DOCUMENTO_DOMINGO.json (uma conversa por vez; abandonada após 20 min). Word aberto: sai sem mexer.
- Backup antes: E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_lab_esoterico_01dez.docx.
- --teste: trabalha numa cópia."""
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
BACKUP = r'E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_lab_esoterico_01dez.docx'
PRINTS = os.path.join(AQUI, 'prints')
EU = 'thread do Laboratório Esotérico (Claude)'
TITULO = '30 – Laboratório Esotérico: acréscimos de 01/12/2026 (programa novo, conferido contra este documento)'


def jpg(nome, larg=720, altura_max=2300):
    """cópia menor em JPEG (recorta o topo das páginas muito compridas) para não inchar o documento"""
    src = os.path.join(PRINTS, nome)
    dst = os.path.join(PRINTS, os.path.splitext(nome)[0] + '_doc.jpg')
    im = Image.open(src).convert('RGB')
    if im.height > altura_max:
        im = im.crop((0, 0, im.width, altura_max))
    im = im.resize((larg, int(im.height * larg / im.width)))
    im.save(dst, quality=82)
    return dst


def br(x, n=1):
    """número com vírgula decimal (português)"""
    return f'{x:.{n}f}'.replace('.', ',')


def carregar(nome):
    with open(os.path.join(TESTES, nome), encoding='utf-8') as f:
        return json.load(f)


def montar(d):
    estilo_tab = next((t.style.name for t in d.tables if t.style is not None), None)
    H1, H2 = (lambda t: d.add_heading(t, 1)), (lambda t: d.add_heading(t, 2))
    P = d.add_paragraph
    B = lambda t: d.add_paragraph(t, style='List Bullet')
    hon = carregar('resultado_bancada_honestidade.json')['cenarios']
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
    P('Escrito pelo Claude em 01/12/2026. Código e telas são infraestrutura minha; nada aqui é aprendizado autônomo do Nerael. O que o grafo do programa aprende são '
      'pesos de ligações do USO do doug (formato, ordem, condição, acerto contra o acaso), com origem uso_programa ou douglas_feedback; dados simulados entram como simulacao_propria.')
    P('Aviso que aparece no alto de TODAS as telas: treino de percepção e de contas simbólicas. O resultado esperado, enquanto os dados não disserem o contrário, é igual ao acaso. '
      'O programa não prevê sorteio, não indica aposta e não promete nada.')
    P('Os prints desta seção foram tirados com dados de DEMONSTRAÇÃO simulados (chutes aleatórios de quem não sabe nada), em pasta temporária; nenhuma nota ou acerto nelas é do doug.').italic = True

    H2('30.1 Onde está e como abrir')
    tabela(['O quê', 'Onde'], [
        ['Programa (abre como janela do Windows)', r'E:\PROJETOS\LABORATORIO ESOTERICO\PROGRAMA_V1\LAB.bat  (porta 47875; mesmo Python do Tarô)'],
        ['Leia-me, estado e histórico', r'PROGRAMA_V1\LEIAME.md e E:\PROJETOS\LABORATORIO ESOTERICO\ESTADO.md'],
        ['Dados do programa', r'PROGRAMA_V1\DADOS\ (blocos, chutes selados, técnicas, cifras; resultados da Mega copiados com origem e sha256)'],
        ['Grafos (contrato GEP V1, validados)', r'E:\NERAEL_GEP\laboratorio.gep.sqlite e motor_treino.gep.sqlite (este é comum ao Tarô e à Neuróbica)'],
        ['Backup da tela original da Mega', r'E:\PROJETOS\LABORATORIO ESOTERICO\MATERIAL_BASE\BACKUP_MEGA_PRE_TELA_01DEZ (com SHA256_DA_COPIA.txt)'],
        ['Testes e prints', r'PROGRAMA_V1\testes (testes) e PROGRAMA_V1\docs\prints (prints)'],
        ['Relatórios', r'C:\Users\Douglas\Downloads\RELATORIOS_SAIDA_CLAUDE_douglas.cavasso\01DEZ_laboratorio_esoterico'],
    ])

    H2('30.2 Conferência contra o que este documento pede para o item 30')
    tabela(['O que o documento pede', 'Estado', 'Prova / observação'], [
        ['Extrair da Mega a tela que já existia (formatos de reorganização, marcação por desenho, últimos jogos) e melhorar a lógica', 'TEM',
         'A Mesa é a tela Tkinter (laboratorio_esoterico.py) extraída: coluna MARCAÇÃO/LINHA/MATRIZ/LIMPAR, cartões quadrados, 6 formatos dela + 14 da matriz web = 19 formatos, P/M/G, "Reproduzir" (agora com os 10 últimos jogos REAIS; a original sorteava jogos de exemplo), técnica, meus chutes. Os 11 ordenamentos de dezenas da matriz web também.'],
        ['Acervo dos números dos jogos, ver os últimos 10', 'TEM', '3.089 concursos (1 a 3089), validados um a um (6 dezenas distintas e em ordem, sem buraco). Matriz e mandala da Mega atualizadas além do 2955, até o 3089; os 500 jogos antigos batem 100% com o MCR (0 divergências). Backup antes.'],
        ['Medir se a minha precisão aumenta', 'TEM', 'Precisão: uma série por tipo e por m, nunca somadas, com curva, linha do acaso e faixa exata de 95%.'],
        ['Mesmo sistema de treino do Tarô, motor único', 'TEM', 'O Lab importa o motor do Tarô (só leitura, sem copiar) com teste de contrato; se a assinatura mudar, desliga só Zener e dado e avisa.'],
        ['Cartas de Zener virtuais e dado', 'TEM', 'Zener 25 cartas (5 de cada, acaso 1 em 5) e dado 30 (acaso 1 em 6), alvo trancado antes, faixa pela conta binomial exata.'],
        ['Tabela de treino: quantas vezes, quanto demorei para cansar, por semana, horário, cansado ou estressado, qual formato', 'TEM', 'Aba Condições: treinos por semana, tempo por posição no bloco, cansaço, estresse 1 a 5, horário e formato, cada recorte com n e p ajustado.'],
        ['Sugestões e apontamentos sobre o que fazer para melhorar', 'PARCIAL', 'Só aparece sugestão que passou na correção de recortes E se confirmou em dados novos; senão "nenhuma diferença detectável". Cuidados (pausa, vista) saem sem teste. Falta: pesquisa de treinos de visão na internet (o plano manda uma biblioteca local de exercícios com fonte).'],
        ['Brincadeira do chute (passado e futuro, várias sequências, conferir depois e ver onde acertei)', 'TEM', 'Passado às cegas (concurso real escondido, só os 10 anteriores à vista) e chute selado do futuro (impressão sha256, não edita nem apaga, conferência automática quando o resultado entra).'],
        ['Banco enorme de contas numéricas, técnicas de cruzamento', 'PARCIAL', '48 técnicas medíveis (6 bases × 3 mapeamentos + cruzamentos de duas bases) e calculadora com cifra pitagórica, caldeia e cifra do doug. Faltam gematria, I Ching, runas, cabala e sigilos (marco M6), e a chamada à numerologia do ASTRAL.'],
        ['Aprendizado de máquina que cria variáveis e melhora sozinho', 'PARCIAL', 'O grafo GEP guarda pesos por diferença ao acaso e passa no validador do contrato. NÃO há modelo que "preveja": contra o sorteio da Mega o resultado esperado é igual ao acaso, e o programa mede isso em vez de prometer.'],
        ['"Com base nos seus números, o futuro mais provável é este"', 'NÃO FEITO, DE PROPÓSITO', 'A Mega é um sorteio desenhado para ser aleatório. O programa não sugere "o mais provável"; compara a leitura do doug com o acaso. Decisão do doug se quiser outra coisa.'],
        ['Ligação com o MCR (desenhos marcados como mais uma família medida)', 'FALTA', 'Marco M5 do plano. O dado da Mega já vem do MCR (somente leitura).'],
    ])

    H2('30.3 Telas (print de cada uma)')
    foto('01_inicio.png', 'Print 1 – Início: novo bloco de dezenas (tipo de sorteio, m, jogos, como está, estresse, hipótese), "O que o acaso diz" (68,3% de acertar ao menos 1 marcando 10; cerca de 600 jogos para ver +0,1) e séries até agora.')
    foto('02_mesa_grade_tecnica.png', 'Print 2 – Mesa de marcação no formato Grade 6×10 (o da tela original), com 6 números marcados, uma linha desenhada e o painel "Detalhes da Técnica". Cartões e coluna de cores como na tela original; cor da matriz, da marcação e da linha editáveis.')
    foto('03_formatos_da_mesa.png', 'Print 3 – Os 19 formatos da Mesa (6 da tela original + os 14 da matriz web; "grade" é o mesmo 6×10). As formas foram redesenhadas com passos iguais para os 60 cartões ficarem clicáveis (o menor cartão tem 21 px; a distância entre centros nunca fica abaixo de 27 px).', cm=15.5)
    foto('04_mesa_meus_chutes.png', 'Print 4 – Meus chutes: concurso alvo (só futuros), chute de 6 a 30 dezenas, como você está, estresse; chutes selados com impressão e, depois, a conferência ao lado do que o acaso daria.')
    foto('05_mesa_ultimos_jogos.png', 'Print 5 – Últimos jogos reais: clicar num jogo destaca as dezenas dele na matriz (amarelo suave, não entra na marcação).')
    foto('06_mesa_reproduzindo.png', 'Print 6 – Reproduzindo os 10 últimos jogos reais: uma dezena por vez, no mínimo 0,4 s entre trocas (nunca mais que 2,5 por segundo), com pausa antes de limpar.')
    foto('07_treino_marcando.png', 'Print 7 – Treino selado: alvo trancado com impressão sha256, contador "10 de 10 dezenas", confiança e anotação; o botão Selar só liga com exatamente m dezenas.')
    foto('08_treino_revelado.png', 'Print 8 – Revelação: verde = acertou, tracejado dourado = saiu e você não marcou, rosado = marcou e não saiu; frase honesta ("um jogo só não diz nada").')
    foto('09_zener_escolhendo.png', 'Print 9 – Cartas de Zener: os 5 símbolos desenhados em traço, alvo trancado antes.')
    foto('10_zener_revelado.png', 'Print 10 – Zener revelado, com o acaso de 20%.')
    foto('11_precisao.png', 'Print 11 – Precisão: uma série por tipo e por m, curva (azul), linha do acaso (tracejada lilás) e faixa exata de 95% (sombra).')
    foto('12_condicoes.png', 'Print 12 – Condições (recorte do topo): cuidados, treinos por semana, tempo por posição, e por série as sugestões ou "nenhuma sugestão" com o motivo. Recorte com menos de 30 jogos fica em cinza ("cedo para dizer").')
    foto('13_banco_de_contas.png', 'Print 13 – Banco de contas (recorte do topo): calculadora (texto, data, concurso, cifra) e a medida das 48 técnicas contra o acaso, com correção de Benjamini–Hochberg.')
    foto('14_blocos_feitos.png', 'Print 14 – Blocos feitos: resultado de um bloco (acertos, esperado, faixa de 95%, p), quantos jogos com 0, 1, 2… acertos contra o que o acaso daria, e jogo a jogo.')
    foto('15_aprendizado.png', 'Print 15 – Aprendizado: os dois grafos (nós, arestas, episódios) e o aviso de autoria.')
    foto('16_ajuda.png', 'Print 16 – Instrução (F1): o aviso do acaso na primeira linha, como treinar, por que a régua do acaso e por que olhar muitos recortes engana.')

    H2('30.4 Como funciona por dentro')
    for t in ['Treino selado: o programa sorteia 6 de 60 e TRANCA (sal + sha256) antes do palpite; a tela só vê a impressão. m (quantas dezenas se marca) fica no contrato do bloco; blocos com m diferente nunca se somam.',
              'Conta do acaso: hipergeométrica exata (marcando 10 de 60, o esperado é 1,0 acerto por jogo, variância 0,7627) e soma de jogos por convolução exata; Zener e dado pela binomial exata. Acima de 300 jogos numa célula, curva normal com média e variância exatas (dito na tela).',
              'Passado às cegas: um concurso real antigo fica escondido; só os 10 jogos anteriores aparecem, rotulados "jogo -1…-10" (sem o número do concurso); ordens por frequência e atraso usam só jogos anteriores; o mesmo concurso nunca volta para o mesmo perfil.',
              'Muitos recortes enganam: olhando 14 formatos, a chance de ao menos um parecer especial só por sorte é 51%; com 154 combinações, 99,96%. Defesas: n fixo, hipótese antes, Benjamini–Hochberg, confirmação em dados novos, recorte com menos de 30 jogos só descrito.',
              'Parar quando "melhora" também engana: olhando a cada jogo e parando quando p ≤ 5%, o falso positivo vai a cerca de 21%; com n fixo no contrato fica em 4,3%. Por isso blocos incompletos continuam contando na precisão.',
              'Chute do futuro: série própria (dezenas|futuro|m), não somada ao treino às cegas nem ao sorteio do programa; a conferência entra no grafo como douglas_feedback.',
              'Grafo: episódio por jogo (formato, ordem, cansaço, horário, estresse, dezenas) nos dois arquivos; o peso só muda pela diferença ao acaso (nota = 0,5 + (acertos − esperado)/12). Estrutura semeada (60 dezenas, 19 formatos, 11 ordens, regras) é claude_infraestrutura.',
              'Não escreve na pasta da Mega, do MCR nem do Tarô, nem no cérebro (.ngb): teste de isolamento por hash antes e depois de uma sessão inteira.']:
        B(t)

    H2('30.5 Fontes (tipos de letra) – o que de fato aparece')
    tabela(['Uso', 'Fonte pedida no código', 'Fonte que aparece neste computador', 'Tamanho'], [
        ['Texto, botões, tabelas', 'Segoe UI Variable, depois Segoe UI', 'Segoe UI (a Variable não está instalada)', '17 px (base); A+ sobe para 20 e 23'],
        ['Títulos (Matriz de Números, painéis)', 'Constantia, Palatino Linotype, Georgia', 'Constantia', '1,4 rem (h2) e 1,08 rem (h3)'],
        ['Números dos cartões da matriz', 'Arial, negrito (como a tela original)', 'Arial bold', 'proporcional ao cartão; P 0,9× · M 1,25× · G 1,6× (a escala da tela original)'],
        ['Impressão sha256 e números das tabelas', 'Consolas / algarismos tabulares', 'Consolas; Segoe UI com tabular-nums', '0,9 rem'],
        ['Rótulos da coluna de cores (MARCAÇÃO, LINHA…)', 'a do texto, negrito, espaçada', 'Segoe UI bold', '0,62 rem'],
    ])

    H2('30.6 Estilos (cores, tamanhos e por quê)')
    tabela(['Peça', 'Cor', 'Contraste medido', 'Por quê'], [
        ['Fundo da página', '#1c2127 → #252d37 (cinza-azulado)', 'texto #e9edf2 sobre o fundo: 13,8:1', 'regra do conforto visual do doug: nada de neon, nada que pisque ou gire'],
        ['Texto fraco', '#aeb9c6', '7,0:1 sobre o cartão', 'subtítulos e explicações'],
        ['Faixa do aviso do acaso', 'fundo lilás translúcido, texto #d6cbe8', '8,6:1', 'a mesma cor lilás marca a "linha do acaso" nos gráficos: lilás = o que o acaso daria'],
        ['Cartão da matriz', 'cor da matriz (padrão #2b3440; o doug escolhe), contorno cinza', 'número #eef2f6: 11,2:1', 'a tela original usava #F0F0F0 claro; o padrão aqui é escuro e suave, e a cor continua editável'],
        ['Marcação', '#90ee90 (o verde da tela original), número escuro', '11,3:1', 'mantida como a original'],
        ['Linha', '#8fb3d9 (a original usava #0000FF, que some no escuro)', '—', 'azul claro calmo'],
        ['Destaque dos últimos jogos', '#e6d49b (amarelo suave)', '10,9:1', 'a original usava "yellow" puro'],
        ['Acertou / saiu e não marcou / errou', '#a9d6bd / contorno tracejado #d9c9a0 / #c98e8e', '10,0:1 e 5,9:1', 'três sinais que não dependem só da cor (preenchido, tracejado, rosado)'],
    ])
    for t in ['Tema escuro único por enquanto (o doug tem visão sensível); a coluna de cores permite clarear a matriz.',
              'Letra grande por padrão e botão A+; nenhuma animação além da reprodução dos 10 jogos, que troca no máximo 2,5 vezes por segundo.',
              'Cartões: o menor tem 21 px de lado, abaixo dos 24 px do mínimo AA da WCAG 2.5.8, mas todos os centros ficam a 27 px ou mais um do outro, o que cumpre a exceção de espaçamento da própria regra. O desenho a passo igual é o que permite isso nos formatos de contorno (círculo, triângulo, cruz, ampulheta).',
              'Honestidade visual: a linha do acaso e a faixa de 95% aparecem ao lado de toda curva; em Zener e dado o gráfico ainda não tem a faixa (próximo ajuste).']:
        B(t)

    H2('30.7 Pesquisa online feita para estas telas')
    tabela(['Assunto', 'O que foi usado', 'Fonte'], [
        ['Piscadas', 'no máximo 3 por segundo (ou abaixo do limiar); o programa nunca passa de 2,5 trocas por segundo e a animação só acende uma dezena de cada vez', 'https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold'],
        ['Tamanho do alvo clicável', '24 × 24 px, ou espaçamento entre alvos pequenos (círculo de 24 px de diâmetro sem encostar em outro alvo)', 'https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum'],
        ['Contraste do texto', '4,5:1 no mínimo, também no tema escuro; as razões foram medidas com a fórmula da WCAG nas cores reais (tabela 30.6)', 'https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html'],
        ['Treinadores de percepção (Zener, ESP)', 'o que existe não sela o alvo nem mostra o acaso; mensagens de incentivo por faixa de acertos NÃO foram copiadas', 'https://github.com/alexthebake/intuition-trainer · https://github.com/briannicholls/esp-frontend · https://en.wikipedia.org/wiki/Zener_cards'],
        ['Livro-razão de palpites registrados antes e conciliados depois, com grupo de controle', 'ideia de arquitetura do chute selado (código escrito do zero)', 'https://github.com/LeilaoMi/LottoLab (MIT)'],
        ['Cifras definíveis pelo usuário e varredura por valor', 'ideia para o banco de contas e a cifra própria (nenhum código copiado)', 'https://github.com/dlascelles/Arithmos (MIT)'],
        ['Muitos testes ao mesmo tempo', 'Benjamini–Hochberg; Bem (2011) como caso de falha de reprodução', 'https://en.wikipedia.org/wiki/Benjamini%E2%80%93Hochberg_procedure · https://en.wikipedia.org/wiki/Daryl_Bem'],
        ['Pesquisa mais ampla (30/11 e 01/12)', 'licenças, o que não copiar (AGPL, Faubion, Wilhelm-Baynes) e lacunas', r'C:\Users\Douglas\Downloads\PESQUISA_PROFUNDA_DOMINGO\30_LAB_ESOTERICO.md e PLANOS_CONSTRUCAO\30_LAB_ESOTERICO_PLANO.md'],
    ])

    H2('30.8 Testes e resultados (números reais desta data)')
    h1, h2, h3, h4, h5, h6 = (hon[k] for k in ('1_chute_puro', '2_recortes_BH', '3_efeito_injetado', '4_espiar_e_parar', '5_motor_real', '6_condicoes_sugestoes'))
    tabela(['Bateria', 'O que fez', 'Resultado'], [
        ['Testes de comportamento (86)', 'estatística contra enumeração e frações exatas, 19 formatos (60 cartões, sem sobrepor, dentro da caixa), dados da Mega, treino selado, passado às cegas, chute selado, Zener e dado, técnicas, condições, banco de contas, isolamento por hash', 'todos passam (4 arquivos em PROGRAMA_V1\\testes)'],
        ['Honestidade – chute puro', f"{h1['blocos']:,} blocos de {h1['jogos_por_bloco']} jogos, m = {h1['m']}, só chutando".replace(',', '.'), f"{br(h1['fracao_acima_da_faixa']*100, 1)}% acima da faixa de 95% (meta ≤ 5%); média {h1['media_de_acertos']} contra {h1['esperado']} esperado"],
        ['Honestidade – muitos recortes', f"{h2['sessoes']:,} sessões olhando {h2['recortes_por_sessao']} recortes de {h2['jogos_por_recorte']} jogos".replace(',', '.'), f"sem correção, {br(h2['achou_algo_especial_sem_correcao']*100, 0)}% achariam algo 'especial' só por sorte; com Benjamini–Hochberg, {br(h2['achou_algo_especial_com_BH']*100, 1)}%"],
        ['Honestidade – efeito de verdade', f"{h3['repeticoes']} repetições de +0,3 acerto por jogo em {h3['jogos']} jogos (efeito medido {h3['efeito_medido_por_jogo']})", f"detectado em {br(h3['detectado']*100, 0)}% (meta ≥ 80%)"],
        ['Honestidade – espiar e parar', f"{h4['repeticoes']:,} pessoas olhando a cada jogo até {h4['ate_jogos']}".replace(',', '.'), f"{br(h4['olhando_a_cada_jogo_e_parando_quando_p_ate_5pct']*100, 0)}% falsos positivos olhando a cada jogo; {br(h4['n_fixo_no_contrato']*100, 1)}% com n fixo"],
        ['Honestidade – motor de verdade', f"{h5['blocos']} blocos passando por iniciar, selar e fechar (arquivo, impressão, conta)", f"{br(h5['fracao']*100, 1)}% acima da faixa"],
        ['Honestidade – condições e sugestões', f"{h6['conjuntos_sem_efeito']:,} conjuntos sem efeito e {h6['conjuntos_com_efeito']} com efeito injetado".replace(',', '.'), f"sem efeito, {br(h6['com_sugestao_sem_efeito']*100, 1)}% geram sugestão; com efeito, {br(h6['achou_o_formato_certo']*100, 0)}% acham o formato certo"],
        ['Ataque pela porta HTTP', 'servidor de verdade, caminhos proibidos, corpo ruim, corrida de 40 selagens, selagem fora de ordem, chute para o passado, resultado colado errado, edição de chute selado, 6.000 chamadas com lixo', f"{sum(1 for a in atk.values() if a['passou'])} de {len(atk)} ataques barrados; 0 erros 500; nenhum alvo trancado vazou; arquivos íntegros"],
    ])
    if os.path.exists(os.path.join(TESTES, 'resultado_bancada_milhao.json')):
        m = carregar('resultado_bancada_milhao.json')['cenarios']
        a, b, c, e = (m[k] for k in ('1_chute_puro', '2_recortes_BH', '3_efeito_injetado', '4_espiar_e_parar'))
        P(f"Rodada grande pedida pelo doug (1 milhão de ciclos), mesma bancada com mais cenários: {a['blocos']:,} blocos de chute puro, {br(a['fracao_acima_da_faixa']*100, 2)}% acima da faixa de 95% (meta ≤ 5%); "
          f"{b['sessoes']:,} sessões olhando 14 recortes, {br(b['achou_algo_especial_sem_correcao']*100, 1)}% achariam algo 'especial' sem correção e {br(b['achou_algo_especial_com_BH']*100, 2)}% com Benjamini–Hochberg; "
          f"{c['repeticoes']:,} repetições com efeito de +0,3 por jogo, detectado em {br(c['detectado']*100, 1)}%; {e['repeticoes']:,} pessoas espiando a cada jogo, {br(e['olhando_a_cada_jogo_e_parando_quando_p_ate_5pct']*100, 0)}% de falso positivo contra {br(e['n_fixo_no_contrato']*100, 1)}% com n fixo. "
          f"Total desta rodada: {carregar('resultado_bancada_milhao.json')['total_de_cenarios_simulados']:,} cenários simulados.".replace(',', '.'))
    P('O ataque achou 3 falhas do próprio programa, já corrigidas: ação com tipo errado dava erro 500; chute para o concurso 0 era aceito como "próximo"; resultado colado sem número dava erro 500. '
      'O teste de dados achou que a fonte das datas (ASTRAL) traz os concursos 2931 e 2932 com a mesma data (23/10/2025): o programa avisa e não corrige a fonte.')

    H2('30.9 Banco de contas: o que a medida mostrou')
    P('As 48 técnicas foram aplicadas aos 3.089 concursos e medidas contra o acaso exato. Nenhuma passou na correção de Benjamini–Hochberg (a de menor p ajustado ficou em 0,31). '
      'Sem a correção, 5 das 48 teriam p abaixo de 0,05 (o acaso sozinho daria cerca de 2): é exatamente o autoengano que a correção evita. Resultado igual ao acaso, como o ASTRAL já tinha registrado para o céu.')

    H2('30.10 O que ficou para depois e decisões do doug')
    for t in ['M5: ligação com o MCR/SUTIL (os desenhos marcados como mais uma família de padrão) e a numerologia completa do ASTRAL dentro do banco de contas.',
              'M6: I Ching, runas, cabala, sigilos e geometria sagrada, um módulo por vez, com fonte de domínio público ou texto próprio.',
              'Perfis com senha do Tarô (hoje o Lab lista só os sem senha), faixa de 95% nos gráficos de Zener e dado, biblioteca local de exercícios de visão.',
              'Decisões padrão que adotei (o doug pode trocar): 10 dezenas por jogo; treino também com concursos passados escondidos; mandala hipnótica fora do Lab (fica com o HIPNO·LAB); aviso de tempo em 20 minutos sem bloquear; não publicar no GitHub (dados pessoais e política da Caixa não conferida).',
              'A Mandala Hipnótica e a Matriz Viva da Mega (ondas, brilho, caleidoscópio) NÃO foram trazidas: pesadas para a visão sensível e com indução de transe.']:
        B(t)


def main():
    teste = '--teste' in sys.argv
    doc = DOC
    if teste:
        doc = os.path.join(os.environ.get('TEMP', '.'), 'domingo_teste_lab.docx')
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
            json.dump({'dono': EU, 'desde': time.strftime('%Y-%m-%dT%H:%M:%S'), 'o_que': 'acrescentar seção 30 – Laboratório Esotérico (01/12) no fim'}, fh, ensure_ascii=False)
    try:
        d = docx.Document(doc)
        if any(p.text.startswith(TITULO[:40]) for p in d.paragraphs):
            print('seção já existe - não dupliquei')
            return 0
        if not teste:
            os.makedirs(os.path.dirname(BACKUP), exist_ok=True)
            shutil.copy2(DOC, BACKUP)
        n0 = len(d.paragraphs)
        montar(d)
        d.save(doc)
        d2 = docx.Document(doc)
        ok = sum(1 for p in d2.paragraphs if p.text.startswith(TITULO[:40]))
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
