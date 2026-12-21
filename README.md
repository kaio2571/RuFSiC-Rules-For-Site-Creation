# RuFSiC — Rules For Site Creation

Site e documentação do projeto.

## Estrutura

```text
.
├── index.html                 # Entrada do GitHub Pages
├── saiba-mais.html            # Redirecionamento legado
├── pages/                     # Páginas HTML independentes
├── assets/
│   ├── images/                # Logos, fotografias e imagens rasterizadas
│   ├── videos/                # Vídeos e animações
│   ├── audio/                 # Áudios, narrações e efeitos
│   ├── icons/                 # Símbolos e ícones vetoriais
│   └── fonts/                 # Fontes locais licenciadas
├── styles/                    # CSS
├── scripts/                   # Entradas e integrações do navegador
├── modules/                   # Lógica JavaScript reutilizável
├── components/                # Padrões reutilizáveis de interface
├── tools/                     # Ferramentas de desenvolvimento
├── data/                      # Dados estáticos não sensíveis
├── config/                    # Configurações públicas e exemplos
├── docs/                      # Documentação técnica
├── tests/                     # Testes e roteiros de validação
└── WORKING_PROTOCOL.md        # Protocolo operacional
```

## Convenções

- Cada página navegável é um arquivo independente em `pages/`.
- `index.html` na raiz permanece como entrada compatível com GitHub Pages; a página real fica em `pages/index.html`.
- O arquivo `saiba-mais.html` na raiz preserva URLs antigas por redirecionamento.
- Recursos de mídia ficam em `assets/`, separados por tipo.
- CSS compartilhado fica em `styles/`; lógica do browser fica em `scripts/` e `modules/`.
- Ferramentas de desenvolvimento não devem ser carregadas na página em produção.
- Nunca versionar credenciais, tokens ou dados pessoais em `config/` ou `data/`.
- Use nomes descritivos, minúsculos e separados por hífens.
- Consulte `WORKING_PROTOCOL.md` antes de qualquer alteração.
