# Faça um programa, utilizando while, que mostre na tela de 0 até N, em que N é o limite inserido pelo usuário.
n = int(input('Digite o limite: '))
numero = 0
while  numero < n:
    print((numero + 1), end=' ')
    numero += 1
