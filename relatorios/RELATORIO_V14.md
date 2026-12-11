# Validação V1.4

Escopo: correção da dinâmica solicitada; sem mudança de motores experimentais. Abertura normal na aba Início. Dois botões de ensino opcionais. O catálogo não modifica rascunhos; tours e manual navegam somente mediante ação explícita. As 14 seções e 87 ações anteriores foram preservadas; a seção legada de instrução foi retirada da navegação normal, mas permanece acessível.

Conteúdo inicial: 13 guias, 12 tours (6 originais, 6 novos), 13 aulas, 26 questões, 13 práticas, total de 52 atividades pontuadas contando leituras. As práticas são simuladas, algumas são questões de seleção e outras manipulam controles de demonstração. Não há validação automática de todos os controles reais nem enciclopédia histórica completa.

Testes: 94 verificações de interface em 1440×900, 1024×680, 390×844, 320×568, 844×390. Chromium bloqueia navegação por política administrativa; testes usaram set_content com CSS/JS reais e ponte para servidor HTTP real, armazenamento em memória. Validação de 13 aulas, pontuação única, erros, retorno, rascunho, cabeçalho e progresso na mesma sessão. 8 testes do motor experimental aprovados. Consulte os JSON anexos.

Limites: não houve nova rodada de 100 mil ciclos nesta correção, nem regressão completa, homologação dos tours em todos os estados, instalação Windows real, armazenamento persistente WebView/navegador, sincronização ou celular físico. O pacote é fonte pronta para GitHub e compilação, não executável compilado. Não publicado no GitHub.
