# Especificação de arquitetura — RuFSiC

**Status:** arquitetura atual inspecionada em `main`; evolução sujeita a ADR quando alterar fronteiras.

## 1. Modelo arquitetural

Site estático multipágina com módulos JavaScript ES nativos e Web Components. Não há framework ou bundler exigido pela arquitetura atual.

## 2. Camadas canônicas

| Camada | Localização | Responsabilidade |
|---|---|---|
| Bootstrap da hospedagem | `index.html` | Encaminhar a entrada do GitHub Pages para a página inicial |
| Páginas | `pages/<slug>/index.html` | Conteúdo e composição exclusivos da rota |
| Componentes | `components/<component>/` | Unidades de interface reutilizáveis |
| Módulos de domínio | `modules/<domain>/` | Regras e dados independentes de apresentação |
| Entradas do browser | `scripts/entries/` | Registrar e conectar componentes |
| CSS compartilhado | `styles/shared/` | Tokens, reset, base, tipografia e layout |
| CSS de componentes | `styles/components/` | Apresentação dos componentes reutilizáveis |
| CSS por página | `styles/pages/` | Variações específicas da rota |
| Utilitários CSS | `styles/utilities/` | Acessibilidade e regras transversais |
| Recursos | `assets/<type>/<purpose>/` | Imagens, vídeos, áudio, ícones e fontes |
| Ferramentas | `tools/<purpose>/` | Verificação e manutenção fora do runtime de produção |

## 3. Direção de dependências

- HTML da página importa CSS e um entry point.
- Entry point importa componentes compartilhados.
- Componentes podem importar módulos de domínio.
- Módulos não importam componentes, DOM ou CSS.
- CSS de página pode complementar tokens compartilhados, mas não redefinir a identidade global unilateralmente.
- Ferramentas e testes não podem entrar no bundle/runtime da página.
- Dependências externas devem ser justificadas, versionadas e auditadas.

## 4. Páginas e rotas

Cada página vive em `pages/<slug>/index.html`. O diretório é o caminho canônico; a rota e os rótulos de navegação são centralizados em `modules/navigation/routes.js`. O `index.html` da raiz existe por compatibilidade com GitHub Pages, não como cópia da home. Páginas secundárias não ficam na raiz.

As rotas atuais usam caminhos relativos compatíveis com a hospedagem em subdiretório. Sempre testar a resolução no contexto real de GitHub Pages; não substituir por caminhos iniciados em `/` sem considerar o prefixo do repositório.

## 5. Componentes

Header e footer são componentes globais. Cada componente deve ter diretório próprio, implementação pequena, README, CSS associado em `styles/components/`, contrato de entrada e comportamento acessível. Não duplicar marcação nas páginas.

Custom elements que funcionam como wrappers de blocos devem declarar `display: block` explicitamente.

## 6. Regra para novas abstrações

Criar módulo, componente, ferramenta ou camada nova somente quando houver responsabilidade reutilizável ou fronteira clara. Não fragmentar arquivos pequenos em abstrações artificiais. O objetivo é coesão, baixo acoplamento e manutenção, não maximizar o número de diretórios.

## 7. Mudança arquitetural

Mudanças que alterem caminhos canônicos, carregamento, contratos, navegação ou dependências devem:
1. identificar consumidores e páginas afetadas;
2. atualizar especificação e teste estrutural;
3. manter compatibilidade ou registrar migração;
4. ser validadas na branch e SHA exatos;
5. atualizar este documento e o README quando a arquitetura mudar.
