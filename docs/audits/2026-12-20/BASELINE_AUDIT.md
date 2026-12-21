# Auditoria baseline — RuFSiC

**Data local do relatório:** 20 de dezembro de 2026  
**Repositório:** `kaio2571/RuFSiC-Rules-For-Site-Creation`  
**Branch:** `main`  
**HEAD avaliado:** `af7eb5c8381697471e6e9e35dcfecc28f74deb97`  
**Tree SHA:** `a86e34b19f321ef7ba8696ae40a43a34a5a8a8fb`  
**Parent:** `60dac0a94ef95d21abab31f991378e9c1fd4cf0b`  
**Tamanho da árvore:** 107 entradas (incluindo pastas e READMEs).

## 1. Resumo executivo

O RuFSiC possui uma base estática multipágina com separação funcional entre páginas, componentes, módulos de navegação, estilos e assets. O escopo é pequeno e não há backend, autenticação, banco de dados, formulários ou processamento de dados pessoais identificado no snapshot.

A arquitetura é coerente para a fase atual, mas o sistema de validação existente era insuficiente para suportar a exigência de auditoria por branch: as regex para imports de CSS/JS usam escapes duplicados e não detectam corretamente os padrões reais. Também havia um asset de marca sem nome funcional, sem transparência real e sem referência no header.

## 2. Escopo e método

### 2.1 Evidências inspecionadas

- árvore recursiva completa do commit `af7eb5c`;
- `README.md` e `WORKING_PROTOCOL.md`;
- duas páginas HTML;
- bootstrap `index.html`;
- Web Components do header e footer;
- módulo de rotas e entry point;
- folhas CSS globais, compartilhadas, de componente, página e utilitário;
- arquitetura atual e READMEs de diretórios;
- validador Python e testes estruturais existentes;
- commit posterior ao merge que adicionou `assets/images/brand/Untitled.png`.

A imagem `Untitled.png` foi conferida por seu blob SHA (`4d0f3d5eb4987cec34fe12289e2870b998c719c0`) e por inspeção visual do arquivo correspondente: o quadriculado de transparência está incorporado aos pixels RGB; não existe canal alpha. O header, por sua vez, continuava referenciando `rufsic-mark.svg`.

### 2.2 Limitações

Não foi possível executar navegador real, Lighthouse, leitor de tela, teste manual de teclado, deploy ou acesso público ao GitHub Pages nesta auditoria baseline. A configuração de Pages não foi confirmada. Não se declara conformidade WCAG nem aprovação visual.

## 3. Inventário de arquitetura

| Área | Estado observado |
|---|---|
| Entrada GitHub Pages | `index.html` redireciona para `pages/home/` |
| Página inicial | `pages/home/index.html` |
| Saiba mais | `pages/about/index.html` |
| Header | Web Component em `components/site-header/` |
| Footer | Web Component em `components/site-footer/` |
| Rotas | `modules/navigation/routes.js` |
| Entry point | `scripts/entries/site.js` |
| CSS global | `styles/main.css` importa as camadas |
| CSS compartilhado | tokens, reset, base, tipografia e layout |
| CSS específico | home e about |
| Assets | diretórios por mídia e finalidade |
| Testes | 3 verificações estruturais em unittest |
| Validador | inspeção parcial de HTML, CSS e JS |
| CI de auditoria | não havia workflow de auditoria de branch no snapshot |
| Backend/API | não identificado; não está no escopo atual |

## 4. Achados

### AUD-001 — Validador não detecta corretamente imports CSS/JS

**Severidade:** HIGH  
**Confiança:** alta  
**Estado:** corrigido nesta entrega, sujeito à execução do novo workflow.

O arquivo `tools/validation/check_site.py` usa padrões como `\\s` e `\\.js` dentro de raw strings, o que procura barras invertidas literais em vez de whitespace/extensão. Isso faz a varredura deixar passar imports quebrados. O validador também não verificava `url()` de CSS, referências de assets em JavaScript e arquivos de mídia órfãos.

**Impacto:** uma auditoria poderia terminar sem apontar dependências locais quebradas, gerando falsa confiança sobre o site completo.

**Correção:** substituir a extração por padrões testados, verificar imports, URLs relativas, anchors, imagens, assets e budgets, e adicionar testes unitários para o próprio validador.

### AUD-002 — Asset de marca sem nome funcional e sem transparência

**Severidade:** MEDIUM  
**Confiança:** alta  
**Estado:** corrigido nesta entrega, se o asset RGBA otimizado passar na validação final.

O arquivo `assets/images/brand/Untitled.png` possui 1.404.439 bytes, formato RGB (sem alpha), e mostra o padrão quadriculado no próprio conteúdo. Não era referenciado pelo header; o componente continuava usando o SVG provisório.

**Impacto:** asset órfão, maior que o orçamento proposto e inadequado como logo transparente.

**Correção:** remover o arquivo achatado, usar um PNG RGBA otimizado com nome semântico e apontar o header para o arquivo correto. Preservar o SVG provisório apenas se ainda houver uso ou justificar sua remoção.

