# Laboratório Esotérico — V1.2.0

## Escopo e resultados
Base: ZIP V1.1. Todos os arquivos originais dessa distribuição preservados, alguns atualizados. Nova rodada: 100.000 ciclos, 702.000 verificações, zero falhas nas propriedades exercitadas. Semente 20261212. Consulte ciclos_v12.json. Regressão: 198 testes contabilizados (192 aprovados, 6 ignorados, zero falhas), em 12 grupos; logs em regressao_v12.txt. Os dez testes de regressão V1.1/V1.2 foram repetidos com sucesso. Autoteste local: 8/8. Sintaxe Python e JavaScript verificada. Testes de estado e propriedades não equivalem a 100 mil revisões por agentes de IA nem a garantia de ausência de defeitos. Houve uma execução conjunta interrompida pelo limite da ferramenta; a execução por grupos completou os testes. Não houve publicação no GitHub.

## Alterações rastreáveis
- lab/estatistica.py: cálculo binomial por recorrência em torno da moda e normalização; evita overflow em históricos grandes. Probabilidades de cauda muito pequenas ainda estão limitadas à precisão de ponto flutuante. Texto explica compatibilidade com o acaso, não comprovação de igualdade.
- lab/entrada_http.py e runtime_local.py: validação do JSON, chaves duplicadas, UTF-8, números não finitos e complexidade; rejeição de framing HTTP ambíguo e requisições cross-site identificadas pelo navegador.
- lab/sessoes_mobile.py e runtime_local.py: sessão com 30 min de inatividade, 8 h absolutas, 5 falhas/IP e 30 globais em 5 min, logout com revogação e nova checagem após fila da API. Rede ainda HTTP sem TLS, não usar em redes públicas.
- lab/armazem.py: escrita e backup via arquivo temporário exclusivo, fsync e substituição atômica. Sem coordenação entre processos externos. Sem migração SQLite geral; mantém compatibilidade JSON.
- lab/treino_lab.py, treino_local.py e pendulo_mesa.py: identificadores aleatórios mais longos, sais maiores para novos registros, validação explícita do selo nos treinos de dezenas e simples local, validação de entradas. Selos históricos mantidos; representação truncada antiga de 16 caracteres mantida para compatibilidade.
- web/app.js e historico_local.js: associa histórico ao perfil original da requisição; evita aplicar resposta atrasada após troca de perfil; captura pêndulo completo via pen_selar, logout e mensagem de sessão encerrada.
- web/responsivo_v2.css: foco visível, alvos táteis, ajustes estreitos e redução de animação. Sem confirmação visual de WCAG.
- .github/workflows/windows.yml: mantém bancada V1.1 e inclui nova bancada V1.2. Instalador atualizado para 1.2.0.

## Pesquisa técnica consultada e uso
- OWASP Session Management: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html — expiração e revogação no servidor.
- OWASP CSRF: https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html — controles de origem e Fetch Metadata.
- Python JSON: https://docs.python.org/3/library/json.html — limitação de dados não confiáveis.
- Hypothesis stateful: https://hypothesis.readthedocs.io/en/latest/stateful.html — inspiração para cenários sequenciais. A implementação é própria, não depende de Hypothesis.
- NIST DOE: https://www.itl.nist.gov/div898/handbook/pri/section3/pri33.htm — distinguir protocolo, controle e independência. Mantido treino clássico, com ressalva na leitura binomial. Próxima etapa: protocolo independente explícito e análise separada.
- SQLite: https://www.sqlite.org/atomiccommit.html — referência para durabilidade; não representa migração completa nesta rodada.
- MDN armazenamento: https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria — histórico local continua sujeito a quotas e limpeza.
- OWASP HTML5: https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html — evitar informações sensíveis no armazenamento web; histórico mantém somente resumos.
- WCAG 2.2: https://www.w3.org/TR/WCAG22/ — foco, toque, reflow.
- Microsoft WebView2: https://learn.microsoft.com/pt-br/microsoft-edge/webview2/concepts/distribution — mantém instalador Evergreen, runtime pode exigir internet; compilação e instalação reais pendentes.

## Limites
Windows EXE e instalador não compilados nesta sessão Linux. Não houve homologação visual ou celular físico; histórico local não é execução offline integral. As 6 exclusões de teste permanecem relacionadas a ambiente/integrações. O manual DOCX legado foi preservado, sem reedição; as novas instruções estão no README, SECURITY e neste relatório. O ZIP é distribuição de código ativo e não inclui os RAR originais de pesquisa e backups, preservados separadamente. A análise estatística não demonstra capacidades paranormais, prevê sorteios ou orienta apostas.
