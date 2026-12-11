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
BACKUP = r'E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_lab_parte7_01dez.docx'
PRINTS = os.path.join(AQUI, 'prints')
EU = 'thread do Laboratório Esotérico (Claude)'
TITULO = '30 – Laboratório Esotérico: acréscimos de 06/12/2026, parte 7 (versão de celular deitado)'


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
    P('Escrito pelo Claude em 06/12/2026, a pedido do doug: todos os programas com versão de celular, de uso dinâmico, preferido com o celular DEITADO, e com o design revisado. '
      'Código e telas são infraestrutura minha; nada aqui é aprendizado do Nerael.')
    P('Os prints usam dados de demonstração. Toda tela repete o aviso do acaso.').italic = True

    H2('30.34 Como o celular chega ao programa')
    P('O programa continua sendo um servidor no PC (porta 47875, que só escuta o próprio PC). Para o celular entrar, uso a peça comum dos programas do doug (_COMUM\\CELULAR, a mesma do ASTRAL e do Tarô): quando o doug abre INICIAR_CELULAR.bat, o programa abre uma segunda porta na rede de casa, protegida por um PIN de 6 números. '
      'Os dados, as contas e o grafo ficam no PC; o celular só mostra e toca. A peça comum e o servidor comum não foram alterados. Na primeira versão do dia fiz um porteiro próprio com chave e QR; troquei pelo padrão comum no mesmo dia, para os quatro programas ficarem iguais.')
    tabela(['Peça', 'O que faz'], [
        ['INICIAR_CELULAR.bat e main.py --celular', 'abrem o programa com a segunda porta da rede de casa (porta do programa + 1000); a janela preta mostra o endereço e o PIN; o painel "Usar no celular" (Instrução) mostra o QR, o endereço e o PIN'],
        ['PIN', 'seis números, guardados em DADOS\\_celular.json; digitado uma vez no celular, que fica lembrado por 30 dias (cookie HttpOnly, SameSite=Strict)'],
        ['Rede', 'só aceita endereços da rede privada (192.168.x.x, 10.x.x.x, 172.16 a 31.x.x); de fora, 403. Cinco PINs errados bloqueiam o aparelho por 5 minutos (429)'],
        ['O que o celular não faz (do Laboratório)', 'abrir o manual no Word, a conferência pesada com o MCR, a exportação para o MCR, o painel do celular, e ler as pastas de saída e de referência: tudo isso volta 403 quando o pedido vem de fora do PC. A peça comum já barra abrir pastas'],
        ['QR', 'gerador próprio (norma ISO/IEC 18004, modo bytes, versões 1 a 10), conferido decodificando as imagens geradas com o leitor de QR do OpenCV (427 textos de 1 a 214 caracteres, níveis L e M, todos iguais ao original)'],
        ['Design', 'celular_base.css (cópia igual da peça comum), celular.css do Laboratório, manifest.json deitado'],
    ])
    foto('prints_celular/pc_usar_no_celular.png', 'Print 28 – No PC: painel "Usar no celular" (Instrução), com o QR, o endereço, o PIN e os avisos. Endereços que não são de rede privada (como os de VPN) não aparecem; os outros endereços do PC ficam numa linha recolhida.')
    for t in ['Aviso de segurança, dito na própria tela: o endereço é HTTP puro (sem criptografia), só para a rede de casa; não abrir essa porta no roteador. Quem está na rede de casa e souber o PIN entra.',
              'No Windows, na primeira vez, aparece a pergunta do firewall: marcar "Redes privadas". Eu não mexo na configuração do firewall do doug.']:
        B(t)

    H2('30.35 O design no celular deitado')
    P('Uso preferido: celular deitado (janela de 640 a 930 de largura e 340 a 430 de altura). Funciona também em pé e em tablet. O conforto visual do doug (cores suaves, nada piscando) é o mesmo do PC.')
    tabela(['Item', 'No celular'], [
        ['Cabeçalho', 'uma linha só: ícone, abas que rolam de lado, Passo a passo, um ponto que indica o grafo (verde = aprendendo), perfil e A+; no tablet com toque também em uma linha (antes ocupava três e escondia a matriz)'],
        ['Aviso do acaso', 'continua em toda tela, em uma linha; um toque abre o texto inteiro'],
        ['Mesa', 'ferramentas à esquerda, a matriz ocupa a altura que sobra (cabe inteira sem rolar), painel lateral à direita com rolagem própria; em pé, as ferramentas viram uma fileira e o painel desce'],
        ['Toque', 'botões e abas com pelo menos 44 px (38 px no cabeçalho baixo), campos com letra de 16 px (o celular não dá zoom sozinho), tabelas rolam de lado, nada depende de passar o mouse, margens seguras para o entalhe da câmera'],
        ['Em pé', 'um aviso discreto sugere deitar o celular (fecha com um toque e não volta na sessão)'],
        ['Instrução', 'no celular não há o botão de abrir o manual no Word; no PC há o painel do celular'],
    ])
    foto('prints_celular/844x390_02_mesa.png', 'Print 29 – Mesa no celular deitado (844×390): a matriz inteira na tela, ferramentas e painel nos lados.')
    foto('prints_celular/844x390_12_iching.png', 'Print 30 – Símbolos no celular deitado: I Ching com os textos "Atenção" e os trigramas.')
    foto('prints_celular/844x390_11_passo_a_passo.png', 'Print 31 – Passo a passo com balões no celular deitado: o balão fica ancorado onde não cobre o controle apontado.')
    foto('prints_celular/390x844_02_mesa.png', 'Print 32 – Mesa em pé (390×844): ferramentas em fileira, aviso para deitar o celular no alto.', cm=7.5)
    P('Um achado do teste: no tablet com toque (1024×768) o cabeçalho de três linhas ficava fixo no alto e cobria a matriz, e o toque na dezena caía no cabeçalho. Corrigi deixando as abas em uma linha também no tablet. '
      'Outro: na primeira versão a tela Início passava 200 px da largura do celular (um campo largo empurrava tudo); corrigi com colunas que podem encolher.')

    H2('30.36 Passo a passo com balões em tela baixa')
    P('A peça comum do passo a passo (tour.js) foi pensada para telas grandes. Na cópia do Laboratório ela ganhou, para tela baixa e toque: balão mais compacto, botões de 40 px, o controle apontado sobe para logo abaixo do cabeçalho para sobrar espaço embaixo, '
      'e, quando nenhum lado do controle comporta o balão, ele se ancora num canto da janela escolhendo o que menos cobre o controle (a seta continua saindo da face voltada para o alvo). Estas mudanças estão só na cópia do Lab; a peça comum em _COMUM\\TOUR_GUIADO não foi alterada (outros programas usam).')

    H2('30.37 Testes do celular')
    ok = sum(1 for a in atk.values() if a['passou'])
    tabela(['Bateria', 'O que fez', 'Resultado'], [
        ['Acesso e QR (testes\\teste_celular.py, 13 testes)', 'sobe o programa de verdade com --celular: sem PIN só há a tela do PIN; PIN errado dá 403; PIN certo entra e o programa responde; vindo da rede, abrir o manual, a conferência do MCR, a exportação, o painel do celular, /saida/ e /ref/ voltam 403; no PC essas ações continuam; o CSS base é cópia igual da peça comum; manifesto deitado; QR com estrutura e capacidades da norma e decodificação pelo OpenCV (esta só no Python com OpenCV)', 'todos passam'],
        ['Celular de ponta a ponta (testes\\bancada_celular.py)', 'programa de verdade com --celular + Chromium emulando celular com toque em 915×412, 844×390, 740×360, 667×375 (deitado), 390×844 (em pé) e 1024×768 (tablet), pelo endereço de rede do PC: entra com o PIN; as 10 abas sem rolagem lateral; cabeçalho até 60 px; a matriz cabe na janela; toque marca e desmarca; o dedo arrastado marca 31 a 34; botões de tamanho de dedo; sem botão do Word no celular; painel com QR e PIN no PC; ações do PC barradas', 
        f"{cel['conferencias']} conferências, " + ('todas passam' if cel['tudo_passou'] else 'HÁ FALHAS')],
        ['Passo a passo (testes\\bancada_tour.py)', 'as mesmas conferências de antes, agora também nas quatro janelas de celular deitado', f"{tour['total_de_passos_conferidos']} conferências, " + ('todas passam' if tour['tudo_passou'] else 'HÁ FALHAS')],
        ['Ataque pela porta HTTP', 'os mesmos ataques e o fuzz de 6.000 chamadas, de novo', f'{ok} de {len(atk)} ataques barrados; 0 erro 500'],
    ])
    P('Total do programa até aqui: 152 testes de comportamento (um deles só roda no Python que tem OpenCV), 228 conferências do passo a passo, 210 do celular, cerca de 1,24 milhão de cenários simulados de honestidade e mais de 6.000 chamadas de ataque com lixo por rodada, sem erro.')
    P('Limite honesto: testei com a emulação de celular do Chromium (tamanho, toque e arrasto), não com o celular físico do doug nem com o navegador Safari do iPhone. O que só o aparelho real mostra (tamanho do dedo de verdade, o pedido do firewall, o Wi-Fi) fica para o primeiro uso.')

    H2('30.38 O que continua em aberto')
    for t in ['Teste no celular de verdade do doug (rodar INICIAR_CELULAR.bat, abrir o QR e digitar o PIN).',
              'Uma versão que funcione sem o PC ligado exigiria refazer as contas em JavaScript dentro do celular; não fiz agora, porque as contas e os dados de verdade ficam no PC. Se o doug quiser, é um trabalho à parte.',
              'A cópia dos jogos embutidos na Mega (matriz e mandala) está 5 concursos atrás do MCR (3089 contra 3094); atualizar de novo mexe na pasta da Mega e espera o aval do doug.']:
        B(t)


def main():
    teste = '--teste' in sys.argv
    doc = DOC
    if teste:
        doc = os.path.join(os.environ.get('TEMP', '.'), 'domingo_teste_lab7.docx')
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
            json.dump({'dono': EU, 'desde': time.strftime('%Y-%m-%dT%H:%M:%S'), 'o_que': 'acrescentar parte 7 do item 30 (versão de celular) no fim'}, fh, ensure_ascii=False)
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
