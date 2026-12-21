# Arquitetura modular do RuFSiC

## Princípio

O RuFSiC é um site estático modular. A estrutura separa conteúdo de página, componentes reutilizáveis, lógica de domínio, estilos e recursos. A modularidade existe em pastas e em responsabilidades técnicas, não apenas em nomes de diretório.

## Camadas

1. **Páginas — `pages/<page>/index.html`**: conteúdo e composição exclusivos de cada rota.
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

O arquivo da raiz `index.html` existe somente como bootstrap/entrada padrão do GitHub Pages e encaminha para `pages/home/`. A rota Saiba mais é `pages/about/`; não existe HTML de conteúdo na raiz para essa página.

Todos os recursos usam referências relativas ou URLs derivadas de `import.meta.url`, evitando pressupor hospedagem na raiz do domínio.

## Como adicionar uma página

1. Criar `pages/<nome>/index.html` e `README.md`.
2. Criar `styles/pages/<nome>.css`.
3. Adicionar a rota em `modules/navigation/routes.js`.
4. Consumir os componentes globais existentes.
5. Adicionar assets exclusivos em `assets/<tipo>/pages/<nome>/`.
6. Atualizar testes e documentação.

## Como adicionar um componente

Criar `components/<nome>/<nome>.js` e README, adicionar seu CSS em `styles/components/<nome>.css`, e registrar no entry point. Não inserir a implementação em HTML de páginas.
