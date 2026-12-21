# RuFSiC — Rules For Site Creation

Site e documentação do projeto. A arquitetura é modular: páginas, componentes, módulos, estilos, mídia e ferramentas possuem responsabilidades e diretórios próprios.

## Árvore principal

```text
.
├── index.html                         # Entrada obrigatória do GitHub Pages
├── pages/
│   ├── home/index.html                # Página inicial
│   └── about/index.html               # Saiba mais
├── assets/
│   ├── images/{brand,pages}/
│   ├── videos/{brand,pages}/
│   ├── audio/{music,sound-effects,voice}/
│   ├── icons/ui/
│   └── fonts/local/
├── styles/
│   ├── main.css                       # Único ponto de entrada CSS
│   ├── shared/                        # Design tokens, reset, base, layout e tipografia
│   ├── components/                    # CSS por componente compartilhado
│   ├── pages/                         # CSS exclusivo de cada página
│   └── utilities/                     # Acessibilidade e utilitários
├── components/
│   ├── site-header/
│   └── site-footer/
├── modules/
│   └── navigation/                    # Rotas e regras de navegação
├── scripts/entries/                   # Entradas que conectam os módulos da página
├── tools/{validation,media,build}/     # Ferramentas de desenvolvimento por finalidade
├── data/                              # Dados públicos e estruturados
├── config/                            # Configuração pública, sem segredos
├── docs/architecture/                 # Documentação arquitetural
├── tests/structure/                   # Testes estruturais
└── WORKING_PROTOCOL.md                # Regras de trabalho e validação
```

## Páginas

- Página inicial: [pages/home/index.html](pages/home/index.html)
- Saiba mais: [pages/about/index.html](pages/about/index.html)

Cada página possui seu próprio diretório. O arquivo `index.html` na raiz é apenas a porta de entrada exigida pelo GitHub Pages e redireciona para a página inicial. O conteúdo de Saiba mais não fica na raiz.

## CSS compartilhado e modular

Todas as páginas carregam `styles/main.css`. Esse arquivo importa as camadas compartilhadas e os estilos comuns dos componentes. Depois carregam somente o CSS específico da própria página em `styles/pages/`.

- `styles/shared/`: identidade visual, reset, base, layout e tipografia.
- `styles/components/`: header, footer e demais componentes reutilizáveis.
- `styles/pages/`: ajustes exclusivos de cada página.
- `styles/utilities/`: acessibilidade e classes utilitárias.

## Componentes e módulos

Header e footer são componentes reutilizáveis, registrados pelo ponto de entrada `scripts/entries/site.js`. Regras de navegação e destinos ficam centralizados em `modules/navigation/routes.js`. Não duplicar implementação de componentes nas páginas.

## Convenções

- Não colocar páginas, estilos, módulos ou componentes novos soltos na raiz.
- Criar uma subpasta por página, componente, módulo ou domínio de ferramenta.
- Manter nomes em minúsculas, com hífens e responsabilidade explícita.
- Recursos locais devem usar caminhos relativos; evitar caminhos absolutos que quebrem no subdiretório do GitHub Pages.
- Não criar pastas vazias sem finalidade documentada.
- Não versionar credenciais, tokens, senhas ou dados pessoais.
- Toda nova pasta deve ter responsabilidade documentada e ser refletida nesta árvore.
- Ferramentas de desenvolvimento nunca devem ser carregadas em produção.

## Protocolo

Consultar [WORKING_PROTOCOL.md](WORKING_PROTOCOL.md) antes de qualquer alteração.
