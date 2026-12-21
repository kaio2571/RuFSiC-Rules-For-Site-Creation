# tools/

Ferramentas de desenvolvimento, manutenção e validação. Nunca são carregadas no runtime do site.

- `validation/`: auditor estático de todo o site e verificação dos caminhos locais.
- `media/`: otimização e inspeção de imagens, vídeo e áudio.
- `build/`: tarefas de preparação e empacotamento, quando houver necessidade real.

O auditor pode ser executado localmente e no GitHub Actions. Seu resultado estático não é prova de validação visual ou publicação.
