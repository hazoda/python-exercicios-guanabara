"""
Exercício 03 — Média de duas notas

Enunciado: Desenvolva um programa que leia as duas notas de um aluno,
calcule e mostre sua média.
"""

n1 = int(input('Digite a primeira nota para N1:'))
n2 = int(input('Digite a segunda nota para N2:'))
media = (n1 + n2) / 2
print('A média do aluno é {}'.format(media))
