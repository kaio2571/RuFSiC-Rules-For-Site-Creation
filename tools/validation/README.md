# tools/validation/

Ferramentas de auditoria estática do site inteiro.

## Execução local

```bash
python tools/validation/check_site.py --output site-audit-report.md
python -m unittest discover -s tests -p "test_*.py" -v
```

O auditor verifica arquivos canônicos, páginas, HTML, anchors, imports e URLs relativos de CSS/JS, assets órfãos, budgets básicos e regras mínimas de arquitetura. O relatório é válido apenas para o snapshot analisado.

A verificação é estática. Não substitui browser real, leitor de tela, teste visual, pentest ou confirmação de deploy.
