# Especificação de QA, auditoria e qualidade

## 1. Objetivo

Cada branch nova deve receber uma auditoria do site inteiro no snapshot que ela introduz. A auditoria não deve se limitar aos arquivos alterados: mudanças em CSS, assets, rotas, componentes e conteúdo podem gerar regressões em áreas não tocadas diretamente.

## 2. Cobertura mínima da auditoria

1. Integridade estrutural e arquivos canônicos.
2. Páginas, rotas, links internos e âncoras.
3. Referências de HTML, CSS, JavaScript, fontes e mídia.
4. Imports estáticos/dinâmicos e caminhos relativos.
5. Componentes compartilhados e contratos entre camadas.
6. Semântica HTML, títulos, alt, foco e skip link.
7. Responsividade por inspeção estática e browser quando disponível.
8. Segurança de conteúdo, permissões e dados.
9. Performance de imagens, fontes, CSS e JavaScript.
10. Documentação, especificações e consistência com a implementação.

## 3. Níveis de evidência

| Nível | Estado | Evidência |
|---|---|---|
| E1 | Inspeção de árvore | Tree recursiva e HEAD SHA |
| E2 | Inspeção de arquivos | Arquivos atuais recuperados e revisados |
| E3 | Validação estática | Scripts/format validators realmente executados |
| E4 | Testes automatizados | Testes, comando, exit code e snapshot |
| E5 | Navegador | Páginas abertas, links clicados, viewports |
| E6 | Publicação | Deploy e URL acessados com sucesso |

Um nível não substitui o outro. Ausência de execução deve ser `NOT_RUN`, não PASS.

## 4. Severidade

- **CRITICAL:** risco de segurança, perda de dados ou indisponibilidade grave.
- **HIGH:** fluxo principal quebrado, navegação essencial sem funcionar, ou falha de integridade que invalida a auditoria.
- **MEDIUM:** barreira acessível, regressão visual ou funcional importante, risco relevante de manutenção ou asset incorreto no site.
- **LOW:** melhoria de SEO, consistência, legibilidade, orçamento ou manutenção sem bloqueio do uso essencial.
- **INFO:** observação sem defeito confirmado.

Cada achado deve incluir ID, evidência, localização, impacto, confiança, status, correção proposta e teste de confirmação.

## 5. Estados de resultado

- `PASS`: critérios cobertos aprovados.
- `FAIL`: critério obrigatório falhou.
- `BLOCKED`: impedimento real.
- `NOT_RUN`: teste aplicável não executado.
- `UNKNOWN`: estado não foi determinado.
- `INCONCLUSIVE`: evidência insuficiente ou ambígua.

Não tratar WARN como sucesso total; listar avisos separadamente.

## 6. Independência e rastreabilidade

Auditorias devem apontar para o SHA avaliado, comandos e resultados. Uma revisão anterior não aprova outro SHA. O autor de uma alteração pode preparar testes, mas deve reexaminar o resultado final contra os critérios e registrar os testes que não conseguiu executar.

## 7. Critérios de merge

- Nenhum erro HIGH/CRITICAL aberto.
- Erros estáticos obrigatórios resolvidos.
- Testes exigidos aprovados no SHA candidato.
- Falhas ambientais ou visuais não executadas claramente registradas.
- Diff revisado, escopo rastreável e documentação atualizada.
- Decisão de merge autorizada; workflow verde sozinho não autoriza merge.
