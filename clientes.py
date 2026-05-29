class clientes:

    def __init__(self, nome, telefone, veiculo, placa):
        self.nome = nome
        self.telefone = telefone
        self.veiculo = veiculo
        self.placa = placa


    def cadastra_clientes():
        nome = input("nome do cliente: ")
        telefone = input("numero do telefone: ")
        veiculo = input("nome do veiculo: ")
        placa = input("numero da placa: ")

        cliente = {
            "nome": nome,
            "telefone": telefone,
            "veiculo": veiculo,
            "placa": placa
        }

        clientes.lista.append(cliente)


    def lista_clientes():
        print("\n--- LISTA DE CLIENTES ---")
        for c in clientes.lista:
            print(c)


clientes.lista = []