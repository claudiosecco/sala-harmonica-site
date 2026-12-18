# Sala Harmônica — site institucional

Primeira versão estática e responsiva do site institucional. O objetivo é apresentar o estúdio como espaço de produção musical ampla, com serviços de criação, composição, arranjo, produção, gravação, edição, mixagem, finalização, trilhas e consultoria.

## Executar localmente

Abra `index.html` no navegador ou sirva a pasta raiz com qualquer servidor HTTP estático. Não há etapa de build nem dependências de terceiros.

## Estrutura

- `index.html`, `styles.css`, `script.js`: página, estilos e menu móvel.
- `assets/`: imagens e derivados usados pelo site; cópias HEIC de origem não ficam neste repositório.

## Estado

Publicado em `https://salaharmonica.com.br`, com HTTPS enforced. Os hostnames antigos `.com` redirecionam com status 301, preservando caminhos e parâmetros da URL. A página inicial usa `assets/LandingPage-clean.png` como imagem principal, sem indicador de slides porque não há carrossel. A galeria separada e a página de produções estão implementadas. O contato oferece WhatsApp e o e-mail `claudio@salaharmonica.com.br`. As imagens HEIC originais permanecem preservadas fora do repositório; a galeria usa derivados JPEG corrigidos em 4032 × 3024 px. A página de produções apresenta oito trabalhos com players de SoundCloud, YouTube, Instagram e YouTube Music, carregados sob demanda, e mantém links diretos como alternativas.
