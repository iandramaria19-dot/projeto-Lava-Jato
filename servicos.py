class servicos:

    def registra_servico():
        nome = input("nome do cliente: ")
        tipo = input("tipo de serviço: ")
        valor = input("valor: ")
        data = input("data: ")

        servico = {
            "cliente": nome,
            "tipo": tipo,
            "valor": valor,
            "data": data
        }

        servicos.lista.append(servico)


    def lista_servicos():
        print("\n--- SERVIÇOS ---")
        for s in servicos.lista:
            print(s)


servicos.lista = []