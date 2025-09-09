
# Definindo as variáveis iniciais
saldo = 0
limite_saque_diario = 500
numero_saques_hoje = 0
LIMITE_SAQUES = 3
extrato = ""

# Loop principal para o menu de operações
while True:
    menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """
    
    # Recebe a opção do usuário e a converte para minúscula para evitar erros
    opcao = input(menu).lower()
    
    # Opção de depósito
    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        
        # Verifica se o valor é positivo
        if valor > 0:
            saldo += valor
            # Adiciona a operação ao extrato
            extrato += f"Depósito: R$ {valor:.2f}\n"
            print("Depósito realizado com sucesso!")
        else:
            print("Operação falhou! O valor informado é inválido.")
            
    # Opção de saque
    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        
        # Verifica se o número de saques diários foi atingido
        if numero_saques_hoje >= LIMITE_SAQUES:
            print("Operação falhou! Você atingiu o limite de saques diários.")
        # Verifica se o valor do saque excede o limite permitido
        elif valor > limite_saque_diario:
            print(f"Operação falhou! O valor máximo por saque é de R$ {limite_saque_diario:.2f}.")
        # Verifica se há saldo suficiente
        elif valor > saldo:
            print("Operação falhou! Saldo insuficiente.")
        # Verifica se o valor é positivo
        elif valor > 0:
            saldo -= valor
            numero_saques_hoje += 1
            # Adiciona a operação ao extrato
            extrato += f"Saque: R$ {valor:.2f}\n"
            print("Saque realizado com sucesso!")
        else:
            print("Operação falhou! O valor informado é inválido.")
            
    # Opção de extrato
    elif opcao == "e":
        print("\n=============== EXTRATO ===============")
        # Verifica se o extrato está vazio e, se não, exibe todas as operações
        if not extrato:
            print("Não foram realizadas movimentações.")
        else:
            print(extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("=======================================")
        
    # Opção para sair
    elif opcao == "q":
        print("Saindo do sistema. Obrigado por usar nosso banco!")
        break
        
    # Opção inválida
    else:
        print("Opção inválida, por favor selecione novamente a operação desejada.")



  



      
