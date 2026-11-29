
import yt_dlp
import os

link = input("Cole o link do YouTube: ")
diretorio = input("Informe o diretório de destino: ")

if not link or not diretorio:
    print("Link ou diretório inválido!")

elif not os.path.isdir(diretorio):
    print("O diretório informado não existe!")

else:
    opcoes = {
        'outtmpl': os.path.join(diretorio, '%(title)s.%(ext)s'),
        'noplaylist': True,
        'format': 'best[ext=mp4]',
        'format': 'bestaudio'
    }

    try:
        with yt_dlp.YoutubeDL(opcoes) as ydl:
            ydl.download([link])

        print("Download concluído com sucesso!")

    except Exception as erro:
        print(f"Não foi possível realizar o download: {erro}")
