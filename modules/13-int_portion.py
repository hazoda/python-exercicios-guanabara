'''
Exercício 13 - Porção Inteira.

Enunciado: Crie um programa que leia um número Real qualquer pelo teclado e mostre na tela a sua porção inteira.

'''

from math import trunc
num = float(input('Digite um número: '))
print(f'A porção inteira de {num} é {trunc(num)}')


