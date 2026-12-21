# Especificações do RuFSiC

Este diretório reúne as especificações técnicas e editoriais do RuFSiC por tema. Os documentos descrevem o produto que existe, os contratos que devem orientar sua evolução e os critérios objetivos de aceitação. Não presumem funcionalidades ainda não implementadas.

## Índice temático

| Tema | Documento | Subtemas |
|---|---|---|
| Produto | [01 — Escopo e requisitos](01-product/PRODUCT_SCOPE.md) | objetivo, usuários, escopo, não objetivos |
| Arquitetura | [02 — Arquitetura do site](02-architecture/ARCHITECTURE_SPEC.md) | páginas, componentes, módulos, dependências, rotas |
| Design system | [03 — Sistema visual](03-design/DESIGN_SYSTEM_SPEC.md) | tokens, tipografia, layout, responsividade, temas |
| Conteúdo | [04 — Arquitetura de informação](04-content/CONTENT_SPEC.md) | hierarquia, navegação, conteúdo, metadados |
| Recursos | [05 — Assets e mídia](05-assets/ASSET_SPEC.md) | imagens, vídeos, áudio, ícones, fontes, licenças |
| Acessibilidade | [06 — Acessibilidade](06-accessibility/ACCESSIBILITY_SPEC.md) | semântica, teclado, foco, contraste, movimento |
| Qualidade | [07 — QA e auditoria](07-quality/QUALITY_SPEC.md) | critérios, testes, severidade, evidências, branch audit |
| Segurança | [08 — Segurança e privacidade](08-security/SECURITY_SPEC.md) | superfície de ataque, conteúdo confiável, dados e permissões |
| Desempenho | [09 — Desempenho](09-performance/PERFORMANCE_SPEC.md) | mídia, CSS, JavaScript, carregamento, budgets |
| Ciclo de mudança | [10 — Auditoria de branches](10-change-control/BRANCH_AUDIT.md) | gatilhos, snapshot, CI, resultados e limitações |

## Relatórios

Os relatórios de auditoria são armazenados em `docs/audits/`, separados por data e snapshot. O relatório inicial após a arquitetura modular está em [BASELINE_AUDIT.md](../audits/2026-12-20/BASELINE_AUDIT.md).

## Como interpretar os documentos

- **Implementado:** confirmado no snapshot descrito por evidência.
- **Especificado:** requisito aprovado/documentado, mas ainda pode não existir no código.
- **Recomendado:** melhoria proposta, não obrigação implementada.
- **NOT_RUN / BLOCKED / INCONCLUSIVE:** verificação não executada, bloqueada ou sem evidência suficiente.

Uma especificação não prova que o recurso foi implementado. Consulte o relatório de auditoria e o commit correspondente.
