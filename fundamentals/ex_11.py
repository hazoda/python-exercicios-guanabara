'''
Exercício 11 — Calculadora de tinta

Enunciado: Crie um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessária para pintá-la, sabendo que cada litro de
tinta pinta uma área de 2 metros quadrados.

'''



'''
largura = float(input('Digite a largura da parede: '))
altura = float(input('Digite a altura da parede: '))
area = largura * altura
print(f'A área da parede é {area:.2f}m² e a quantidade de tinta necessária para pintar a parede é {area/2:.2f} litros.')

'''





'''

largura = float, str(input('Digite a largura da parede: '))
if (largura, str or largura <= 0):
    print('Digite apenas valores reais para a largura. ')
    

altura = float, str(input('Digite a altura da parede: '))
if (altura, str or altura <= 0):
    print('Digite apenas valores reais para a altura. ')
    
area = largura * altura

print(f'A área da parede é {area:.2f}m² e a quantidade de tinta necessária para pintar a parede é {area/2:.2f} litros.')

'''





largura = float, str(input('Digite a largura da parede: '))
altura = float, str(input('Digite a altura da parede: '))
if (largura, str or largura <= 0) and (altura, str or altura <= 0):
    print('Digite apenas valores reais para a largura e altura. ')

quantidade_tinta = (largura * altura) / 2

print(f'A área da parede é {largura * altura:.2f}m² e a quantidade de tinta necessária para pintar a parede é {quantidade_tinta:.2f} litros.')


while True:
    try:
        largura = float(input('Digite a largura da parede: '))

        if largura <= 0:
            print('Valor inválido! Digite um número maior que zero. ')
            continue

        break

    except ValueError:
        print('Valor inválido! Digite um número real. ')


while True:
    try:
        altura = float(input('Digite a altura da parede: '))

        if altura <= 0:
            print('Valor inválido! Digite um número maior que zero. ')
            continue

        break

    except ValueError:
        print('Valor inválido! Digite um número real. ')


area = largura * altura
tinta = area / 2

print(f'A área da parede é {area:.2f} m². ')
print(f'A quantidade de tinta necessária é {tinta:.2f} litros. ')