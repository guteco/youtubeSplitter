# YouTube Music Video Splitter

## Descrição

Este projeto contém um script Python para baixar vídeos do YouTube contendo compilações musicais longas (exemplos: 1 hora com várias faixas) e dividir automaticamente o áudio em faixas individuais, baseando-se em timestamps fornecidos.

## Funcionalidades

- Download de áudio usando `yt-dlp` na melhor qualidade
- Processamento de timestamps em múltiplos formatos (`mm:ss`, `hh:mm:ss`)
- Conversão precisa de áudio e divisão usando `pydub` e `ffmpeg`
- Suporte a metadata básica (artista, álbum, título, número da faixa)
- Ignore linhas e timestamps mal formatados com avisos no terminal
- Organização dos áudios divididos em pasta com nome do álbum/vídeo
- Remoção automática de arquivos temporários

## Requisitos

- Python 3.7+
- [FFmpeg](https://ffmpeg.org/download.html) instalado e acessível no PATH ou na pasta do projeto
- Bibliotecas Python: `yt-dlp`, `pydub`

## Instalação

1. Clone ou baixe este repositório
2. Instale as dependências

```bash
pip install yt-dlp pydub
```
3. Certifique que o FFmpeg está instalado

## Como Usar

Rode o script:

```bash
python youtube_music_splitter.py
```

Cole a URL do vídeo do YouTube quando solicitado.

Cole lista de timestamps no formato:

```
0:00 - Primeira Música
3:45 - Segunda Música
01:23:10 - Última Música
```

Digite Enter duas vezes para concluir a lista.

O script baixará e dividirá o áudio automático.

## Exemplo de Timestamps

```text
00:00 - Cheia de Manias
02:03 - Te Quero Comigo
...
01:00:12 - Corpo Lúcido
01:01:41 - Bem no Íntimo
```

## Considerações Legais

Use este script somente para conteúdos que você tem direito de baixar.
Respeite direitos autorais.

## Contribuições

Recomendações e pull requests são bem-vindas!

## Autor

Augusto (Guteco) - Técnico em TI - UFRN

---
Automatizando o que é chato para focar no que é divertido! 🤖🎵
