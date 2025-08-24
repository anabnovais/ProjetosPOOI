from funcionario import Funcionario
from cliente import Cliente


class Garcom(Funcionario):
    def __init__(self, nome, cpf, senha):
        super().__init__(nome, cpf, "Garçom", senha)

    def menu_garcom(self, mesas, cardapio):
        while True:
            print("\n===== MENU GARÇOM =====")
            print("1 - Ver mesas")
            print("2 - Ocupar mesa")
            print("3 - Fazer pedido")
            print("4 - Fechar conta")
            print("5 - Sair")
            opcao = input("Escolha: ")

            if opcao == '1':
                for m in mesas:
                    m.exibir_status()

            elif opcao == '2':
                num = int(input("Número da mesa: "))
                if mesas[num - 1].ocupada():
                    print("Mesa já ocupada.")
                    continue
                nome = input("Nome do cliente: ")
                cpf = input("CPF do cliente: ")
                cliente = Cliente(nome, cpf, num)
                mesas[num - 1].cliente = cliente
                print(f"Cliente {nome} alocado na mesa {num}.")

            elif opcao == '3':
                num = int(input("Mesa: "))
                mesa = mesas[num - 1]
                if not mesa.ocupada():
                    print("Mesa vazia.")
                    continue
                cardapio.listar_cardapio()
                item = input("Item: ")
                qtd = int(input("Quantidade: "))
                sucesso, msg = mesa.cliente.fazer_pedido(item, cardapio, qtd)
                print(msg)

            elif opcao == '4':
                num = int(input("Mesa: "))
                mesa = mesas[num - 1]
                if mesa.ocupada():
                    print(mesa.cliente.listar())
                    mesa.cliente = None
                    print("Mesa liberada.")
                else:
                    print("Mesa já está vazia.")

            elif opcao == '5':
                print("Saindo do menu garçom...")
                break
            else:
                print("Opção inválida.")