# tests/

Testes automatizados e roteiros reproduzíveis.

- `structure/`: árvore canônica, separação de páginas, componentes e rotas.
- Testes do auditor: extração de referências CSS/JS, resolução de caminhos e ausência de erros estruturais.

Execução: `python -m unittest discover -s tests -p "test_*.py" -v`. Registrar comando, ambiente, SHA e resultado; nunca marcar inspeção visual como concluída sem abrir a interface.
