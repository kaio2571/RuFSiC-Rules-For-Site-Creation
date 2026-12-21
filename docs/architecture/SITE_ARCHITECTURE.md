# Arquitetura modular do RuFSiC

## Princípio

O RuFSiC é um site estático modular. A estrutura separa conteúdo de página, componentes reutilizáveis, lógica de domínio, estilos e recursos. A modularidade existe em pastas e em responsabilidades técnicas, não apenas em nomes de diretório.

## Camadas

1. **Páginas — `pages/<page>/index.html`**: conteúdo e composição exclusivos de cada rota. Páginas atuais: `home`, `content`, `layouts` e `about`.
2. **Componentes — `components/<component>/`**: unidades visuais reutilizáveis. Header e footer são Web Components registrados uma vez.
3. **Módulos — `modules/<domain>/`**: regras e dados de domínio sem responsabilidade de apresentação. Rotas ficam centralizadas em `modules/navigation/routes.js`.
4. **Entradas — `scripts/entries/`**: inicializam e conectam componentes e módulos.
5. **Estilos — `styles/`**:
   - `shared/`: tokens, reset, base, tipografia e layout globais;
   - `components/`: um CSS por componente;
   - `pages/`: um CSS por página;
   - `utilities/`: acessibilidade e regras transversais;
   - `main.css`: ponto único de importação das camadas globais.
6. **Assets — `assets/<media-type>/<purpose>/`**: mídia subdividida por formato e finalidade.
7. **Tools — `tools/<purpose>/`**: validação, processamento de mídia e build, sempre fora do runtime de produção.

## Regras de dependência

- Páginas podem importar o entry point e CSS.
- O entry point registra componentes.
- Componentes podem consumir módulos de domínio.
- Módulos não devem importar componentes ou estilos.
- CSS de página não deve redefinir tokens globais.
- Ferramentas não devem ser importadas pelo site.
- Componentes comuns não podem ser copiados em cada página.

## Rotas e GitHub Pages

O arquivo da raiz `index.html` existe somente como bootstrap/entrada padrão do GitHub Pages e encaminha para `pages/home/`. Rotas entre páginas usam caminhos relativos compatíveis com a publicação em subdiretório. Mantenha as páginas públicas no mesmo nível de diretórios para preservar a resolução comum usada pelo header compartilhado.

## Conteúdo

A biblioteca é uma página independente em `pages/content/`. Cada guia pode ter uma página própria, como `pages/layouts/`, além de CSS específico em `styles/pages/`. A área editorial não deve ser confundida com as especificações internas do repositório.

## Como adicionar uma página

1. Criar `pages/<nome>/index.html` e `README.md`.
2. Criar `styles/pages/<nome>.css`.
3. Adicionar a rota em `modules/navigation/routes.js`.
4. Consumir os componentes globais existentes.
5. Adicionar assets exclusivos em `assets/<tipo>/pages/<nome>/`.
6. Atualizar testes e documentação.

## Como adicionar um componente

Criar `components/<nome>/<nome>.js` e README, adicionar seu CSS em `styles/components/<nome>.css`, e registrar no entry point. Não inserir a implementação em HTML de páginas.