### AUD-003 — Ausência de skip link nas páginas

**Severidade:** MEDIUM  
**Confiança:** alta  
**Estado:** correção incluída nesta entrega; teste em browser permanece NOT_RUN.

As páginas não ofereciam um link para saltar diretamente ao conteúdo principal. Usuários de teclado precisariam atravessar a navegação em cada carregamento.

**Correção:** incluir link de salto focável e alvo `main` com identificador estável em ambas as páginas; validar sequência de foco em browser.

### AUD-004 — Custom elements sem display de bloco explícito

**Severidade:** LOW  
**Confiança:** alta  
**Estado:** correção incluída nesta entrega.

`<site-header>` e `<site-footer>` funcionam como wrappers de conteúdo de bloco, mas não havia regra global declarando seu display. A aparência depende do comportamento padrão de elementos customizados.

**Correção:** declarar explicitamente `site-header, site-footer { display: block; }` na camada base e cobrir por revisão de CSS.

### AUD-005 — Verificações de browser e publicação ausentes

**Severidade:** MEDIUM  
**Confiança:** alta  
**Estado:** NOT_RUN.

Não havia evidência de inspeção visual, navegação manual, teste em viewports, Lighthouse, leitor de tela ou confirmação de GitHub Pages no baseline.

**Impacto:** a validação estrutural não demonstra fidelidade visual, interação real ou disponibilidade pública.

**Correção:** automatizar verificações estáticas por branch e manter um gate de browser/publicação separado e explicitamente registrado.

### AUD-006 — Ausência de automação de auditoria por branch

**Severidade:** HIGH para o processo de qualidade  
**Confiança:** alta  
**Estado:** workflow adicionado nesta entrega; primeira execução automática depende de workflow presente em `main`.

O baseline não possuía workflow que disparasse ao criar/atualizar branches e em PRs.

**Correção:** adicionar GitHub Actions com eventos `create`, `push`, `pull_request` e `workflow_dispatch`, permissões read-only, relatório por SHA e artifact.

## 5. Pontos fortes observados

- páginas independentes e diretórios por página;
- CSS separado por camadas;
- header e footer compartilhados;
- rotas centralizadas;
- ausência de backend e de dependências externas identificadas no código inspecionado;
- CSS usa tokens e regras responsivas;
- preferência por `prefers-reduced-motion`;
- documentação de arquitetura e protocolo na raiz/área docs.

## 6. Riscos e lacunas residuais

1. Ainda é necessária inspeção visual das duas páginas em browser real.
2. Contraste precisa ser medido para todos os estados e fundos; tokens por si só não provam WCAG.
3. O comportamento em telas muito estreitas, sobretudo marca + navegação, precisa ser exercitado.
4. A publicação GitHub Pages não foi confirmada nesta auditoria.
5. Não existe teste E2E/browser automatizado no baseline; esta entrega automatiza inspeção estrutural e de referências.
6. O site suporta apenas tema escuro no snapshot auditado.

## 7. Matriz de validação baseline

| Verificação | Estado | Evidência |
|---|---|---|
| Árvore recursiva | PASS | 107 entradas no SHA registrado |
| Leitura das páginas | PASS | dois HTMLs consultados |
| Separação home/about | PASS | diretórios separados |
| CSS por camadas | PASS | main + shared/components/pages/utilities |
| Componentes compartilhados | PASS | header/footer importados no entry point |
| Rotas centralizadas | PASS | módulo routes.js |
| Regex do validador | FAIL | raw strings com escapes duplicados |
| Asset gerado em uso | FAIL | PNG órfão; header aponta para SVG |
| Skip link | FAIL | ausente nos dois HTMLs |
| Display block dos custom elements | UNKNOWN/FAIL | regra ausente no CSS inspecionado |
| Navegação manual | NOT_RUN | sem browser |
| Responsividade visual | NOT_RUN | sem browser |
| WCAG 2.2 AA | NOT_RUN | sem auditoria humana completa |
| GitHub Pages | UNKNOWN | endpoint de configuração não confirmado |
| Deploy público | NOT_RUN | URL não aberta |

## 8. Decisão do baseline

**Veredicto:** PARTIAL — a estrutura modular está presente, mas o validador inicial não era confiável e havia pendências de asset e acessibilidade. Os achados AUD-001 a AUD-004 são tratados no patch que acompanha este relatório; AUD-005 permanece como gate visual/manual; AUD-006 é atendido pela automação adicionada, que só passa a cobrir novas branches após sua integração à branch padrão.

## 9. Fontes de inspiração independentes

Foram consultados os temas de auditoria de repositório, QA independente, engenharia frontend e ciclo de mudança do projeto IA Roadmap. A adaptação para RuFSiC usa apenas princípios gerais de evidência, baseline, testes proporcionais, acessibilidade e rastreabilidade; não importa arquitetura de agentes ou contratos específicos daquele projeto.
