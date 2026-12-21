# Especificação de assets e mídia

## 1. Estrutura canônica

- `assets/images/brand/`: logos e imagens institucionais.
- `assets/images/pages/<slug>/`: imagens exclusivas de uma página.
- `assets/videos/brand/` e `assets/videos/pages/<slug>/`: vídeo institucional e por página.
- `assets/audio/music/`, `sound-effects/`, `voice/`: trilhas, efeitos e narração.
- `assets/icons/ui/`: ícones genéricos de interface.
- `assets/fonts/local/`: fontes locais licenciadas.

## 2. Nomeação

Usar nomes minúsculos, descritivos, estáveis e separados por hífens. Não usar nomes de exportação como `Untitled.png`, `image-final2.png` ou `new-logo.png`. O nome deve refletir função e variante.

## 3. Formatos

- Logos: SVG quando realmente vetorial; PNG/WebP quando raster, preservando transparência necessária.
- Fotografias: WebP/AVIF quando a compatibilidade definida permitir; manter fallback quando necessário.
- Vídeos: MP4 H.264 como baseline; WebM quando oferecer vantagem comprovada.
- Áudio: formatos comprimidos adequados à web, com fallback conforme o público-alvo.
- Fontes: WOFF2 preferencialmente, respeitando licença e subset.

## 4. Orçamento de mídia

Alvos iniciais, ajustáveis conforme conteúdo:
- imagem comum de página: até 250 KB;
- logo rasterizada otimizada: até 100 KB, quando a qualidade permitir;
- imagem hero/fotografia grande: até 500 KB;
- vídeo: carregar sob demanda, nunca como autoplay pesado por padrão;
- áudio: nunca carregar ou tocar automaticamente sem decisão explícita.

Arquivos acima dos alvos devem ser justificados ou otimizados.

## 5. Proveniência e licença

Registrar origem, autor/ferramenta, data, licença/termos e modificações relevantes em README ou manifesto de assets. Não assumir que uma imagem encontrada na web pode ser redistribuída.

## 6. Integridade

Toda referência local deve ser verificada pelo auditor. Arquivos órfãos devem ser removidos ou documentados como futuros assets. Nunca deixar imagens temporárias de geração ou previews no diretório de produção.
