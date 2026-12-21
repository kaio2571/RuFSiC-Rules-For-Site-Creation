# Especificação de desempenho

## 1. Princípios

- Manter a página leve e funcional sem JavaScript desnecessário.
- Otimizar imagens e servir dimensões próximas ao uso real.
- Não carregar áudio/vídeo automaticamente.
- Evitar dependências e fontes externas sem benefício demonstrado.
- Carregar recursos de página quando necessários, não globalmente sem razão.

## 2. Targets iniciais

| Recurso | Alvo |
|---|---|
| Logo rasterizada | até 100 KB otimizada |
| Imagem comum | até 250 KB |
| Hero/foto grande | até 500 KB |
| CSS total | preferencialmente até 60 KB minificado/comprimido |
| JavaScript inicial | preferencialmente até 30 KB antes de compressão |
| Fontes locais | somente pesos/alfabetos necessários |

Os targets são objetivos de engenharia, não medições atuais. Exceções devem registrar motivo.

## 3. Verificação

- Medir peso transferido, não apenas tamanho local.
- Verificar cache headers, compressão e formatos no host real.
- Usar Lighthouse ou ferramenta equivalente para diagnóstico, não como única prova.
- Medir LCP, CLS e INP em dispositivo/ambiente representativo quando a publicação tiver conteúdo suficiente.
- Testar sem JavaScript quando a funcionalidade principal permitir.
- Registrar browser, viewport, rede, dispositivo e snapshot ao comparar resultados.

## 4. Estado atual

O site atual tem duas páginas pequenas, CSS modular e módulos JavaScript mínimos. Não há benchmark de browser ou Core Web Vitals confirmado no baseline. O arquivo PNG de marca enviado à pasta de assets estava acima do alvo e achatado com quadriculado; a correção deve usar versão otimizada com transparência real.
