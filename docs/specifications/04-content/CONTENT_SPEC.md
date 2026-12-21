# Especificação de conteúdo e arquitetura de informação

## 1. Princípio

A navegação deve refletir páginas reais, não simular páginas por âncoras ou seções quando o requisito exige destinos independentes.

## 2. Páginas atuais

- `pages/home/index.html`: apresentação inicial do RuFSiC.
- `pages/about/index.html`: significado, propósito e desenvolvimento do projeto.

## 3. Navegação

A lista de rotas e rótulos deve viver em `modules/navigation/routes.js`. O header apenas apresenta essa configuração, marca a página ativa via `aria-current="page"` e deve permanecer consistente em todas as páginas.

## 4. Regras editoriais

Cada especificação deve indicar status, escopo, conceitos, critérios verificáveis e relação com a implementação. Diferenciar:
- implementado e verificado;
- parcialmente implementado;
- especificado, mas ainda não implementado;
- recomendado;
- não verificado.

Evitar promessas vagas como “totalmente acessível”, “seguro” ou “otimizado” sem critérios e evidências.

## 5. Metadados

Toda página pública deve conter idioma `pt-BR`, título único, descrição concisa e viewport. Metadados sociais e canonical devem ser adicionados quando a publicação e identidade de domínio estiverem confirmadas; não inventar URL pública.
