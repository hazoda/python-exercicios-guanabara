'''
Exercício 18 - Seno, Cosseno e tangente.

Enunciado: Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.

'''

from math import sin, cos, tan, radians
an = float(input('Digite o ângulo que você deseja: '))
se = sin(radians(an))
co = cos(radians(an))
ta = tan(radians(an))
print(f'O ângulo de {an:.2f} tem o seno de {se:.2f}, o cosseno de {co:.2f} e a tangente de {ta:.2f}')