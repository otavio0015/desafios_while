# Faça um programa, utilizando while, que permita o usuário fazer contas de adição enquanto quiser.
from time import sleep
sair = []
efeito = '-=' * 15
print(efeito)
print('digite dois numeros para somar')
print(efeito)
while sair != 'n':
    num1 = int(input('Digite o primeiro numero: '))
    num2 = int(input('Digite o segundo numero: '))
    print('-=' * 15)
    total = num1 + num2
    print(f'A soma de {num1} com {num2} é igual a [ {total} ]')
    print(efeito)
    sair = input(f'Tenta novamente, (s) ou (n): ')
    print(efeito)
print('Encerrando...')
sleep(2)
print('FIM')