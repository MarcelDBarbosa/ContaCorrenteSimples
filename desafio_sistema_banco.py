import os

def limpar_tela(): 
    os.system("cls" if os.name == "nt" else "clear")

def transformar_float(valor_str):
    for char in valor_str:             # Substitui vírgula por ponto para permitir a conversão correta
        if char in ",":
            valor_str = valor_str.replace(char, ".")
    try:
        return float(valor_str)        # Tenta converter a string para float
    except ValueError:
        return 0.0                     # Retorna 0.0 se a conversão falhar, indicando um valor inválido

menu = """
--------------- MENU PRICIPAL -------------

[E] Extrato
[D] Depositar
[S] Sacar

[Q] Sair

Digite a opção desejada => """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

limpar_tela()
while True:
    opcao = input(menu)

    if opcao == "d" or opcao == "D":
        limpar_tela()
        entrada = input("Informe o valor do depósito: ")
        valor = transformar_float(entrada) # Transforma a entrada do usuário em um valor float, tratando vírgulas e pontos

        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"

        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "s" or opcao == "S":
        limpar_tela()
        entrada = input("Informe o valor do saque: ")
        valor = transformar_float(entrada) # Transforma a entrada do usuário em um valor float, tratando vírgulas e pontos
        if valor > saldo:
            print(f"Operação falhou! Você não tem saldo suficiente. Seu saldo é de R$ {saldo:.2f}")

        elif valor > limite:
            print("Operação falhou! O valor do saque excede o limite de R$ 500,00.")

        elif numero_saques >= LIMITE_SAQUES:
            print("Operação falhou! Número máximo diário de 3 saques.")

        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1

        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "e" or opcao == "E":
        limpar_tela()
        print("\n================ EXTRATO =================")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("===========================================")

    elif opcao == "q":
        break

    else:
        limpar_tela()
        print("Operação inválida, por favor selecione novamente a operação desejada.")
