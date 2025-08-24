from funcionario import Funcionario

class Cozinheiro(Funcionario):
    def __init__(self, nome, cpf, senha):
        super().__init__(nome, cpf, "Cozinheiro", senha)

    def menu_cozinheiro(self, cardapio):
        while True:
            print("\n===== MENU COZINHEIRO =====")
            print("1 - Adicionar item")
            print("2 - Remover item")
            print("3 - Editar item")
            print("4 - Listar Itens")
            print("5 - Sair")
            opcao = input("Escolha: ")

            if opcao == '1':
                nome = input("Nome do item: ")
                try:
                    preco = float(input("Preço: "))
                    sucesso,mensagem= cardapio.cadastrar_itens(nome, preco)
                    print(mensagem)
                except:
                     print("Preço inválido! Digite um número.")

            elif opcao == '2':
                nome = input("Item a remover: ")
                sucesso,mensagem=cardapio.remover_item(nome)
                print(mensagem)

            elif opcao == '3':
                nome = input("Item a editar: ")
                try:
                    novo_preco = float(input("Novo preço: "))
                    sucesso,messagem=cardapio.editar_item(nome, novo_preco)
                    print(mensagem)
                except:
                     print("Preço inválido! Digite um número.")

            elif opcao == '4':
               cardapio.listar_cardapio()

            elif opcao == '5':
                print("Saindo...")
                break
            else:
                print("Opção inválida! ")
