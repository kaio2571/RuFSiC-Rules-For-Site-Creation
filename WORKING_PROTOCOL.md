# WORKING_PROTOCOL — Protocolo de trabalho e validação

**Projeto:** RuFSiC — Rules For Site Creation  
**Repositório:** `kaio2571/RuFSiC-Rules-For-Site-Creation`  
**Branch de referência:** `main`  
**Idioma:** Português (Brasil)

Este documento registra um incidente real ocorrido durante a criação das páginas iniciais do RuFSiC e estabelece um procedimento de trabalho para reduzir a repetição dos mesmos erros.

Ele é uma referência operacional. **Não é, por si só, um mecanismo técnico capaz de obrigar um assistente a obedecê-lo.** Seu uso precisa ser comprovado por consulta efetiva, evidências de implementação e validações que possam ser conferidas.

---

## 1. Objetivo do protocolo

O objetivo é garantir que o trabalho seja conduzido a partir do pedido real, do estado real do projeto e de evidências verificáveis.

O processo deve evitar especialmente:

- interpretar incorretamente requisitos explícitos;
- substituir o resultado solicitado por uma aproximação mais fácil;
- modificar arquivos sem inspecionar o estado atual do repositório;
- dizer que um documento foi lido sem tê-lo consultado;
- afirmar que algo foi testado quando apenas o código foi inspecionado;
- declarar uma publicação concluída sem confirmar que o site está acessível;
- esquecer decisões e regras entre etapas ou sessões;
- repetir uma correção já solicitada pelo usuário.

A prioridade é entregar o resultado pedido, não apenas produzir uma resposta que pareça demonstrar progresso.

---

## 2. Relatório do incidente — 20 de dezembro de 2026

### 2.1 Pedido original

Foi solicitado:

> “faca apenas um html simples com um header com duas opcoes, a pagina inicial e saiba mais no header, com uma logo gerada por ia e o nome”

O requisito continha uma navegação com duas opções: **Página inicial** e **Saiba mais**. A intenção correta era ter duas páginas distintas, acessíveis pelo mesmo header.

### 2.2 Primeira implementação incorreta

Foi criado apenas o arquivo `index.html`, com:

- um header;
- um link para `#inicio`;
- um link para `#saiba-mais`;
- duas seções no mesmo documento HTML.

Isso criou uma página única com navegação por âncoras, em vez de duas páginas independentes.

**Causa principal:** o pedido foi interpretado como duas seções de uma página, embora a navegação solicitada devesse ter dois destinos de página separados.

**Efeito:** o resultado entregue não correspondia ao requisito funcional.

### 2.3 Outro requisito não cumprido: logo gerada por IA

A solicitação também especificava uma logo gerada por IA.

A primeira implementação usou um SVG escrito manualmente no próprio HTML. Isso pode servir como uma marca vetorial provisória, mas **não equivale a uma imagem gerada por IA**.

O requisito visual foi, portanto, atendido apenas parcialmente e não deve ser marcado como concluído.

### 2.4 Pedido de hospedagem

Em seguida, foi solicitado que o projeto fosse hospedado.

Foi indicada a opção GitHub Pages e fornecido o endereço esperado, além das instruções para configurar:

- Source: Deploy from a branch;
- Branch: `main`;
- Folder: `/ (root)`.

Entretanto, a configuração do GitHub Pages não foi ativada ou confirmada pelo assistente, e não foi verificado um deploy concluído.

**Conclusão correta:** houve uma orientação de configuração; não houve comprovação de hospedagem ativa.

O endereço abaixo foi apresentado como endereço previsto, não como publicação confirmada:

`https://kaio2571.github.io/RuFSiC-Rules-For-Site-Creation/`

### 2.5 Correção depois da manifestação do usuário

Depois que o usuário apontou explicitamente que queria duas páginas, a implementação foi corrigida:

- `index.html`: página inicial;
- `saiba-mais.html`: página independente de apresentação do projeto;
- header compartilhando a mesma identidade visual;
- links de navegação apontando para os arquivos HTML correspondentes.

