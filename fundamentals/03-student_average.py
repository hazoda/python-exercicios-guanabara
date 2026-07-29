'''
Exercício 03 — Média de duas notas

Enunciado: Desenvolva um programa que leia as duas notas de um aluno,
calcule e mostre sua média.

'''

n1 = float(input('Digite a primeira nota para N1:'))
n2 = float(input('Digite a segunda nota para N2:'))
media = (n1 + n2) / 2
print(f'A média do aluno é {media:.1f}')
