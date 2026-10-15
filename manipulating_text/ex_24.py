'''
Exercício 24 — Verificando o nome da cidade

Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome "SANTO".

'''


cidade = input('Digite o nome de uma cidade: ').strip().upper()
print('A cidade começa com "SANTO":', cidade.startswith('SANTO'))