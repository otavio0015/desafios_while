# Escreva um código que imprima a tabuada de 1 a 10, de forma organizada e clara.
print('-=' * 15)
print('Gerador de tabuada')
print('-=' * 15)

while True:
    valor = int(input('Digite o numero para gerar: '))
    print('-=' * 15)
    op = input('[ + ] Somar\n[ - ] Subtrair\n[ * ] Multiplicar\nDigite a operação: ')
    quant = int(input('Gerar quantas sequencia? '))
    print('-=' * 15)
    for tab in range(quant + 1):
        if op == '+':
            print(f'{valor} + {tab} = {valor + tab}')
        elif op == '-':
            print(f'{valor} - {tab} = {valor - tab}')
        elif op == '*':
            print(f'{valor} x {tab} = {valor * tab}')
        else:
            print('Opção invalida, tente novamente')
            break
    print('-=' * 15)
    novamente = str(input('Novamente [ S ] ou [ N ]: ')).upper()
    print('-=' * 15)
    if novamente == 'N':
        print('FIM')
        break
    elif novamente != 'S':
        print('Opção invalida!')
        print('Reiniciando...')
    print('-=' * 15)