Foram registrados estes commits:

| Alteração | Commit |
|---|---|
| Criação inicial de `index.html` | `5e9fcb95e3d8e55e4dd57becdf0f04903dfd836` |
| Correção de `index.html` | `eb8f5493118151fe5a359c410257e0a5abba78ad` |
| Criação de `saiba-mais.html` | `8a740b38db260d844b697ff81a137e901eccd99b` |

### 2.6 Validações que foram realmente realizadas

Após a correção, os dois arquivos foram novamente consultados no GitHub.

Foram conferidos:

- existência de `index.html`;
- existência de `saiba-mais.html`;
- presença do link para `index.html` no header;
- presença do link para `saiba-mais.html` no header;
- ausência do antigo destino `#saiba-mais` na página inicial.

Identificadores de conteúdo observados na última consulta:

| Arquivo | SHA do conteúdo |
|---|---|
| `index.html` | `fb19f9c03884772d5834a39c820a23f56ccf91fd` |
| `saiba-mais.html` | `af358b10b6127f270648d8abf324af54b363c06f` |

A listagem remota da branch `main` também confirmou esses dois arquivos.

### 2.7 Validações que NÃO foram realizadas

Para evitar qualquer falsa impressão de conclusão, fica registrado que não foram comprovados:

- teste visual das duas páginas em navegador;
- teste manual de navegação clicando nos links;
- inspeção de responsividade em dispositivos ou larguras diferentes;
- execução de ferramenta automatizada de validação HTML;
- configuração ativa do GitHub Pages;
- execução bem-sucedida de um deploy;
- acesso público ao endereço hospedado;
- criação de uma logo por IA.

**Estado final do incidente:** a separação estrutural das duas páginas foi implementada e conferida nos arquivos remotos. A validação visual, a logo gerada por IA e a hospedagem continuam sem comprovação.

---

## 3. Regras obrigatórias para novas tarefas

As regras abaixo devem ser aplicadas antes, durante e depois de qualquer alteração no projeto.

### RUF-001 — Consultar o protocolo de verdade

No início de cada nova sessão de trabalho neste repositório:

1. Consultar este arquivo diretamente no GitHub, na branch de trabalho.
2. Confirmar que o conteúdo foi recuperado com sucesso.
3. Identificar a versão consultada por meio do commit ou SHA do arquivo.
4. Consultar também as instruções específicas do projeto que forem relevantes para a tarefa.

Não afirmar que leu este documento por memória, por inferência ou porque ele foi citado em uma conversa anterior.

Se a consulta falhar, informar o problema. Não declarar a leitura como concluída.

### RUF-002 — Inspecionar o estado atual antes de modificar

Antes de qualquer alteração:

1. Confirmar repositório e branch.
2. Consultar a árvore de arquivos relevante.
3. Ler o conteúdo atual dos arquivos que serão modificados.
4. Verificar o histórico ou os commits recentes quando isso afetar a decisão.
5. Identificar alterações existentes que não devem ser sobrescritas.

Não presumir que o repositório está vazio, atualizado ou igual ao estado observado em outra sessão.

### RUF-003 — Transformar o pedido em critérios verificáveis

Antes de implementar, extrair do pedido:

- quantidade de páginas, arquivos ou componentes;
- comportamento de cada elemento;
- destinos de links e rotas;
- requisitos visuais;
- tecnologias e restrições;
- resultado esperado;
- critérios que permitirão considerar a tarefa concluída.

Requisitos explícitos devem ser preservados literalmente em seu sentido funcional.

Exemplo deste incidente:

| Requisito | Critério verificável |
|---|---|
| Duas páginas | Dois arquivos HTML independentes |
| Página inicial | `index.html` |
| Saiba mais | `saiba-mais.html` |
| Header nas duas páginas | Ambas apresentam a navegação |
| Navegação entre páginas | Os links apontam para os arquivos corretos |
| Logo gerada por IA | Existe um recurso visual efetivamente gerado por IA e integrado ao site |

Duas páginas não podem ser substituídas por duas seções, abas ou âncoras sem autorização explícita do usuário.

