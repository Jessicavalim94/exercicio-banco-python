from funcoes import *

print("========================================")
print("seja bem vindo ao banco Poupe Mais 💵")
print("======================================== \n \n")


while True:

    conta_usuario = cadastro_usuario()
    if conta_usuario != 'cpf-invalido':
        print("Usuário cadastrado com sucesso! \n")
        
        while True:

             menu_opcoes()
             opcao_escolhida = input("Escolha uma opção:")

             match opcao_escolhida:
                case "1":depositar(conta_usuario)
                case "2":print("Criar função Sacar")
                case "3":print("Criar função de verificar saldo")
                case "4":print("Criar função de verificar extrato")
                case "5":
                        print("Encerrando o sistema!")