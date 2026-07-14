"""
Exercício 01 — Sucessor e antecessor

Enunciado: Faça um programa que leia um número inteiro e mostre na tela
o seu sucessor e o seu antecessor.
"""

num = int(input('Digite um valor:'))
s = num + 1
a = num - 1
print('O número digitado foi {} e o seu sucessor é {}'.format(num, s))
print('O número digitado foi {} e o seu antecessor é {}'.format(num, a))
