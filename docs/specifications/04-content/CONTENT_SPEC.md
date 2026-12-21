# Especificação de conteúdo e arquitetura de informação

## 1. Princípio

A navegação deve refletir páginas reais, não simular páginas por âncoras ou seções quando o requisito exige destinos independentes.

## 2. Páginas públicas atuais

- `pages/home/index.html`: apresentação do projeto e acesso aos conteúdos.
- `pages/content/index.html`: índice da biblioteca, com os conteúdos efetivamente publicados.
- `pages/layouts/index.html`: primeiro guia editorial, sobre organização de layouts e estilização.
- `pages/about/index.html`: significado, propósito e desenvolvimento do projeto.

Cada página possui seu próprio diretório e CSS específico. A página de índice de conteúdos é distinta dos artigos/guias individuais.

## 3. Navegação

A lista de rotas e rótulos vive em `modules/navigation/routes.js`. O header apresenta a configuração, marca a página ativa via `aria-current="page"` e permanece consistente em todas as páginas. O guia de Layouts e Estilização pertence à seção Conteúdos, portanto essa opção permanece ativa durante a leitura do guia.

## 4. Estrutura recomendada para um guia

Um guia deve apresentar, de forma proporcional ao assunto:
- título específico e resumo do objetivo;
- contexto e princípio central;
- seções organizadas por subtema;
- exemplos ou padrões práticos quando úteis;
- limitações, exceções ou dependências relevantes;
- critérios de verificação;
- links de navegação para o índice e conteúdos relacionados.

Índices internos devem usar âncoras válidas e não podem substituir páginas independentes quando houver destinos editoriais distintos.

## 5. Regras editoriais

Cada especificação ou guia deve indicar status, escopo, conceitos, critérios verificáveis e relação com a implementação. Diferenciar:
- implementado e verificado;
- parcialmente implementado;
- especificado, mas ainda não implementado;
- recomendado;
- em planejamento;
- não verificado.

O índice da biblioteca deve priorizar os conteúdos que já foram publicados. Não acrescentar listas de temas futuros, áreas de roadmap ou blocos editoriais adicionais sem solicitação explícita. Não ampliar uma página com seções promocionais ou de apresentação que não façam parte do escopo pedido.

Evitar promessas vagas como “totalmente acessível”, “seguro” ou “otimizado” sem critérios e evidências. Exemplos de código são ilustrativos, salvo quando explicitamente documentados como testados.

## 6. Metadados

Toda página pública deve conter idioma `pt-BR`, título único, descrição concisa e viewport. Metadados sociais e canonical devem ser adicionados quando a publicação e identidade de domínio estiverem confirmadas; não inventar URL pública.
