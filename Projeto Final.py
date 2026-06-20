import os
import yt_dlp
import pywhatkit
from tkinter import messagebox
from tkinter import *
import pygame 

caminhoDoScript = os.path.dirname(os.path.abspath(__file__))
os.chdir(caminhoDoScript)

imagemPath = "Imagem_Notas.png"



ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': 'musica_temporaria.mp3', 
    'noplaylist': True,
    'quiet': True,                      
}



def pesquisar_e_tocar():
    musica = inputMusica.get() 
    artista = inputArtista.get()

    if artista.strip():
        musica_pedida = f"{musica} {artista}"
    else:
        musica_pedida = musica 
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
         ydl.download([f"ytsearch1:{musica_pedida}"])

    pywhatkit.playonyt(musica_pedida)

pygame.mixer.init()

FICHEIRO_MP3 = "musica_temporaria.mp3"

def tocar():
    pygame.mixer.music.load(FICHEIRO_MP3)
    pygame.mixer.music.play()

def pausar():
    pygame.mixer.music.pause()

def continuar():
    pygame.mixer.music.unpause()

def parar():
    pygame.mixer.music.stop()

def JanelaPlayer():
    novaJanela = Toplevel()
    novaJanela.title("Player de música")
    novaJanela.geometry("750x300")

    frame_botoes = Frame(novaJanela)
    frame_botoes.pack()

    Button(frame_botoes, text="Play", command=tocar, width=5).grid(row=0, column=0, padx=5)
    Button(frame_botoes, text="Pause", command=pausar, width=6).grid(row=0, column=1, padx=5)
    Button(frame_botoes, text="Voltar", command=continuar, width=6).grid(row=0, column=2, padx=5)
    Button(frame_botoes, text="Stop", command=parar, width=5).grid(row=0, column=3, padx=5)

janela = Tk()
janela.title("Seletor de música")
janela.geometry("750x300")

branco = '#ffffff'
preto = "#37416b"

img = PhotoImage(file=imagemPath)

fundo = Label(janela, image=img)
fundo.image = img
fundo.place(x=0, y=0, relwidth=1, relheight=1)

labelAgenda = Label(janela, text='Seletor de música', font='Play 20 bold', bg=preto, fg=branco, anchor='c', padx=10)
labelAgenda.pack(pady=10, padx=1)

labelMusica = Label(janela, text='Escreva a música: ', font='Play', anchor='w', bg=preto, fg=branco)
labelMusica.place(width=300, height=35, x=10, y=70)

inputMusica = Entry(janela, font='Play 10')
inputMusica.place(width=250, height=35, x=190, y=70)

labelArtista = Label(janela, text='Artista: ', font='Play', anchor='w', bg=preto, fg=branco)
labelArtista.place(width=300, height=35, x=10, y=110)

inputArtista = Entry(janela, font='Play 10')
inputArtista.place(width=250, height=35, x=190, y=110)

botaoTocar = Button(janela, text='Tocar música', command=pesquisar_e_tocar)
botaoTocar.place(width=120, height=30, x=190, y=150)

botaoMusica = Button(janela, text='Player música', command=JanelaPlayer)
botaoMusica.place(width=120, height=30, x=190, y=200)

janela.mainloop()