Se um requisito for realmente ambíguo e alterar materialmente a arquitetura ou o resultado, fazer uma única pergunta objetiva antes de implementar. Não perguntar novamente algo que o usuário já esclareceu.

### RUF-004 — Não reduzir o escopo silenciosamente

Não substituir:

- páginas independentes por seções;
- componentes funcionais por imagens estáticas;
- integração real por exemplos demonstrativos;
- geração por IA por desenho manual;
- testes executados por simples leitura de código;
- publicação por instruções de publicação.

Uma alternativa só pode substituir o requisito original mediante autorização do usuário ou quando a limitação for informada de maneira explícita.

Se parte do pedido não puder ser concluída, entregar a parte possível e registrar claramente o que ficou pendente.

### RUF-005 — Implementar o pedido completo

Durante a implementação:

1. Trabalhar nos arquivos e locais corretos.
2. Manter consistência entre páginas e componentes relacionados.
3. Preservar funcionalidades já existentes.
4. Evitar alterações não solicitadas.
5. Não inventar dependências, resultados, conteúdo ou integrações.
6. Não encerrar a tarefa antes de conferir todos os critérios de aceitação.

Para solicitações de geração de imagem, usar a ferramenta de geração de imagem quando esse for o requisito explícito. Se for usada uma ilustração manual, identificá-la como manual.

### RUF-006 — Validar em níveis separados

A validação deve ser registrada por nível. Um nível não substitui o outro.

| Nível | O que significa | Evidência aceitável |
|---|---|---|
| V1 — Arquivos | Os arquivos existem e têm o conteúdo esperado | Consulta ao repositório ou filesystem |
| V2 — Estrutura | Links, referências, rotas e dependências apontam para destinos existentes | Inspeção automatizada ou manual reproduzível |
| V3 — Testes | Testes ou validadores foram executados | Comando executado e resultado observado |
| V4 — Interface | A interface foi aberta e inspecionada visualmente | Evidência de navegador ou ferramenta visual |
| V5 — Publicação | O serviço está publicado e acessível | Deploy confirmado e endereço aberto com sucesso |

Uma validação deve ser marcada como **não executada** quando não houver evidência de execução.

Não usar expressões como “testado”, “funcionando”, “publicado” ou “validado” para níveis que não foram efetivamente verificados.

### RUF-007 — Links e páginas devem ser verificados

Em sites com mais de uma página:

- verificar a existência de cada arquivo de destino;
- verificar os links em todas as páginas relevantes;
- confirmar que o menu permanece consistente;
- confirmar que nenhum link ainda aponta para uma âncora antiga;
- verificar referências a CSS, JavaScript, imagens e fontes;
- realizar navegação real no navegador quando houver ferramenta disponível.

A conferência do texto do link, isoladamente, não comprova que a navegação funciona.

### RUF-008 — Hospedagem exige confirmação real

Ao publicar um projeto:

1. Verificar a configuração do provedor.
2. Configurar a origem de publicação quando houver permissão e ferramenta apropriada.
3. Acompanhar o processo de deploy.
4. Confirmar que o deploy terminou com sucesso.
5. Abrir o endereço publicado.
6. Verificar pelo menos a página inicial e os caminhos internos essenciais.

Se não houver permissão ou ferramenta para ativar a hospedagem, entregar instruções claras e marcar a publicação como pendente.

Um endereço previsível não é evidência de que um site está hospedado.

### RUF-009 — Não afirmar leitura ou execução sem evidência

É proibido afirmar que:

- um arquivo foi lido sem consulta real;
- um teste foi executado sem execução;
- um commit foi enviado sem confirmação da operação;
- uma configuração foi alterada sem confirmação;
- um serviço foi publicado sem verificação de acesso;
- uma imagem foi gerada por IA quando foi desenhada manualmente.

Quando a evidência for parcial, a declaração também deve ser parcial.

### RUF-010 — Registrar alterações e rastreabilidade

Para cada tarefa que modificar o repositório, registrar:

