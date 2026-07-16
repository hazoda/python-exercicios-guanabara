"""

Exercício 11 — Calculadora de tinta

Enunciado: Crie um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessária para pintá-la, sabendo que cada litro de
tinta pinta uma área de 2 metros quadrados.
"""


l = float(input('Digite a largura da parede:'))
a = float(input('Digite a altura da parede: '))
area = l * a
print(f'A área da parede é {area:.2f}m² e a quantidade de tinta necessária para pintar a parede é {area/2:.2f} litros.')