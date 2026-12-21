# Auditoria por branch — contrato operacional

## 1. Regra

Toda nova branch deve receber auditoria completa do snapshot inicial. Cada push subsequente e cada PR para `main` repetem a auditoria no novo SHA. A automação avalia todo o site, não apenas o diff.

## 2. Gatilhos

O workflow `.github/workflows/site-audit.yml` deve executar:
- `create`: quando uma branch é criada, ignorando tags.
- `push`: quando qualquer branch recebe novos commits.
- `pull_request`: quando PR para `main` abre, reabre, sincroniza ou fica pronta para revisão.
- `workflow_dispatch`: execução manual para auditoria pontual.

O evento `create` só poderá ser usado após o workflow estar presente na branch padrão `main`. Portanto, esta branch inicial é auditada manualmente e a automação passa a cobrir novas branches após o merge da configuração.

## 3. Snapshot e checkout

- Registrar `github.sha`, nome do evento, referência e branch.
- Em `create`, auditar a referência criada.
- Em `pull_request`, auditar o merge ref do evento para incluir a revisão candidata.
- Não reutilizar resultados antigos quando SHA mudar.
- Checkout e scripts executam com `contents: read`, sem secrets.

## 4. Auditoria executada

O workflow deve:
1. executar o auditor estático do site inteiro;
2. executar testes unitários/estruturais;
3. gerar um relatório Markdown com SHA, evento, erros, avisos e testes;
4. publicar o relatório no Job Summary e como artifact;
5. falhar no caso de erro estrutural/obrigatório;
6. nunca declarar inspeção visual ou publicação como feita sem browser/deploy real.

## 5. Escopo de verificação automatizada

- Árvore e arquivos obrigatórios.
- HTML: título, idioma, viewport, landmarks, IDs duplicados, referências locais, âncoras e imagens sem alt.
- CSS: `@import`, `url()` de assets, imports ausentes.
- JavaScript: imports relativos e URLs relativas criadas em módulos.
- Rotas e caminhos internos.
- Assets órfãos e budgets de tamanho.
- Estrutura e convenções da raiz.
- Testes estruturais.

## 6. Verificações manuais/visuais

A automação estática não comprova:
- fidelidade visual, composição ou ausência de clipping;
- funcionamento de animação e interação em browser real;
- contraste perceptual em todos os estados;
- experiência em leitor de tela;
- GitHub Pages publicado ou acessível;
- compatibilidade em navegadores reais.

Essas verificações precisam de um gate visual separado e evidência de browser.

## 7. Resultado e severidade

Falhas obrigatórias devem resultar em exit code diferente de zero. Avisos permanecem visíveis e precisam ser triados. `NOT_RUN` não é PASS. Todo relatório é válido apenas para o SHA avaliado.

## 8. Retenção

Cada execução conserva um artifact `site-audit-report.md` associado ao workflow run e SHA. Não commitar automaticamente relatórios gerados no branch, evitando ruído e commits recursivos.
