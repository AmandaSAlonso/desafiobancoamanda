def main():
    saldo = 0.0
    extrato = []
    limite_saque = 500
    numero_saques = 0
    saque_maximo = 2


    while True:
        print("\n=== Banco Digital ===")
        print("1. Saque")
        print("2. Depósito")
        print("3. Extrato")
        print("4. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            valor = float(input("Valor do saque: R$ "))

            
   

            if valor > limite_saque:
                print("Valor do saque excede o limite permitido de R$ 500.")
           
            
            elif numero_saques > saque_maximo:
                print("Número máximo de saques excedido. Limite é de 3 saques por dia.")

            elif valor > 0 and valor <= saldo:
                saldo -= valor
                extrato.append(f"Saque: -R$ {valor:.2f}")
                numero_saques += 1
                print("Saque realizado com sucesso.")
                
            else:
                print("Saldo insuficiente ou valor inválido.")




        elif opcao == "2":
            valor = float(input("Valor do depósito: R$ "))
            if valor > 0:
                saldo += valor
                extrato.append(f"Depósito: +R$ {valor:.2f}")
                print("Depósito realizado com sucesso.")
            else:
                print("Valor inválido.")




        elif opcao == "3":
            print("\n=== Extrato ===")
            if extrato:
                for item in extrato:
                    print(item)
            else:
                print("Nenhuma movimentação.")
            print(f"Saldo atual: R$ {saldo:.2f}")
        elif opcao == "4":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()