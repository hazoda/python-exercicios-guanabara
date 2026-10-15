'''
Exercício 04 — Dissecando uma variável

Crie um programa que leia algo pelo teclado e mostre na tela o seu tipo primitivo e todas as informações possíveis sobre ele.

'''

algo = input('Digite algo: ')
print(f'O tipo primitivo desse valor é {type(algo)}.')
print(f'É alfabético? {algo.isalpha()}')
print(f'É numérico? {algo.isnumeric()}')
print(f'É espaço? {algo.isspace()}')
print(f'É maiúsculo? {algo.isupper()}')
print(f'É minúsculo? {algo.islower()}')
print(f'É alfanumérico? {algo.isalnum()}')
print(f'É decimal? {algo.isdecimal()}')