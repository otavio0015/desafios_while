# Faça um programa, utilizando while e listas, que permita o usuário realizar o cadastro de um número indeterminado de pessoas enquanto quiser e os mostre na tela ao finalizar.
cadastro = []
rodada = 0
print('-=' * 25)
print('Cadastro de pessoas')
while True:
    rodada += 1
    print('-=' * 25)
    nomes = input(f'Digite o {rodada}º nome ou [ 0 ] para sair: ').upper().strip()
    if nomes == '0':
        break
    cadastro.append({nomes})
print('-=' * 25)
print(cadastro)