- arquivos criados, alterados ou removidos;
- branch utilizada;
- commits produzidos;
- identificadores de conteúdo relevantes;
- testes executados e resultados;
- verificações não realizadas;
- pendências restantes.

Não usar apenas a frase “concluído” como relatório de execução.

### RUF-011 — Tratar correções do usuário como requisitos prioritários

Quando o usuário apontar uma divergência:

1. Reconhecer a divergência sem discutir contra o requisito.
2. Comparar o resultado atual com o pedido original.
3. Corrigir a causa, não apenas o sintoma.
4. Verificar novamente os critérios afetados.
5. Registrar a lição neste documento quando ela representar uma regra reutilizável.

Não exigir que o usuário repita uma especificação já informada.

### RUF-012 — Não confundir promessa com mecanismo de garantia

Este protocolo orienta o trabalho, mas sua existência não prova que foi cumprido.

Para cada tarefa, a conformidade deve ser demonstrada com evidências específicas. O assistente não deve declarar conformidade apenas porque afirma ter seguido o protocolo.

Quando for possível, controles técnicos adicionais — testes automatizados, CI, validação de links, revisão de alterações e proteção de branch — devem complementar o procedimento.

Nenhum workflow de CI, isoladamente, prova que um assistente leu ou compreendeu este documento.

### RUF-013 — Consolidar decisões entre etapas

Antes de iniciar uma nova fase:

- recuperar a versão atual deste protocolo;
- revisar decisões e restrições relevantes;
- verificar o estado real do projeto;
- preservar o que já foi aprovado;
- registrar mudanças de direção;
- não reintroduzir soluções que já foram rejeitadas pelo usuário.

A continuidade deve ser sustentada por arquivos e histórico verificáveis, não apenas pela memória da conversa.

---

## 4. Checklist operacional obrigatório

Este checklist deve ser utilizado em toda tarefa que altere o repositório.

### Antes da implementação

- [ ] Consultei este protocolo nesta sessão.
- [ ] Registrei a versão/SHA consultada.
- [ ] Confirmei o repositório e a branch.
- [ ] Inspecionei os arquivos relevantes.
- [ ] Converti o pedido em critérios de aceitação.
- [ ] Preservei a quantidade e o tipo de elementos pedidos.
- [ ] Identifiquei os limites de acesso e das ferramentas disponíveis.

### Durante a implementação

- [ ] Alterei os arquivos corretos.
- [ ] Não substituí requisitos por aproximações silenciosas.
- [ ] Preservei os recursos existentes que não deveriam mudar.
- [ ] Registrei arquivos e commits produzidos.

### Depois da implementação

- [ ] Consultei novamente os arquivos modificados.
- [ ] Conferi todos os critérios de aceitação.
- [ ] Executei os testes disponíveis e registrei os resultados.
- [ ] Separei verificações realizadas de verificações pendentes.
- [ ] Não declarei testes visuais ou publicação sem evidência.
- [ ] Informei objetivamente o estado final.

---

## 5. Modelo de relatório de execução

Toda tarefa relevante deve terminar com um relatório neste formato:

```text
TAREFA:
[descrição objetiva do pedido]

PROTOCOLO:
[arquivo consultado]
[SHA ou commit da versão consultada]
[regras aplicadas]

BASE:
[repositório]
[branch]
[commit inicial ou estado identificado]

CRITÉRIOS DE ACEITAÇÃO:
[lista de resultados exigidos]

ALTERAÇÕES:
[arquivos criados, alterados ou removidos]

COMMITS:
[identificadores e finalidade]

VALIDAÇÕES:
[V1 — arquivos: resultado]
[V2 — estrutura: resultado]
[V3 — testes: resultado]
[V4 — interface: resultado]
[V5 — publicação: resultado]

PENDÊNCIAS:
[itens ainda não comprovados ou não concluídos]

ESTADO FINAL:
[concluído, parcialmente concluído ou bloqueado]
```

Não preencher um campo com suposições. Usar **“não executado”**, **“não verificado”** ou **“bloqueado”** quando aplicável.

---

## 6. Estado atual do site RuFSiC

