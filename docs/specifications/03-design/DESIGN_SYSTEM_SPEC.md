# Especificação do design system

**Status:** tokens dark atuais confirmados; tema claro, tipografia final e componentes adicionais não implementados.

## 1. Objetivo

Manter identidade visual consistente sem replicar valores arbitrariamente em cada página. Tokens globais são a fonte de verdade para cor, espaçamento, tipografia, largura e formas.

## 2. Tokens atuais

Fonte: `styles/shared/tokens.css`.

| Token | Valor atual | Uso |
|---|---|---|
| `--color-background` | `#10131a` | Fundo principal |
| `--color-surface` | `#171c26` | Superfície |
| `--color-surface-raised` | `#1b2830` | Superfície elevada |
| `--color-text` | `#f4f6fb` | Texto principal |
| `--color-muted` | `#a5adbd` | Texto secundário |
| `--color-accent` | `#83e0c2` | Destaques |
| `--color-border` | `rgba(255,255,255,.10)` | Divisores |
| `--color-focus` | `#a2f3d9` | Foco |
| `--content-width` | `1080px` | Conteúdo |
| `--page-gutter` | `clamp(18px,5vw,40px)` | Margens laterais |

## 3. Arquivos de estilo

- `styles/shared/tokens.css`: valores semânticos globais.
- `reset.css`: normalização.
- `base.css`: documento e fundo.
- `typography.css`: hierarquia textual.
- `layout.css`: containers e padrões gerais.
- `styles/components/`: estilos por componente.
- `styles/pages/`: estilos por rota.
- `styles/utilities/`: foco, movimento reduzido e utilitários.
- `main.css`: ordem de importação; não concentrar regras de produto.

## 4. Tipografia e hierarquia

A pilha atual usa Inter e fontes de sistema como fallback. Títulos usam escala fluida com `clamp()`. Texto corrido prioriza legibilidade e altura de linha. Não adicionar font files ou carregar fontes remotas sem necessidade e licença adequada.

## 5. Layout e responsividade

O conteúdo usa largura máxima e gutters fluidos. O header tem breakpoint atual em 560px. Toda nova alteração deve ser inspecionada em larguras de 320, 375, 560, 768, 1024 e 1440px, cobrindo overflow, navegação, foco, quebra de títulos e alvos de toque. O código atual possui regras responsivas, mas não há evidência de inspeção visual nesses viewports no baseline.

## 6. Temas

O baseline suporta apenas tema escuro (`color-scheme: dark`). Tema claro ou alternância persistente não devem ser anunciados como existentes. Uma implementação futura deve criar tokens semânticos por tema, respeitar preferência do sistema e testar contraste em ambos.

## 7. Estados e movimento

Usar estados visuais explícitos para hover, foco, ativo e desabilitado quando existirem controles. Respeitar `prefers-reduced-motion`. Não usar cor como único indicador de estado.

## 8. Critérios de consistência

- Não repetir valores de cor globais em folhas de página se houver token.
- Componentes reutilizáveis recebem um CSS compartilhado.
- CSS de página não altera globalmente elementos genéricos sem justificativa.
- Foco visível deve permanecer perceptível em todos os fundos.
- Alterações de tokens exigem inspeção das duas páginas.
