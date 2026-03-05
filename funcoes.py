def cadastro_usuario ():
    nome = input("Digite seu nome completo: \n")
    cpf = input("Digite seu CPF: \n")
    data_nascimento = input("Digite sua data de nascimento DD/MM/AAAA: \n")

    if len(cpf) != 11:
        print("CPF INVÁLIDO!! TENTE NOVAMENTE!")
        return 'cpf-invalido'
    else:
        conta = {
        "nome": nome,
        "cpf": cpf,
        "data_nascimento": data_nascimento,
        "saldo":0,
        "historico":[]
        }
    return conta

def menu_opcoes():

    print("=== Menu de opções:")
    print("[1] DEPOSITAR")
    print("[2] SACAR")
    print("[3] VERIFICAR SALDO")
    print("[4] VERIFICAR EXTRATO")
    print("[5] SAIR")

def depositar(conta):
    valor = input("Digite o valor que deseja depositar$:")

    if not valor.isdigit():
        print("VALOR INVÁLIDO! Digite um número inteiro")
        return
       
    valor_int =int(valor)

    if valor_int <=0:
        print("Valor do deposito incorreto! Digite um valor maior que 0 !")
        return
    
    conta["saldo"]  += valor_int
    conta["historico"].append(f"Deposito R${valor_int}")
    print("Deposito realizado com sucesso!")

def verificar_saldo(conta):
    print(f"saldo atual R$:{conta["saldo"]}")

def sacar(conta):   

    valor = input("Digite o valor do saque:")

    if not valor.isdigit():
        print("Valor Inválido! Digite apenas números inteiros")
        return
    
    valor_int = int(valor)
    if valor_int <= 0 or valor_int > conta ["saldo"]:
        print("Digite um valor válido!")
        return
    
    conta["saldo"] -= valor_int
    conta["historico"].append(f"Saque R${valor_int}")
    print(f"Saque  de R${valor_int} realizado com sucesso")

def mostra_extrato(conta):
    if len(conta ["historico"]):
        print("Nenhuma movimentação registrada!")
    else:
        for registro in conta["historico"]:

            print(registro)
        