Este é o estado observado na consulta ao repositório durante a elaboração deste documento.

| Item | Estado |
|---|---|
| `index.html` | Existe na branch `main` |
| `saiba-mais.html` | Existe na branch `main` |
| Links entre as duas páginas | Presentes nos dois arquivos |
| Conteúdo remoto dos dois HTMLs | Consultado |
| Navegação real em navegador | Não verificada |
| Layout visual em navegador | Não verificado |
| Responsividade visual | Não verificada |
| Logo efetivamente gerada por IA | Pendente |
| GitHub Pages configurado | Não confirmado |
| Deploy do GitHub Pages | Não confirmado |
| URL pública acessível | Não confirmada |

### Próximas pendências técnicas

1. Criar e integrar a logo por IA solicitada originalmente.
2. Abrir as duas páginas em navegador e validar a navegação.
3. Verificar responsividade e apresentação visual.
4. Ativar ou confirmar o GitHub Pages.
5. Confirmar o deploy e acessar a URL pública.

A conclusão de uma dessas pendências não deve ser usada para marcar as demais como concluídas.

---

## 7. Limites e responsabilidade

Este documento reduz ambiguidades e estabelece evidências esperadas, mas não altera automaticamente o funcionamento interno do assistente, não cria memória infalível e não bloqueia tecnicamente uma ação incorreta.

A garantia disponível é a rastreabilidade: arquivos, commits, testes, resultados e pendências podem ser inspecionados.

Se o assistente não conseguir consultar o documento, acessar o repositório, executar um teste ou confirmar uma publicação, deverá declarar a limitação antes de afirmar que a etapa foi concluída.

**A regra central é simples: nenhuma afirmação de execução deve exceder a evidência disponível.**

---

## 8. Manutenção deste documento

- Este arquivo deve permanecer na raiz do repositório.
- Mudanças nas regras devem ser registradas por commit.
- Incidentes relevantes devem ser adicionados com data, descrição, impacto, causa, correção e evidências.
- Regras antigas não devem ser removidas silenciosamente; mudanças devem preservar o histórico da decisão.
- No início de cada nova sessão neste repositório, consultar a versão atual deste arquivo.


---

## 9. RUF-014 — Arquitetura modular e organização por responsabilidade

A estrutura do projeto deve ser modular na prática. Criar diretórios de categoria sem subdividir os arquivos por responsabilidade não atende a este requisito.

### 9.1 Separação obrigatória

- Cada página deve ficar em `pages/<page>/index.html`, com um diretório próprio.
- Cada componente reutilizável deve ficar em `components/<component>/`, com implementação e README próprios.
- Cada domínio lógico deve ficar em `modules/<domain>/`; regras de domínio não devem ser embutidas nas páginas.
- Entradas do navegador devem ficar em `scripts/entries/`.
- CSS compartilhado deve ser dividido em `styles/shared/`, CSS por componente em `styles/components/`, CSS por página em `styles/pages/` e utilitários transversais em `styles/utilities/`.
- Recursos visuais devem ser subdivididos por tipo e finalidade, por exemplo `assets/images/brand/` e `assets/images/pages/<page>/`.
- Ferramentas devem ser agrupadas por finalidade em `tools/<purpose>/`, sem serem carregadas pelo site em produção.

### 9.2 CSS compartilhado

`styles/main.css` é somente o ponto de entrada/importação. Não deve concentrar toda a implementação visual. Tokens, reset, base, tipografia, layout e estilos dos componentes precisam permanecer em arquivos separados. Cada página importa o CSS compartilhado e somente o seu próprio arquivo em `styles/pages/`.

### 9.3 Componentes compartilhados

Elementos repetidos, como cabeçalho, navegação e rodapé, devem ter uma implementação canônica em `components/`. Páginas devem consumir os componentes e não manter cópias independentes que possam divergir. Se um componente for implementado com JavaScript, deve ser registrado em um entry point claro e manter acessibilidade e comportamento previsível.

### 9.4 Diretórios e arquivos na raiz

