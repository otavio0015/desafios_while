#  Faça um programa que leia 5 números e informe o maior número
lista = []
print('Digite 5 numeros pra saber qual é maior')
for num in range(5):
    numeros = int(input('Digite: '))
    lista.append(numeros)
    nome = lista.sort()
print(nome)