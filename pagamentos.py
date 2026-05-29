class pagamentos:

    def registrar_pagamento():
        cliente = input("cliente: ")
        valor = input("valor: ")
        forma = input("forma de pagamento: ")

        pagamento = {
            "cliente": cliente,
            "valor": valor,
            "forma": forma
        }

        pagamentos.lista.append(pagamento)


    def listar_pagamentos():
        print("\n--- PAGAMENTOS ---")
        for p in pagamentos.lista:
            print(p)


pagamentos.lista = []


def menu():
    while True:
        print("1 - cadastrar cliente")
        print("2 - listar clientes")
        print("3 - registrar serviço")
        print("4 - listar serviços")
        print("5 - registrar pagamento")
        print("6 - listar pagamentos")
        print("0 - sair")

        op = input("opção: ")

        if op == "1":
            clientes.cadastra_clientes()

        elif op == "2":
            clientes.lista_clientes()

        elif op == "3":
            servicos.registra_servico()

        elif op == "4":
            servicos.lista_servicos()

        elif op == "5":
            pagamentos.registrar_pagamento()

        elif op == "6":
            pagamentos.listar_pagamentos()

        elif op == "0":
            break

        else:
            print("opção inválida")

menu()