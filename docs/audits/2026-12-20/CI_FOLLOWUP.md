# Follow-up de CI — parser JavaScript

## Histórico de execuções observadas

### Run #1 — primeiro snapshot com workflow
- Run ID: `50711624373`
- SHA: `732e6ead2d14196b9d15aae4cf7504aa881a0737`
- Auditor estático: **PASS** — 18 arquivos, 25 referências, zero erros e zero avisos.
- Testes: **FAIL** — zero testes descobertos; faltavam marcadores de pacote.
- O resumo Bash também usava backticks em strings shell e provocava command substitution.

### Run #6 — primeira correção
- Run ID: `50711966342`
- SHA: `3c61351a014e36aaa8eb817dcb645fbe3ea9c669`
- A descoberta passou a localizar `structure.test_site_structure`, mas auditor e importação falharam na compilação de `JS_REFERENCE_RE` (`unterminated subpattern`).

### Run #14 — snapshot corrigido e aprovado
- Run ID: `50712223197`
- SHA auditado: `bf4f57c6bc119d9434fc95d1362a49264aa73e7d`
- Evento: `push`
- Resultado: **SUCCESS**.
- Auditor estático: **PASS**, 18 arquivos lidos, 25 referências locais, zero erros e zero avisos.
- Testes: **9 testes executados, 9 aprovados**.
- Artifact: `rufsic-site-audit-bf4f57c6bc119d9434fc95d1362a49264aa73e7d`, ID `17399944568`.

## Correções que levaram ao PASS

- Adicionados `tests/__init__.py` e `tests/structure/__init__.py` para descoberta recursiva.
- Corrigido o resumo Bash, removendo backticks de strings shell.
- Substituída a regex combinada por três padrões separados:
  - `JS_STATIC_IMPORT_RE`: imports e exports estáticos;
  - `JS_DYNAMIC_IMPORT_RE`: imports dinâmicos;
  - `JS_URL_RE`: `new URL(..., import.meta.url)`.
- Corrigido o escaping: uma única barra invertida de regex deve existir no arquivo Python; duplicá-la muda o significado do padrão.

## O que o PASS prova

O SHA `bf4f57c...` passou pelos checks estáticos e pelos nove testes do workflow. O relatório é válido somente para esse SHA. Um commit posterior, mesmo que altere apenas documentação, deve ser auditado novamente, conforme RUF-015.

## Limites que continuam explícitos

O workflow não executa browser, inspeção visual, leitor de tela, Lighthouse/Core Web Vitals ou verificação do deploy GitHub Pages. Esses testes permanecem separados e não são inferidos do resultado estático.
