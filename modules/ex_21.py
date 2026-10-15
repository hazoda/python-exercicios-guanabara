'''
Exercício 21 - Reproduza arquivo MP3.

Enunciado: Faça um programa em Python que abra e reproduza o áudio de um arquivo MP3.

'''

###

'''
Aqui aconteceram diversos problemas, primeiro que o pygame não roda na versão 3.14 do python, tive que instalar a versão 3.13, selecionar o interpretador e mesmo assim ainda não
estava dando certo o comando que o Guanabara ensinou:

import pygame
pygame.init()
pygame.mixer.music.load('musica.mp3')
pygame.mixer.music.play()
pygame.event.wait()


o Pygame depende de algumas coisas do sistema (áudio, versão do Python, versão do SDL, forma como o programa é executado etc.). Nesse caso, alguma diferença fez o 
pygame.event.wait() não segurar a execução do jeito esperado. Então tive que pedir ajuda ao ChatGPT e somente usando outros comandos mais à frente é que foi possível rodar o 
programa.

'''

###

import pygame
import time

pygame.init()

print(pygame.mixer.get_init())

pygame.mixer.music.load(r'C:\Users\hazod\projetos\python-exercicios-guanabara\modulos\musica.mp3')

pygame.mixer.music.set_volume(1.0)

pygame.mixer.music.play()

print("Tocando...")

while pygame.mixer.music.get_busy():
    time.sleep(1)

print("Terminou")

