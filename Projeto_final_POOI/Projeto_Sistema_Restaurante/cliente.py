from modelo import Pessoa

class Cliente(Pessoa):
    def __init__(self, nome, cpf, mesa):
        super().__init__(nome, cpf)
        self._dados['mesa'] = mesa
        self._dados['pedidos'] = []

    def fazer_pedido(self, nome_item, cardapio, quantidade=1):
        if nome_item in cardapio.itens:
            preco = cardapio.itens[nome_item]
            self._dados['pedidos'].append({
                'item': nome_item,
                'preco': preco,
                'quantidade': quantidade
            })
            return True, f"{quantidade}x {nome_item} (R${preco:.2f}) adicionado à mesa {self._dados['mesa']}"
        return False, f"Item {nome_item} não está no cardápio"

    def total_conta(self):
        return sum(p['preco'] * p['quantidade'] for p in self._dados['pedidos'])

    def listar(self):
        total = self.total_conta()
        lista_pedidos = "\n".join(
            f"- {p['quantidade']}x {p['item']} (R${p['preco']:.2f})"
            for p in self._dados['pedidos']
        )
        return f"Cliente: {self.nome}, CPF: {self.cpf}\nPedidos:\n{lista_pedidos}\nTotal: R${total:.2f}"