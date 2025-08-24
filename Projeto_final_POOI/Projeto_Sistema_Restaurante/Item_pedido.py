class ItemPedido:
    def __init__(self):
        self.itens = {}

    def cadastrar_itens(self, nome, preco):
        if not isinstance(preco, (int, float)) or preco <= 0:
            return False, "Preço inválido!"
        if nome in self.itens:
            return False, f'Item {nome} já existe no cardápio'
        self.itens[nome] = preco
        return True, f'Item {nome} cadastrado com sucesso!'

    def remover_item(self, nome):
        if nome in self.itens:
            deletar= self.itens.pop(nome)
            return True, f'{nome} excluído com sucesso'
        return False, f'{nome} não encontrado'

    def editar_item(self, nome, novo_preco):
        if nome in self.itens:
            if not isinstance(novo_preco, (int, float)) or novo_preco <= 0:
                print("Preço inválido! \n")
                return
            self.itens[nome] = novo_preco
            return True, f'O preço de {nome} foi alterado com sucesso!'
        return False, f'{nome} não encontrado.'

    def listar_cardapio(self):
        print("==========ITENS DO CARDÁPIO==========")
        for nome, preco in self.itens.items():
            print(f"- {nome}: R${preco:.2f}")
       