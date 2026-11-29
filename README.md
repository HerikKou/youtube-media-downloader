# YouTube Media Downloader

Aplicativo de linha de comando simples, escrito em Python, para baixar vídeos do YouTube usando o [yt-dlp](https://github.com/yt-dlp/yt-dlp).

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![yt-dlp](https://img.shields.io/badge/powered%20by-yt--dlp-red)
![License](https://img.shields.io/badge/license-MIT-green)

## Sumário

- [Funcionalidades](#funcionalidades)
- [Requisitos](#requisitos)
- [Instalação](#instalação)
- [Como usar](#como-usar)
- [Solução de problemas](#solução-de-problemas)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Roadmap](#roadmap)
- [Objetivos de aprendizado](#objetivos-de-aprendizado)
- [Aviso legal](#aviso-legal)

## Funcionalidades

- Baixa um único vídeo a partir da URL do YouTube.
- Permite escolher o diretório de destino.
- Valida a URL e o caminho do diretório antes de baixar.
- Ignora parâmetros de playlist quando apenas um vídeo é solicitado.
- Trata erros de download com mensagens claras no terminal.

## Requisitos

- Python 3.10+
- [yt-dlp](https://pypi.org/project/yt-dlp/)
- *(Opcional)* [FFmpeg](https://ffmpeg.org/download.html): necessário para juntar streams separados de áudio e vídeo e para converter formatos.

## Instalação

```bash
git clone https://github.com/HerikKou/youtube-media-downloader.git
cd youtube-media-downloader
python -m pip install yt-dlp
```

> Dica: use um ambiente virtual (`python -m venv .venv`) para isolar as dependências.

## Como usar

```bash
python main.py
```

A aplicação solicitará:

1. A URL do vídeo do YouTube.
2. O diretório de destino.

### Exemplo

```text
Digite a URL do vídeo do YouTube: https://www.youtube.com/watch?v=XXXXXXXXXXX
Digite o diretório de destino: C:\Users\user\Downloads
Baixando...
Download concluído com sucesso!
```

## Solução de problemas

| Problema | Solução |
|---|---|
| `yt-dlp` não encontrado | Execute `python -m pip install yt-dlp` |
| Erro ao juntar ou converter | Instale o FFmpeg e confirme que está no `PATH` |
| Download parou de funcionar | Atualize o yt-dlp: `python -m pip install -U yt-dlp` |
| Diretório inválido | Verifique se o caminho existe e se você tem permissão de escrita |

## Estrutura do projeto

```text
youtube-media-downloader/
├── youtubeMedia.py
└── README.md
```

## Roadmap

- [ ] Download somente de áudio (MP3)
- [ ] Escolha de qualidade/formato do vídeo
- [ ] Download de playlist como opção explícita
- [ ] Argumentos de linha de comando (`argparse`) além dos prompts interativos
- [ ] `requirements.txt` e testes automatizados

## Objetivos de aprendizado

Este projeto foi desenvolvido para praticar:

- Validação de entradas
- Estruturas condicionais
- Uso de bibliotecas externas
- Manipulação de arquivos e diretórios
- Tratamento de exceções
- Desenvolvimento de aplicações de linha de comando

## Aviso legal

Este projeto tem fins exclusivamente educacionais. Os usuários são responsáveis por respeitar as leis de direitos autorais e os Termos de Serviço do YouTube.

---

Desenvolvido por **Herik Kato** · [GitHub](https://github.com/HerikKou)
