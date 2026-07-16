"""

Exercício 10 — Conversor de moedas

Enunciado: Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar.
"""


real = float(input('Quantos reais você tem na carteira? R$: '))
dolar = real / 5.09
euro = real / 5.84
libra = real / 6.89
print(f'Com R${real:.2f} reais você pode comprar US${dolar:.2f} dólares, €{euro:.2f} euros, e £{libra:.2f} libras esterlinas.')