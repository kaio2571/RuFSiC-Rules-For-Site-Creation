# Especificação de acessibilidade

**Alvo de engenharia:** WCAG 2.2 nível AA para fluxos e páginas públicas aplicáveis. Este alvo não significa certificação ou conformidade já demonstrada.

## 1. Documento e semântica

- Usar `lang="pt-BR"`, título único, landmarks semânticos e hierarquia de headings.
- Uma página de conteúdo deve ter um H1 principal e headings subsequentes em ordem lógica.
- Elementos customizados usados como containers de bloco devem declarar `display: block`.
- Disponibilizar link de salto para conteúdo principal antes da navegação.
- Links navegam; buttons executam ações.

## 2. Teclado e foco

- Todas as ações e rotas devem funcionar sem mouse.
- Foco visível e ordem previsível.
- Skip link visível ao receber foco.
- Não remover outline sem substituto com contraste.
- O foco não deve ficar encoberto pelo header sticky.

## 3. Nomes acessíveis e imagens

- Controles devem ter nome acessível.
- Imagens informativas precisam de texto alternativo que comunique sua finalidade.
- Imagens decorativas devem usar `alt=""`.
- Não duplicar o nome da marca no texto alternativo quando o link já tem rótulo acessível equivalente.

## 4. Contraste, reflow e movimento

- Verificar contraste de texto normal, texto grande, controles e foco.
- Testar zoom/reflow e largura mínima de 320 CSS px.
- Informação não pode depender apenas de cor, hover ou animação.
- Respeitar `prefers-reduced-motion`.

## 5. Evidência requerida

Combinar:
1. inspeção estática de HTML/CSS;
2. ferramentas automáticas como apoio;
3. navegação por teclado e verificação de foco;
4. inspeção em viewports e zoom;
5. revisão humana de fluxo e conteúdo;
6. leitor de tela quando disponível.

Uma ferramenta automática isolada ou score Lighthouse não certifica WCAG.
