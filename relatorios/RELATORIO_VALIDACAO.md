# Relatório de validação — 1.1.0

## Verificações efetivamente realizadas
- Suíte unitária/integrada: 193 testes contabilizados, 187 aprovados, 6 ignorados, nenhuma falha ou erro na última execução completa. Após fechar conexões SQLite explicitamente, 5 testes de regressão direcionados passaram novamente.
- Autoteste local POSIX: 8/8 (HTML, ícone, manual, base, treino, sigilo, numerologia, grafo).
- Bancada automatizada: 100.000 ciclos determinísticos e aleatórios com seed 20261211, 1.002.000 verificações, 0 falhas. Categorias: normalização de probabilidades, média, caudas, ordem da mesa, regras, entradas-limite, entradas adversariais, I Ching, selos, variância zero, geometria e SVG. O relatório JSON guarda a contagem e duração.
- Sintaxe Python e JavaScript verificada. Inventário dos pontos de entrada: 80/80 ações, 12/12 abas e 28/28 módulos anteriores presentes.

A bancada automatizada não equivale a 100 mil rodadas independentes de agentes de IA nem a 100 mil edições do código. Foram realizadas rodadas reais de correção e regressão, depois estresse automatizado. O inventário comprova presença de interfaces/módulos, não equivalência semântica absoluta. Nenhum teste garante ausência de todos os defeitos.

## Bloqueios
- O Chromium retornou ERR_BLOCKED_BY_ADMINISTRATOR. Não há homologação visual concluída da interface desktop ou celular, apesar das alterações responsivas e verificações de sintaxe.
- As seis verificações ignoradas dependem de recursos externos/ambiente: consulte a suíte de testes e seu log. Tarô, ASTRAL, MCR e GEP externos não foram integralmente homologados.
- Windows x64: o ambiente desta entrega é Linux. Não foi produzido o EXE real nem executado o instalador Windows. Pipeline pronto para compilação e verificação da instalação/atualização em Windows; seus resultados futuros não são contabilizados aqui.
- A base recebida contém cinco concursos sem datas verificadas (3090–3094). Mantidos sem preenchimento inventado.
- Não foi encontrado arquivo ICO original na versão ativa. Reconstituído o símbolo existente ◇, com variação de cor azul/dourada, para ICO, SVG e PNG. A identidade precisa de aprovação visual do responsável.
- O pacote contém a versão ativa, não cópias de todo o acervo de pesquisa, capturas de tela e backups históricos dos RARs. Arquivos originais preservados.

## Evidências
`ciclos_100000.json`, `testes_unitarios.txt`, `regressao_final.txt`, `autoteste_local.json`, `inventario.json`, `navegador.json`.
