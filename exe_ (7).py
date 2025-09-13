#Faça um programa que leia um nome de usuário e a sua senha e não aceite a senha igual ao nome do usuário, mostrando uma mensagem de erro e voltando a pedir as informações.
print('-=' * 15)
print('Fazer login')
print('-=' * 15)
while True:
    nome = str(input('Nome: ')).upper().strip()
    senha = str(input('Senha: ')).upper().strip()
    print('-=' * 15)
    if senha == nome:
        print('Digite a senha diferente do nome.')
        print('-=' * 15)
    else:
        break
print('Logado!')
print('-=' * 15)