'''
Exercício 14 - Conversor de Temperaturas

Enunciado: Escreva um programa que converta uma temperatura digitada em °C e converta para °F

'''

celsius = float(input('Digite a temperatura em °C:'))
fahrenheit = (celsius * 9/5) + 32
print(f'A temperatura de {celsius:.2f}°C corresponde a {fahrenheit:.2f}°F.')