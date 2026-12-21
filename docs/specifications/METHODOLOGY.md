# Método de especificação e auditoria do RuFSiC

## 1. Princípio de independência

O RuFSiC e o IA Roadmap são projetos separados. Este projeto não importa a arquitetura interna, agentes, skills, nomenclatura normativa, estrutura de repositório ou implementação do IA Roadmap.

Foi feita uma consulta inspiracional ao repositório [IARoadMap-for-Projects](https://github.com/kaio2571/IARoadMap-for-Projects), principalmente aos temas:
- baseline e inspeção da revisão real;
- rastreabilidade de requisito, comportamento, teste e evidência;
- auditoria antes de implementação;
- validação proporcional ao risco;
- estados que distinguem PASS, FAIL, BLOCKED, NOT_RUN e INCONCLUSIVE;
- revisão de frontend, acessibilidade e ciclo de mudança.

Esses princípios foram reescritos para a realidade de um site estático pequeno, sem reproduzir a arquitetura de agentes ou o sistema de governança do outro repositório.

## 2. Ciclo adaptado ao RuFSiC

1. **Auditar:** conferir a árvore, páginas, estilos, scripts, componentes, assets, docs, configuração, histórico e riscos.
2. **Especificar:** declarar responsabilidades, critérios observáveis e o que ainda não existe.
3. **Planejar verificações:** definir os testes antes do patch e priorizar regressões reproduzíveis.
4. **Implementar:** alterar apenas o que estiver ligado a requisito, segurança, compatibilidade ou validação necessária.
5. **Integrar:** conferir os fluxos entre páginas, componentes, rotas e recursos.
6. **CI:** testar o SHA atual, não reutilizar checks de outra revisão.
7. **Revisar/mergear:** revisar o diff, pendências e autorização antes da integração.

## 3. Modelo de evidência

Cada conclusão deve indicar a fonte observada: árvore, arquivo e SHA, teste, log, browser, ou URL publicada. Leitura estática não é teste de execução; teste estrutural não é inspeção visual; workflow configurado não é workflow executado; endereço presumível não comprova deploy.

## 4. Proporcionalidade

Uma alteração de texto não precisa de teste E2E. Uma mudança no roteamento exige verificar todos os destinos. Uma mudança no header compartilhado exige conferir todas as páginas. Uma mudança de mídia exige verificar dimensões, transparência, licença e uso. O esforço cresce com o risco e a área de impacto.
