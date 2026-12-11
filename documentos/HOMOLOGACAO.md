# Homologação consolidada — Laboratório Esotérico
**Idealização e desenvolvimento: Douglas Corrêa Cavasso.**
## 1.6.0-rc2 — 11/12/2026 — NÃO HOMOLOGADO
Base remota: 43a3be84cd81299c673e309b960774c040c6c9bd (V1.4). Não é uma fusão integral dos ZIPs V1.5/V1.6 RC1, que precisam ser reconciliados com o repositório.
Evidência: execução Actions 48788358867, job 149994513453: 206 testes, 1 falha, 7 ignorados; o Windows não chegou a compilar. O teste procurava uma substring numérica em JSON e confundia um hash legítimo com o concurso oculto. Agora testa a lista permitida de campos e a ausência da semente.
- Página inicial de apresentação separada de web/index.html. Sem link direto para binário não verificado.
- WebView2 existente -> instalador offline Microsoft assinado -> bootstrapper assinado. Não instala Python global. Downloads apenas no ambiente de build, com verificação de assinatura e tentativas limitadas.
- UTF-8 explícito para HTTP, relatório e compilação. Inno com BOM.
- Atalho Celular opcional no cabeçalho. PIN e modos anteriores permanecem.
- Pipeline sem publicação automática de releases. Artefatos são candidatos de teste.
## Matriz de aprovação
| Requisito | Estado |
|---|---|
| Falha original do CI | REPROVADO na V1.4; correção submetida |
| Instalação Windows x64, execução, reinstalação e desinstalação | NÃO TESTADO nesta revisão |
| Windows 10/11 físicos, instalação offline limpa, rollback completo de binários | NÃO TESTADO |
| Linux/macOS desktop e ARM64 | NÃO TESTADO; não anunciar binários |
| Inglês integral da aplicação, tooltips completos, aulas por ferramenta | NÃO TESTADO/incompleto |
| Celular físico Android/iOS | NÃO TESTADO |
| Preservação integral dos ZIPs anteriores | NÃO TESTADO; não apagar arquivos locais |
| Licença de redistribuição e assinatura do executável | NÃO TESTADO |
## Regras de publicação
Conforme protocolo universal: preservar funcionalidades e dados, não exigir compilação do usuário, validar links e instaladores reais, testar atualização e rollback, registrar evidências, não publicar uma versão final enquanto houver requisitos obrigatórios sem aprovação. Não confundir testes de fonte, simulações, compilação e homologação.
