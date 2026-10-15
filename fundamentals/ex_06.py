'''
Exercício 06 — Dobro, triplo e raiz quadrada

Enunciado: Crie um programa que leia um número e mostre o seu dobro,
triplo e raiz quadrada.
Obs: atenção à ordem de precedência dos operadores.

'''

n = int(input('Digite um número:'))
d = n * 2
t = n * 3
raiz = n ** (1/2)
print(f'O dobro de {n} é {d}, o triplo é {t} e a raiz quadrada é {raiz:.2f}.')

###

'''
n = int(input('Digite um número:'))
d = n * 2
t = n * 3
raiz = n ** (1/2)
print('O dobro de {} vale {}'.format(n, d))
print('O triplo de {} vale {}'.format(n, t))
print('A raiz quadrada de {} vale {:.2f}'.format(n, raiz))

'''


###Fiz uma versão com f-string, que é mais moderna e legível.###