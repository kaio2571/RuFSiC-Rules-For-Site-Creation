# RuFSiC — Rules For Site Creation

Site e documentação do projeto. A arquitetura é modular: páginas, componentes, módulos, estilos, mídia e ferramentas possuem responsabilidades e diretórios próprios.

## Árvore principal

```text
.
├── index.html
├── pages/
│   ├── home/index.html
│   └── about/index.html
├── assets/
│   ├── images/{brand,pages}/
│   ├── videos/{brand,pages}/
│   ├── audio/{music,sound-effects,voice}/
│   ├── icons/ui/
│   └── fonts/local/
├── styles/
│   ├── main.css
│   ├── shared/
│   ├── components/
│   ├── pages/
│   └── utilities/
├── components/{site-header,site-footer}/
├── modules/navigation/
├── scripts/entries/
├── tools/{validation,media,build}/
├── data/
├── config/
├── docs/
│   ├── architecture/
│   ├── specifications/
│   └── audits/
├── tests/structure/
└── WORKING_PROTOCOL.md
```

## Páginas

- Página inicial: [pages/home/index.html](pages/home/index.html)
- Saiba mais: [pages/about/index.html](pages/about/index.html)

Cada página possui seu diretório. O `index.html` da raiz é apenas a entrada do GitHub Pages e encaminha para a página inicial.

## CSS e componentes

Todas as páginas carregam `styles/main.css`, que importa os tokens e camadas globais. Cada página importa também seu CSS específico. Header e footer são Web Components compartilhados; suas implementações não devem ser copiadas nas páginas.

## Especificações e auditoria

A documentação normativa do produto fica em [docs/specifications/](docs/specifications/README.md), organizada por tema e subtema. Relatórios de baseline e auditorias por snapshot ficam em [docs/audits/](docs/audits/README.md). A arquitetura está descrita em [docs/architecture/SITE_ARCHITECTURE.md](docs/architecture/SITE_ARCHITECTURE.md).

## Auditoria por branch

O workflow [site-audit.yml](.github/workflows/site-audit.yml) executa a auditoria estrutural de todo o site ao criar branches, em cada push, em PRs para `main` e sob acionamento manual. Cada execução registra o SHA, gera um resumo e publica um artifact com o relatório. A automação estática não substitui testes visuais, leitor de tela ou confirmação de deploy.

## Convenções

- Não colocar páginas secundárias, estilos, módulos, componentes, imagens ou ferramentas soltos na raiz.
- Criar uma subpasta por página, componente, módulo ou domínio de ferramenta.
- Manter nomes descritivos em minúsculas e separados por hífens.
- Usar caminhos relativos compatíveis com o subdiretório de hospedagem do GitHub Pages.
- Não criar pastas sem responsabilidade documentada.
- Não versionar credenciais, tokens, senhas ou dados pessoais.
- Ferramentas de desenvolvimento nunca devem ser carregadas em produção.

## Protocolo

Consultar [WORKING_PROTOCOL.md](WORKING_PROTOCOL.md) antes de qualquer alteração.
