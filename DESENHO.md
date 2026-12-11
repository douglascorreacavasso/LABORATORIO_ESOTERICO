# 30 – LABORATORIO ESOTERICO

*Pasta criada pelo Claude em 13/11/2026. Texto do Douglas copiado do documento "LISTA DESENVOLVER DOMINGO" (v5) sem mudar palavras; o resto é organização e sugestão.*

**Estado:** já existe (desenho atual abaixo)

## Regras
- Vale o processo geral: ver `00 - LEIA-ME.md` na pasta de cima.
- Manter da primeira tela: os formatos de reorganização dos números, a marcação por desenho e os últimos jogos na tabela.
- As outras telas podem ser refeitas do zero.
- Foco: números premonitórios; treinos podem incluir cartas de Zener virtuais.

## Fluxo da ideia (sugestão)
![fluxo da ideia](fluxo_ideia.png)

## Desenho atual (o que existe hoje)

### Local: `D:\PROGRAMAS\MY_AI\MEGA SENA`
(não foi movido; só inventariado)

- Total (sem .venv, node_modules, backups): 30829 arquivos, 5658.8 MB
- Tipos: .py 12940, .h 9462, (sem) 1808, .inc 812, .mo 664, .txt 647, .png 594, .hpp 593, .pyd 468, .pyi 405

| Item | Tipo | O que diz o próprio arquivo |
| --- | --- | --- |
| `dados/` | pasta (0 arq.) |  |
| `dados_lua/` | pasta (6 arq.) |  |
| `dados_processados/` | pasta (1 arq.) |  |
| `dados_sena/` | pasta (4 arq.) |  |
| `hipoteses_meta_ensemble/` | pasta (2 arq.) |  |
| `historicos/` | pasta (18 arq.) |  |
| `Machine_Learning_MEGA/` | pasta (91921 arq.) |  |
| `memoria_estrategica/` | pasta (1 arq.) |  |
| `modelos/` | pasta (2 arq.) |  |
| `modelos_analise_upper_bound/` | pasta (2 arq.) |  |
| `modelos_sequenciais/` | pasta (3 arq.) |  |
| `modelos_treinados/` | pasta (2 arq.) |  |
| `ai_core.py` | arquivo |  |
| `analise_padroes_excel1.py` | arquivo | Arquivo: analise_padroes_excel_completo.py |
| `assistente_grafo.py` | arquivo |  |
| `assistente_grafo_v2.py` | arquivo |  |
| `data_manager.py` | arquivo |  |
| `estrategia_personalizada_v1.json` | arquivo |  |
| `historico_jogos_appV932.py` | arquivo |  |
| `matrix_renderer.py` | arquivo |  |
| `memoria.json` | arquivo |  |
| `strategy_manager.py` | arquivo |  |
| `tela_estrategias_rastreio_builder.py` | arquivo |  |
| `tes.py` | arquivo |  |
| `tes2.py` | arquivo |  |
| `teste.py` | arquivo |  |

## Descrição do Douglas

