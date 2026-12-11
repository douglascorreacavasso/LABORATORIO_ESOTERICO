# Laboratório Esotérico (item 30) · programa v0.1

Código e telas: infraestrutura do Claude (01/12/2026). Não é aprendizado do Nerael. O grafo guarda só o que o USO do doug mostra contra o acaso.

**Aviso em toda tela:** treino de percepção e de contas simbólicas. O resultado esperado, enquanto os dados não disserem o contrário, é igual ao acaso. O programa não prevê sorteio, não indica aposta e não promete nada.

## Abrir
`LAB.bat` (janela do Windows, offline, porta 47875). Para testes: `python main.py --sem-janela`.
Python: o da base comum, `E:\PROJETOS\_COMUM\_NUCLEO_ROBOS\.venv` (o mesmo do Tarô).

## O que tem
- **Mesa de marcação** = a primeira tela que já existia na Mega (Tkinter), extraída: coluna MARCAÇÃO / LINHA / MATRIZ / LIMPAR, cartões quadrados, 6 formatos dela + os 14 da matriz web (19 no total), P/M/G, "Reproduzir os 10 últimos jogos" (agora reais), técnica (nome, data alvo, data feito, descrição), Meus chutes.
- **Treino selado**: o programa tranca o alvo antes (impressão sha256); m dezenas fixas por bloco; conta hipergeométrica exata; sorteio do programa ou passado às cegas.
- **Zener e dado**: motor de treino do Tarô importado (só leitura; teste de contrato).
- **Chute selado do futuro**: não edita nem apaga; conferência automática quando o resultado entra.
- **Precisão**, **Condições** (cansaço, horário, formato; correção de recortes e confirmação em dados novos), **Banco de contas** (calculadora + 48 técnicas medidas contra o acaso), **Aprendizado** (grafo GEP), **Instrução (F1)**.

