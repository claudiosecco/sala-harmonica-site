# Inventário de dependências

O site publicado é estático, sem dependências de pacotes, bibliotecas ou serviços de build.

| Ferramenta | Versão usada | Origem | Uso | Licença | Distribuída/exigida em execução? |
|---|---|---|---|---|---|
| FFmpeg | 9.0.2 (Homebrew) | Homebrew local | Conversão pontual das fotos HEIC para cópias JPEG otimizadas da galeria | GPL-3.0-or-later na compilação local habilitada com `--enable-gpl` | Não; somente os JPEG resultantes acompanham o site |

Os arquivos HEIC originais foram preservados. A compilação FFmpeg não é incluída nem necessária para executar o site; a licença da ferramenta não altera a licença das fotografias de origem nem é redistribuída com o projeto.