*[+] Descrição do Douglas*
Esse daqui vai ser extraído desse programa. Ele já tem parte dele desenvolvida lá no da Mega. O laboratório esotérico, basicamente, ele usa a minha capacidade de visão de números. Ele vai ter o acervo dos números dos jogos e tal. Eu posso ver os últimos, tipo, 10 jogos e tal, os números deles. Usar de base aquilo para focar. E aí eu vou fazendo marcação. O objetivo dele é analisar a minha precisão, se ela vai aumentando. Ele basicamente é o mesmo sistema de treino de tarô, só que divisão de números, previsão de números. A mesma brincadeira dos dados ele pode ter, incluso nele. Pode fazer, eu quero que ele tenha um banco de dados enorme sobre contas numéricas, aquelas número da sorte, essas putarias todas, técnicas de contas, técnicas de cruzamento de informações, e ele vai cruzando e vai ter uma aprendizagem de máquina. Vai montar uma tabela de treino, quantas vezes eu fiz, quantas vezes eu demorei para cansar e tal, parar o treino, quantos treinos eu fiz na semana, se eu melhorei ou piorei nos acertos, depois de quantos números eu comecei a perder a qualidade, eu tive uma qualidade X em tanto tempo. Tentando nesse formato, eu consigo acertar mais, mas por um tempo, mas nesse outro formato eu consigo acertar mais ainda. O horário que eu fiz foi tal, eu estava cansado ou não, eu estava estressado ou não. Todos esses tipos de dados aí ele vai considerando e calculando aí, e levantando planilhas, né, matriz, e fazendo sugestões e apontamentos ali para mim e tal, sobre o que eu poderia estar fazendo para melhorar e tal, e treinos, né, vai pegar e fazer pesquisas sobre treinos do gênero de visão. Vai sugerir ali, além dos que tem ali específico, vai cruzar esses dados com alguns outros dados e vai fazer as sugestões dele mesmo com base nos meus dados. A gente pode fazer as brincadeiras do chute dos números, né? Que ele vai girar um aleatoriamente, eu vou tentar ver qual que é. Coisas do gênero, com jogos passados e futuros, em que literalmente a gente define um, eu tento fazer a visão ali para eles, faço uma série de sugestões de números por mais de um dia, e depois quando saiu o resultado ele só consulta e verifica onde que eu acertei, quais que mais acertei, se eu tenho algum padrão de acerto. Naquele momento foi a primeira vez que eu tentei ver, porque daí eu posso fazer vários números, sequências de números de uma só vez, ou só uma ou duas no dia, horário que eu fiz, quantos que eu fiz, qual que é esse que eu acertei mais que fiz, se eu tenho algum padrão meu, se eu estou melhorando o meu padrão, entendeu? Todo esse tipo de coisa ele vai analisando e vai me dando sugestão. É basicamente um treinador / em estimulador, né, de desempenho e avaliador do meu desempenho. Então ele vai avaliar, me ajudar a treinar, levantar chutes com base nos meus, procurar padrões, melhorias, levantar sugestões, hipóteses, tanto no meu treino quanto nos próprios números, e assim por diante. Literalmente ele pode pegar ali nas minhas sequências e falar assim, ó, com base nos seus números aí, eu identifiquei alguns padrões e o futuro eu acredito que seja mais provável esse daqui. Aí a gente depois vai comparando e tal. Ah, as sugestões dele com base na minha erraram aqui, mas acertaram esses aqui. Ah, os chutes dele também estão melhorando aqui nesse sentido. Lembrando que tudo com aprendizado de máquina, para ele indo se ajustando, se melhorando, criando suas próprias variáveis novas de acordo com as novas variáveis, até as minhas próprias.
Sempre procurando sistemas do gênero parecidos, fazendo desenho melhorado e etc, tudo igual. Nesse aqui, a gente já tem uma pré-tela feita nele, tá? Mas ela pode ser melhorada. A primeira tela, que é a que gera os formatos para marcação, que ela consegue ter marcação de desenhos que eu posso fazer e alguns detalhes que eu posso anotar. Aquilo ali pode ser melhorado, mas eu quero que seja mantido os formatos ali, tá? Pode acrescentar novos formatos de mesa. De resto das outras telas desse laboratório esotérico, pode mudar eles todos. Eles já não fazem mais sentido. Pode redesenhar todos eles. Essa dali da primeira, a única coisa que eu quero que seja mantido é os formatos de reorganização dos números. Aqui você não está marcando o dia, né, que fez e vinculando a tal dia. O sistema de marcação em que eu faço o desenho. O sistema que ele me traz os últimos, marcando ali na tabela para mim. Os treinos não precisam ser só números, podem ser aquele sistema lá do... Esqueci o nome de quem inventou. As cartas de Zener, por exemplo. Um dos treinos que ele pode ter embutido é as cartas de Zener, só que virtual. E outras coisas do gênero. Não esqueça, o objetivo dele é me ajudar a treinar, analisar minhas melhorias. E o foco dele é a questão dos números lá premonitórios.

## Pesquisas (internet e GitHub)

- [alexthebake/intuition-trainer](https://github.com/alexthebake/intuition-trainer) – treinador de intuição aberto com estatísticas e histórico em JSON.
- [briannicholls/esp-frontend](https://github.com/briannicholls/esp-frontend) – treinador baseado no aparelho do Russell Targ (escolher 1 de 4 cores).
- [andersonfranco/zener-cards-game](https://github.com/AndersonFranco/zener-cards-game) – jogo simples de cartas de Zener.
- [Cartas de Zener](https://en.wikipedia.org/wiki/Zener_cards) – regras do baralho (25 cartas, 5 símbolos) e o histórico dos testes.
- Observação – a parte de treino, cansaço e evolução pode reaproveitar o mesmo motor do Tarot (item 11).

## Próximos passos (processo geral)
1. Pesquisa completa (net + GitHub) e mimetismo das ferramentas.
2. Desenho da arquitetura detalhada nesta pasta.
3. Bancadas de ataque (50 mil/15 agentes; 1 milhão de cenários; 100 mil/30 agentes) ou as do projeto.
4. Revisão final e entrega para teste do Douglas.