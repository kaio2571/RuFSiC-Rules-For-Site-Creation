# styles/

Arquitetura CSS em camadas:

- `main.css`: ponto de entrada que importa as camadas globais.
- `shared/`: tokens, reset, base, tipografia e layout.
- `components/`: um CSS por componente compartilhado.
- `pages/`: um CSS por página.
- `utilities/`: acessibilidade e estilos transversais.

Não concentrar o CSS do projeto em `main.css` e não duplicar regras globais nos arquivos de página.
