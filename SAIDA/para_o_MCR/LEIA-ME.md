# Entrega do Laboratório Esotérico para o MCR (01/12/2026, versão 2)

- `tecnicas_por_concurso.csv` (separador `;`): um concurso por linha, com data, as 6 dezenas e, para cada técnica, DUAS colunas: `c_<técnica>` = acertos (0 a 6) que a técnica teria dado e `n_<técnica>` = quantas dezenas ela marcou naquele concurso.
- O esperado muda por concurso: com n dezenas marcadas de 60 e 6 sorteadas, o esperado de acertos é n × 6/60 = n/10 e a variância é n × (6/60) × (54/60) × (60 − n)/59 (hipergeométrica). As técnicas de cruzamento (união de duas) marcam de 6 a 14 dezenas conforme o concurso; por isso o n é por concurso.
- `tecnicas_catalogo.csv`: de onde vem cada coluna, com n médio, mínimo e máximo, o esperado médio por jogo e a média de acertos observada. (A versão 1 trazia o n de um concurso só e subestimava pela metade o esperado de 7 técnicas de cruzamento; corrigido.)
- Origem dos dados: sorteios do MCR (cópia do Lab com sha256) e datas de E:\PROJETOS\ASTRAL\PROGRAMA_V1\astral\eventos_mega.json, E:\PROJETOS\MCR - padro de dados massivos\MEGA_REAL\entradas\real\sorteios_caixa_detalhe.csv.
- O Lab não escreve nas pastas do MCR. Quem quiser usar copia estes arquivos.
- Resultado esperado: igual ao acaso. Nada aqui prevê sorteio.
