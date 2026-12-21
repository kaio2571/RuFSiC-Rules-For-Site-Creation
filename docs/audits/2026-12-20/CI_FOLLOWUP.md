# Follow-up de CI — parser JavaScript

## Execuções observadas

### Run #1
- Run ID: `50711624373`
- SHA: `732e6ead2d14196b9d15aae4cf7504aa881a0737`
- Auditor estático: PASS — 18 arquivos, 25 referências, zero erros/avisos.
- Testes: FAIL — zero testes descobertos; faltavam marcadores de pacote.
- Resumo Bash: substituição de comando causada por backticks nas strings shell.

### Run #6
- Run ID: `50711966342`
- SHA: `3c61351a014e36aaa8eb817dcb645fbe3ea9c669`
- Parser estático e teste falharam na compilação de `JS_REFERENCE_RE`: `re.PatternError: missing ), unterminated subpattern`.
- Os testes agora eram descobertos, mas falharam ao importar o módulo do auditor pela mesma regex.

## Correções posteriores

- `tests/__init__.py` e `tests/structure/__init__.py` adicionados para descoberta recursiva.
- Strings de Job Summary corrigidas para não usar backticks em comandos shell.
- Parser JS dividido em `JS_STATIC_IMPORT_RE`, `JS_DYNAMIC_IMPORT_RE` e `JS_URL_RE`, evitando grupos alternativos frágeis e cobrindo import/export estático, import dinâmico e `new URL(..., import.meta.url)`.
- Correção implementada no commit `a35beccbd3acf0bf292e198e03a6bf4aaac93fbf`.

## Estado

A correção do parser está commitada. A próxima execução de CI deve ser conferida no SHA atual; até que exista log final para esse SHA, a auditoria automatizada completa permanece `NOT_RUN`. Não classificar os runs anteriores como PASS.
