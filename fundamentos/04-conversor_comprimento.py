"""
Exercício 04 — Conversor de unidades de comprimento

Enunciado: Escreva um programa que leia um valor em metros e o exiba
convertido em centímetros e milímetros.
"""

n = int(input('Digite um valor em metros:'))
print('O valor digitado em metros é {}m'.format(n))
print('O valor convertido em centímetros é {}cm'.format(n * 100))
print('O valor convertido em milímetros é {}mm'.format(n * 1000))
