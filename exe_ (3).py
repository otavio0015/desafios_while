# Faça um programa, utilizando while e listas, que permita o usuário escrever o nome de cinco pessoas e os mostre na tela.
quant = 0
lista_nome = []
print('Digite o nome de 5 pessoas')
print('-=' * 15)
while quant <= 4:
    quant += 1
    lista_nome.append(str(input(f'{quant}º nome: ')))
print('-=' * 15)
print('FIM')