## Onde ficam as coisas
| O quê | Onde |
|---|---|
| Dados (blocos, chutes, técnicas, cifras) | `PROGRAMA_V1\DADOS\` |
| Resultados da Mega (cópia, com origem e sha256) | `DADOS\mega_resultados.csv` (fonte: MCR, 3.089 concursos) |
| Grafos | `E:\NERAEL_GEP\laboratorio.gep.sqlite` e `motor_treino.gep.sqlite` (comum ao Tarô e à Neuróbica) |
| Testes | `testes\` (teste_lab, teste_mesa_livre, teste_condicoes, teste_contas, bancada_honestidade, bancada_ataque) |
| Prints das telas | `docs\prints\` (dados de DEMONSTRAÇÃO, simulados) |
| Backup da pré-tela da Mega | `..\MATERIAL_BASE\BACKUP_MEGA_PRE_TELA_01DEZ\` |

## O que o Lab NÃO faz
Não escreve na pasta da Mega, do MCR nem do Tarô (teste de isolamento por hash). Não escreve no cérebro (.ngb). Não usa modelo de IA. Não tem Mandala Hipnótica (túnel/transe fica com o HIPNO·LAB).

## Rodar os testes
```
E:\PROJETOS\_COMUM\_NUCLEO_ROBOS\.venv\Scripts\python.exe -I testes\teste_lab.py
... teste_mesa_livre.py, teste_condicoes.py, teste_contas.py
... bancada_honestidade.py   (milhares de cenários simulados; --rapido para uma versão curta)
... bancada_ataque.py        (sobe o servidor de teste e ataca pela porta HTTP)
```

## Parte 2 (01/12, à tarde)
- **Símbolos:** I Ching (tabela do Rei Wen validada pela regra dos pares), runas do Elder Futhark, gematria e Árvore da Vida, sigilos pelo método da letra, geometria sagrada (SVG por fórmula). Tradição simbólica: não indica dezena.
- **Ligação com o MCR:** `SAIDA\para_o_MCR` (tabela por concurso com os acertos de cada uma das 99 técnicas) e conferência independente pelo núcleo do MCR (`lab\conferir_mcr.py`, precisa do Python com NumPy do projeto). O Lab não escreve nas pastas do MCR.

## Parte 3 (01/12, fim da tarde)
- **Numerologia completa do ASTRAL** no Banco de contas (ponte só de leitura com contrato conferido; a data de nascimento não é guardada) e medida de ano, mês e dia pessoais contra o acaso.
- **Textos próprios curtos** (escritos do zero, não de livro): uma frase e uma pergunta por hexagrama, uma pergunta por runa.
- **Correção pedida pelo MCR:** `tecnicas_por_concurso.csv` tem `n_<técnica>` (dezenas marcadas por concurso) e o catálogo traz n médio, mínimo, máximo e o esperado médio; o catálogo antigo usava o n de um concurso só.

## Parte 4 (01/12, noite)
- **Minha técnica** no Banco de contas: combine de 1 a 3 contas (união ou interseção) e meça; o programa guarda o registro CUMULATIVO das técnicas olhadas (as 99 do banco contam desde o começo) e a correção usa todas.
- **Pausas e exercícios para a vista** na aba Condições (biblioteca local, com fonte e nível de evidência; pausa guiada de 20 s).
- **Faixa exata de 95%** nos gráficos de Zener e dado; **Aprendizado** mostra as ligações do grafo mais reforçadas ou enfraquecidas pelo uso.

## Parte 5 (01/12, noite): padrão novo do doug
- **Passo a passo com balões** (peça comum `E:\PROJETOS\_COMUM\TOUR_GUIADO\tour.js`, copiada para `web\tour.js`; passos em `web\tour_lab.js`): botão "Passo a passo" no alto e quatro passo a passo na Instrução (F1). Teste: `testes\bancada_tour.py` (Python com Playwright).
- **Manual curto:** `MANUAL_LABORATORIO_ESOTERICO.docx` (botão "Abrir o manual" na Instrução). Gerar de novo: `docs\montar_manual.py`.

## Parte 6 (01/12, noite): textos de interpretação mais completos
- Cada hexagrama ganhou "Atenção" (o lado que pede cuidado), cada runa ganhou "Sombra" e cada um dos 8 trigramas ganhou qualidade e risco (`lab\textos_simbolos2.py`, palavras do Claude). Aparecem nas fichas, nas tabelas e nas runas sorteadas. Testes: `testes\teste_astral_textos.py` (139 testes no total).

## Parte 7 (06/12): versão de celular (deitado)
- **Abrir pelo celular:** `INICIAR_CELULAR.bat` (igual aos outros programas: `main.py --celular`). A janela preta mostra o endereço e o PIN de 6 dígitos (também em `DADOS\CELULAR_ENDERECO.txt`); na Instrução (F1), "Usar no celular" mostra o QR, o endereço e o PIN. O PIN é NOVO toda vez que o programa abre; o celular digita uma vez e fica lembrado até o programa fechar. Mesmo Wi-Fi; no Windows, marcar "Redes privadas" na primeira vez.
- **Acesso = peça comum** `_COMUM\CELULAR\celular.py` (PIN, só rede privada, 5 erros bloqueiam 5 min). Ficou só o que é do Laboratório: no `main.py`, o pedido que vem de fora do PC não abre o Word, não faz a conferência pesada do MCR, não exporta para o MCR, não mostra o painel do celular e não lê `/saida/` nem `/ref/` (403). HTTP puro: só para a rede de casa, não abrir a porta no roteador.
- **QR próprio** (`lab\qr_simples.py`), conferido com o leitor do OpenCV; endereços do PC em `lab
ede_local.py`.
- **Design:** `web\celular_base.css` (cópia IGUAL da peça comum), `web\celular.css` (o do Lab: cabeçalho de uma linha, Mesa na altura da tela deitada, toque de 44 px, em pé com aviso para deitar), `web\celular.js`, `web\manifest.json` (deitado). O passo a passo (`web\tour.js`, só a cópia do Lab) ganhou balão ancorado em tela baixa.
- **Testes:** `testes\teste_celular.py` (13: sobe o programa de verdade com `--celular`), `testes\bancada_celular.py` (210 conferências, Chromium emulando celular com toque), `testes\bancada_tour.py` (228, também em celular deitado). Prints: `docs\prints_celular`.
- **Histórico:** a primeira versão (06/12, de manhã) tinha um porteiro próprio com chave e QR (`LAB_CELULAR.bat`); troquei pelo padrão comum no mesmo dia para ficar igual ao ASTRAL e ao Tarô (cópia guardada em `..\_BACKUPS_CLAUDE_CELULAR_06DEZ`).

## Parte 8 (06/12): mesas de sigilos e pontos riscados e de pêndulo
- **Pedido do doug:** uma mesa para criar/desenvolver pontos riscados e sigilos e outra para os gráficos de vibração/radiestesia (pêndulo), com padrões prontos para várias finalidades, comparação ("qual é melhor") e pesquisa antes. As duas ficam NESTE programa (abas "Sigilos e pontos" e "Pêndulo"): visual neutro, já tem o motor do teste cego contra o acaso, a aba Símbolos e o celular deitado. O Feitiço Guiado ficou de fora (cara de grimório, pilha própria, sem motor estatístico); o código é portátil se o doug preferir.
- **Sigilos e pontos:** `lab\padroes_sigilos.py` (dados: traços A-Z, 7 quadrados de Agrippa conferidos por conta, 16 intenções, 18 elementos com a fonte e o aviso de cada um, 8 linhas) e `lab\sigilos_mesa.py` (motor: letras condensadas, roda, quadrado planetário e estudo de ponto riscado; SVG escuro e para imprimir; galeria 16 x 4; comparativo por medidas; biblioteca por perfil). Determinístico (sha256 + semente). Rosa de Mager ficou de fora por falta de fonte.
- **Pêndulo:** `lab\padroes_pendulo.py` (19 gráficos com para quê, como usar, fonte e confiança; Bovis marcado como baixa confiança) e `lab\pendulo_mesa.py` (desenho leque/rosa/régua, quantas posições/acaso/bits/abertura/tentativas necessárias, gráficos próprios, teste cego com alvo trancado e selo sha256, placar pela binomial exata, histórico e precisão por gráfico e instrumento).
- **Ações novas em `main.py`:** `sig_catalogo, sig_gerar, sig_galeria, sig_comparar, sig_salvar, sig_lista, sig_ver, sig_arquivar` e `pen_catalogo, pen_grafico, pen_previa, pen_comparar, pen_proprio_salvar, pen_proprio_arquivar, pen_iniciar, pen_ver, pen_selar, pen_fechar, pen_historico, pen_precisao`. Dados em `DADOS\sigilos_biblioteca.json`, `pendulo_blocos.json`, `pendulo_graficos.json`.
- **Telas:** `web\sigilos_mesa.js`, `web\pendulo_mesa.js`, bloco novo no fim de `web\estilo.css` (pastel, sem brilho nem movimento; o cabeçalho com 12 abas agora usa duas linhas no PC). Tour guiado com 2 passo a passo novos (6 no total, na Instrução).
- **Testes:** `testes\teste_mesas.py` (18), `testes\bancada_ataque.py` (+9 ataques às mesas), `testes\bancada_pendulo_acaso.py` (pendulista que só chuta: fração de testes chamados "acima do acaso" fica perto de 5% e o acerto médio em 1/N), `bancada_tour.py` (306 passos) e `bancada_celular.py` (242). Prints: `docs\prints_mesas`.

## Ainda não existe
O MCR incorporar as colunas como família própria (é da conversa do MCR), perfis com senha do Tarô, textos de interpretação ainda mais longos (só se o doug quiser), teste no celular físico do doug e versão que rode sem o PC ligado.
