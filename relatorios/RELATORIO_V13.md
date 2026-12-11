# V1.3 — Relatório da terceira rodada

## Pesquisa
- NIST, Confidence intervals: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm — intervalo de Wilson para proporções.
- Center for Open Science, Preregistration: https://www.cos.io/initiatives/prereg — separação de hipóteses confirmatórias e exploratórias, plano anterior à observação.
- MDN, IndexedDB e persistência: https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API e https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria — estudados; migração para IndexedDB não aplicada nesta rodada, preservando o armazenamento móvel existente.

## Alterações
O novo motor é complementar aos treinos antigos. Elimina feedback intermediário na nova modalidade, alteração/reenvio conflitante de respostas, salto de índice, acesso cruzado pelo identificador e inferência confirmatória em coleta interrompida. A persistência é transacional por SQLite, com uma sessão aberta por perfil. A confiança é avaliada pelo erro quadrático de probabilidades binárias. O controle é simulado e independente das respostas humanas. A interpretação requer replicação, multiplicidade e controles adicionais. O selo não é uma assinatura independente nem impede edição do computador por seu proprietário.

## Testes reais
- `ciclos_v13.json`: 100.000 cenários, 900.000 verificações, zero falhas. Cenários com dez tentativas e Wilson até 10.000; não constituem 100.000 revisões de IA, testes visuais ou testes de carga HTTP.
- `autoteste_v13.json`: 10/10, inclusive criação e conclusão via HTTP.
- `regressao_v13_grupos.txt`: 192 testes em 12 grupos concluídos, 186 aprovados, 6 ignorados, zero reprovações nos grupos concluídos. Grupo `teste_contas.py` excedeu 30 segundos; execução global também excedeu limite. Não contabilizado como aprovado. `regressao_v13.txt` é saída parcial da execução global interrompida.
- Sintaxe de todos os JS via node --check e compilação sintática Python sem erros.

## Pendências
Não houve homologação em Windows/celular físico, build EXE, execução do workflow no GitHub, teste visual nem validação de todos os testes de contas. Acesso móvel segue dependente do PC e HTTP na LAN; não há novo motor offline. A migração IndexedDB, aprendizado adaptativo, editor de símbolos e modo aula global ficam para outras rodadas. A nova aula é específica do protocolo. O pacote mantém a versão anterior do manual Word e a documentação suplementar em Markdown.
