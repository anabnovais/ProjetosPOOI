from Item_pedido import ItemPedido
from mesa import Mesa
from garcom import Garcom
from cozinheiro import Cozinheiro
from funcionario import Funcionario

cardapio = ItemPedido()
mesas = [Mesa(i + 1) for i in range(5)]
funcionarios = {}

while True:
    print("\n====== SISTEMA RESTAURANTE ======")
    print("1 - Cadastrar funcionário")
    print("2 - Login de funcionário")
    print("3 - Listar funcionários")
    print("4 - Sair")
    op = input("DIgite uma opção: ")

    if op == '1':
        Funcionario.cadastrar_funcionario(funcionarios)
    elif op == '2':
        funcionario = Funcionario.autenticar_senha(funcionarios)
        if funcionario:
            if isinstance(funcionario, Garcom):
                funcionario.menu_garcom(mesas, cardapio)
            elif isinstance(funcionario, Cozinheiro):
                funcionario.menu_cozinheiro(cardapio)
    elif op == '3':
        print("\n===== FUNCIONÁRIOS CADASTRADOS =====")
        for f in funcionarios.values():
            print(f.listar())
    elif op == '4':
        print("Saindo...")
        break
    else:
        print("Opção inválida.")
