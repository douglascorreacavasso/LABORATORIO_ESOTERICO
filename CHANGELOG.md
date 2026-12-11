# V1.6.0 RC10 — auditoria transversal (não homologado)

- 55 entradas de rótulos revisadas, localização de precisão e condições, links de exportação e ajuda contextual móvel/global.
- Auditoria de rótulos e referências de controles; inventário em navegador para registrar lacunas por tela e subtela. 267 guias preservados.
- RC9: navegador, Linux e Windows aprovados; macOS reprovado. RC10 ainda requer CI e revisão dos estados condicionais.

# V1.6.0 RC9 — contas e numerologia (não homologado)

- Tradução dos 99 nomes de técnicas, 43 entradas de catálogo e apresentação dos resultados. 314 comparações diretas aprovadas.
- 267 instruções bilíngues, quatro novas de contas e numerologia.
- RC8: navegador, Linux e Windows aprovados; macOS reprovado. RC9 ainda requer homologação.

# V1.6.0 RC8 — Cabala e SVG (não homologado)

- 157 traduções exatas, três padrões de explicação, dez sefirot e 22 caminhos; quatro novos guias (263 no total).
- Localização dos rótulos dos SVGs de Cabala e acessibilidade dos sigilos; 454 verificações diretas aprovadas.
- RC7: Windows, Linux e navegador aprovados. RC8 aguarda homologação.

# V1.6.0 RC7 — tradução de sigilos (não homologado)

- 212 traduções exatas, 27 padrões de etapas geradas e seis novos guias; 259 instruções no total.
- Nomes de métodos, receitas, moldes, camadas e fontes localizados; frases geradoras e dados canônicos preservados.
- RC6 passou em Windows, Linux e navegador; macOS reprovado. RC7 aguarda homologação.

# V1.6.0 RC6 — tradução da radiestesia (não homologado)

- 37 gráficos de catálogo com metadados bilíngues, 207 entradas de rótulos e tradução contextual.
- SVG de catálogo localizado em tela, download e impressão; dados e gráficos pessoais preservados.
- 253 instruções, incluindo 39 do pêndulo; novas verificações automatizadas.
- RC5: Windows, Linux e navegador aprovados; macOS reprovado. RC6 ainda aguarda homologação.

# V1.6.0 RC5 — tradução e guias (não homologado)

- Tradução dos textos originais de 64 hexagramas, 24 runas e oito trigramas; tradução de mensagens dinâmicas e opções sem alteração dos valores internos.
- 245 instruções, pesquisa e salto direto para o controle; ampliação da orientação de resultados e estados condicionais.
- Manual histórico em inglês (14 capítulos e 20 legendas) em Markdown, original Word preservado.
- Evidência RC4: Windows e navegador aprovados, macOS reprovado. RC5 aguardando testes. Sem release final.

# V1.6.0 RC4 — 11/12/2026 (não homologado)

- Seletor PT-BR/EN persistente; 377 rótulos e 86 textos fixos catalogados, autenticação móvel e ensino bilíngues.
- 13 módulos traduzidos, 52 passos, 26 perguntas e 13 práticas; 225 instruções de controles, guias e tooltips; preservação de IDs e XP.
- Testes de catálogo e navegador, correção de espera incompatível com CSP; manual PT-BR/EN.
- Cobertura de conteúdo gerado pelo backend e de estados dinâmicos não integralmente homologada. Consulte documentos/HOMOLOGACAO.md.

# V1.6.0 RC3 — 11/12/2026 (não homologado)

- CI RC2: 206 testes por sistema, 7 ignorados; EXE/instalador compilados e duas instalações executadas. Janela não confirmada, distribuição bloqueada.
- RC3: diagnóstico interno do WebView2, login móvel com UTF-8, tipos MIME explícitos, restrição de clientes à rede privada, proteção da troca de perfil, diálogo móvel sem navegação da tela de trabalho e testes de persistência e rede.
- Evidências e requisitos pendentes: documentos/HOMOLOGACAO.md.

# V1.6.0 RC2 — 11/12/2026 (não homologado)

- Correção do teste de ocultação que comparava substring em hashes.
- WebView2 offline assinado e alternativa por bootstrapper; logs e codificação UTF-8.
- Acesso Celular no cabeçalho, página INDEX e bloqueio de distribuição final.
- Base GitHub V1.4, reconciliação completa com ZIPs anteriores ainda necessária.
- Relatório em `documentos/HOMOLOGACAO.md`.

# V1.2.0 — nova rodada

- Binomial estável em históricos extensos.
- JSON HTTP estrito: duplicatas, números não finitos, UTF-8 inválido e profundidade excessiva.
- Sessões móveis expiradas/revogáveis, limite global de tentativas, revalidação antes de chamadas.
- Backup atômico, arquivos temporários exclusivos e gravação sem NaN.
- Identificadores/sais maiores, validação explícita de selos.
- Correção de associação de histórico durante troca de perfil e captura de sessões completas de pêndulo.
- Melhoria de foco, toque e reflow; indicação correta de p-valor.
- Nova bancada de 100 mil ciclos e inclusão no CI.

# Histórico de alterações

## 1.1.0 — revisão local
- Preservação por inventário de 80 ações API, 12 abas e 28 módulos originais; inclusão de 2 ações, 1 aba e 3 módulos.
- Runtime autônomo, janela incorporada WebView2, dados persistentes separados, acesso LAN opt-in com PIN e limitação de tentativas.
- Fallbacks de treino, numerologia e grafo local; configuração das integrações externas.
- Correções de privacidade e concorrência na biblioteca de sigilos, validação de propriedade de bloco, armazenamento atômico com backup e erro explícito na corrupção dupla.
- Correções de variância zero, base ausente, datas incompletas, cache geométrico e casos extremos de atraso histórico.
- Layout responsivo, navegação compacta, histórico móvel local, exportação e ícone derivado do símbolo visual existente.
- Pipeline GitHub Actions, compilação PyInstaller, instalador Inno Setup, autoteste e 100 mil ciclos automatizados reprodutíveis.
- Pendências: build/instalação reais Windows, teste visual em navegador/celular, dependências externas, validação de datas faltantes e auditorias adicionais de segurança.

## 1.3.0 — Experimentos controlados
- Nova aba e cinco ações de API, sem remoção das anteriores.
- Plano e alvos selados antes da coleta; quatro modalidades, controle aleatório, resultado somente ao término, encerramento explícito sem inferência confirmatória.
- Persistência SQLite isolada por perfil, restrição de um protocolo aberto e resposta idempotente.
- Intervalo Wilson, p binomial unilateral, Brier binário, exportação JSON e instrução integrada; histórico móvel de resumos.
- Oito testes novos, terceira bancada de 100 mil cenários e autoteste HTTP ampliado.
- Homologação visual, EXE Windows, celular físico e regressão completa de contas permanecem pendentes nesta rodada.

## 1.4.0 — Interface normal e ensino sob demanda
- Tela operacional direta, dois atalhos no cabeçalho; ajuda legada preservada, acessível pelo catálogo e F1 redirecionado ao guia.
- 13 guias por área, 12 tours (6 legados e 6 novos); catálogo separado com 13 aulas, 26 questões, 13 práticas e XP sem duplicação, revisão livre e progresso por perfil/dispositivo.
- Cabeçalho responsivo, diálogo acessível por teclado, sem aviso de tutorial automático; correção de corrida e reposicionamento do tour.
- 94 verificações de interface em cinco dimensões, via documento injetado no Chromium e ponte HTTP real; 8 testes do motor experimental. Não representa nova rodada de 100 mil ciclos nem homologação Windows.
