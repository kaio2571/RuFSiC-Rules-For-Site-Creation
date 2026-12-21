# Relatórios de auditoria

Cada relatório registra o repositório, branch, HEAD SHA, data, escopo, arquivos inspecionados, evidências, achados, severidade, testes executados e verificações não realizadas.

- [Baseline de 20/12/2026](2026-12-20/BASELINE_AUDIT.md): estado inicial após a estrutura modular, antes das correções e da automação.

Auditorias automáticas por branch geram um Job Summary e um artifact `site-audit-report.md` no GitHub Actions. O relatório é associado ao SHA avaliado. Relatórios gerados não são commitados automaticamente no branch.
