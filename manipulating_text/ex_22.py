'''

Exercício 22 — Analisador de Texto
1. Crie um programa que leia o nome completo de uma pessoa e mostre:
   - O nome com todas as letras maiúsculas
   - O nome com todas as letras minúsculas
   - Quantas letras ao todo (sem considerar espaços)
   - Quantas letras tem o primeiro nome

'''



#Forma 1
'''
nome = str(input('Digite seu nome completo: ')).strip()
print('Analisando seu nome...')
print(f'Seu nome em maiúsculas é {nome.upper()}')
print(f'Seu nome em minúsculas é {nome.lower()}')
print(f'Seu nome tem ao todo {len(nome) - nome.count(" ")} letras')
print(f'Seu primeiro nome é {nome.split()[0]} e ele tem {len(nome.split()[0])} letras')


'''

#Forma 2
nome = str(input('Digite seu nome completo: '))

print('Nome em maiúsculas:', nome.upper())
print('Nome em minúsculas:', nome.lower())

print('Quantidade de letras:', len(nome.replace(' ', '')))

primeiro_nome = nome.split()[0]
print('Quantidade de letras do primeiro nome:', len(primeiro_nome))


# A que gostei mais foi a segunda que é mais simples e direta.