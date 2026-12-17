# Sala Harmônica — site institucional

Primeira versão estática e responsiva do site institucional. O objetivo é apresentar o estúdio como espaço de produção musical ampla, com serviços de criação, composição, arranjo, produção, gravação, edição, mixagem, finalização, trilhas e consultoria.

## Executar localmente

Abra `index.html` no navegador ou sirva a pasta raiz com qualquer servidor HTTP estático. Não há etapa de build nem dependências de terceiros.

## Estrutura

- `index.html`, `styles.css`, `script.js`: página, estilos e menu móvel.
- `assets/`: imagens e derivados usados pelo site; cópias HEIC de origem não ficam neste repositório.
- A documentação de projeto e o inventário de mídia ficam no Vault, em `code/projects-docs/sala-harmonica-site/`.

## Estado

Em desenvolvimento. A página inicial, galeria separada e página de produções estão implementadas. O contato usa o WhatsApp informado. As imagens HEIC originais permanecem preservadas; a galeria usa derivados JPEG corrigidos em 4032 × 3024 px. A página de produções apresenta links de saída com capas locais estilizadas, sem embeds que falham em prévias sem origem HTTP. Revisar a apresentação em dispositivos antes de publicar.
