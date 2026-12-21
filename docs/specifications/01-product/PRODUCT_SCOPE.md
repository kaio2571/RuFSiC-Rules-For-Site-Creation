# Especificação de produto — RuFSiC

**Status:** baseline de produto, versão 1.0  
**Produto:** Rules For Site Creation  
**Tipo atual:** site estático, multi-page, sem backend próprio.

## 1. Objetivo

O RuFSiC documenta princípios, regras e especificações para orientar criação de sites claros, consistentes, acessíveis, seguros e tecnicamente sustentáveis. O próprio site deve servir de exemplo da aplicação progressiva dessas regras.

## 2. Usuários e necessidades

Público inicial: pessoas que planejam, desenvolvem, revisam ou mantêm sites. O conteúdo deve ser compreensível e acionável, com linguagem técnica proporcional ao tema e exemplos verificáveis.

## 3. Escopo atual confirmado

- Página inicial e página independente “Saiba mais”.
- Navegação comum entre páginas.
- Header e footer reutilizáveis como Web Components.
- CSS modular por tokens, base, componentes, páginas e utilitários.
- Módulo centralizado de rotas.
- Assets locais organizados por tipo e finalidade.
- Documentação, especificações e validação automatizada em evolução.

## 4. Fora do escopo implementado atualmente

Não há evidência no snapshot auditado de backend, autenticação, banco de dados, contas, formulários transacionais, CMS, API própria, área administrativa, pagamentos, analytics ou personalização por usuário. Não documentar essas capacidades como existentes.

Possíveis evoluções precisam de requisito explícito, análise de risco, arquitetura e critérios de aceitação próprios.

## 5. Princípios de produto

1. Conteúdo estruturado antes de decoração.
2. Navegação previsível e consistente.
3. Regras com objetivo, justificativa, exemplos e critérios de verificação.
4. Acessibilidade e responsividade como requisitos, não acabamento opcional.
5. Proveniência e licença documentadas para recursos externos.
6. Nenhuma afirmação de conformidade sem teste suficiente.

## 6. Critérios de aceitação para novas páginas

Toda nova página deve ter:
- diretório canônico em `pages/<slug>/index.html`;
- título, descrição e idioma do documento;
- header e footer compartilhados;
- rota cadastrada em `modules/navigation/routes.js`;
- CSS próprio em `styles/pages/<slug>.css`;
- conteúdo semântico e navegável por teclado;
- caminhos locais válidos e cobertura no auditor;
- documentação curta da finalidade quando a página criar uma nova área de conteúdo.

## 7. Métricas qualitativas

A evolução do produto será avaliada por cobertura de requisitos, consistência entre páginas, acessibilidade observada, ausência de links quebrados, peso de mídia, clareza do conteúdo e regressões detectadas. Contagem de arquivos, componentes ou testes não é métrica isolada de qualidade.
