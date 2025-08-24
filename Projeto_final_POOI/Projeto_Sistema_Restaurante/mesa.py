class Mesa:
    def __init__(self, numero):
        self._numero = numero
        self._cliente = None

    @property
    def numero(self):
        return self._numero

    @property
    def cliente(self):
        return self._cliente

    @cliente.setter
    def cliente(self, cliente):
        self._cliente = cliente

    def ocupada(self):
        return self._cliente is not None

    def exibir_status(self):
        if self.ocupada():
            print(f"Mesa {self.numero} - Ocupada por {self.cliente.nome}")
            print(self.cliente.listar())
        else:
            print(f"Mesa {self.numero} está livre.")