A raiz deve conter apenas arquivos de entrada da plataforma, documentação central e configuração global justificada. Não colocar páginas secundárias, estilos, imagens, módulos ou ferramentas soltos na raiz.

O `index.html` na raiz pode existir como bootstrap exigido pelo GitHub Pages. Ele não é uma segunda implementação da página inicial. A página “Saiba mais” deve existir somente em seu diretório canônico dentro de `pages/`.

### 9.5 Critério de conclusão

Uma estrutura só pode ser considerada modular depois que:
1. cada página, componente, módulo, estilo e ferramenta possui localização canônica;
2. as dependências entre as camadas estão documentadas;
3. referências locais funcionam a partir dos diretórios reais;
4. não há cópias de páginas ou componentes compartilhados;
5. há validação estrutural reproduzível.

Antes de adicionar arquivos, verificar se já existe uma pasta responsável por aquela finalidade. Não criar outra pasta paralela para a mesma responsabilidade.


---

## 10. RUF-015 — Auditoria integral por branch e por snapshot

Toda branch nova, atualização de branch e Pull Request destinada à `main` deve receber auditoria do site inteiro no snapshot exato que está sendo avaliado. A auditoria não fica restrita aos arquivos modificados no diff.

### 10.1 Gatilhos

O workflow `.github/workflows/site-audit.yml` deve executar em:
- criação de branch (`create`, ignorando tags);
- cada push em qualquer branch (`push`);
- abertura, reabertura, sincronização e preparação para revisão de PR para `main`;
- execução manual (`workflow_dispatch`).

Esta branch foi criada antes de o workflow existir; por isso, o evento de criação original não pode ser reexecutado retroativamente. O primeiro push com o workflow no snapshot foi o gatilho inicial de auditoria desta branch. Depois da integração desta configuração à `main`, novas criações de branch passam a ser avaliadas pelo evento `create`; cada push continua sendo coberto por `push`.

### 10.2 Escopo integral

Cada execução deve verificar, conforme a natureza do site:
- estrutura canônica e arquivos obrigatórios;
- páginas, navegação, rotas, anchors e links;
- imports de CSS e JavaScript e referências de mídia;
- assets órfãos, budgets e caminhos fora da raiz;
- componentes compartilhados e regras de dependência;
- semântica HTML, idioma, títulos, landmarks, alt, IDs e links de salto;
- consistência dos entry points, tokens e CSS;
- testes estruturais e do próprio validador;
- especificações e documentação afetadas.

Alteração em um componente compartilhado deve ser avaliada contra todas as páginas consumidoras.

### 10.3 Snapshot e rastreabilidade

Toda execução registra evento, ref, branch e SHA. Resultados aprovados em outro SHA não aprovam a revisão atual. A auditoria de PR deve avaliar o snapshot candidato à integração disponibilizado pelo evento e a branch deve ser reavaliada sempre que seu HEAD mudar.

### 10.4 Estados de resultado

Usar `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `UNKNOWN` e `INCONCLUSIVE`. Uma checagem não executada não pode ser descrita como aprovada. Falhas estruturais obrigatórias devem produzir status de job diferente de zero.

### 10.5 Limites da automação

A auditoria estática não comprova inspeção visual, navegação manual, teclado em browser real, leitor de tela, contraste em todos os estados, compatibilidade entre navegadores ou deploy público. Essas verificações devem ser registradas em gate separado e nunca inferidas de um workflow estático aprovado.

### 10.6 Relatórios

Cada execução mantém seu relatório no Job Summary e como artifact associado ao SHA. Relatórios gerados automaticamente não devem ser commitados no branch, evitando ruído e loops de CI. Relatórios de baseline e auditorias manuais consolidadas permanecem em `docs/audits/`.

### 10.7 Critério de conclusão

Uma branch só pode ser descrita como auditada quando a execução para seu SHA for observada e o resultado, as falhas, os avisos e as verificações não executadas forem registrados. A mera existência do YAML do workflow não comprova que ele executou.

**Regra operacional:** auditar a revisão atual do site inteiro; comparar diffs para priorizar o impacto, nunca para reduzir o escopo da auditoria.
