from abc import ABC, abstractmethod

class Autenticar(ABC):
    @abstractmethod
    def autenticar(self, senha):
        pass
    
class Pessoa(ABC):
    def __init__(self, nome, cpf):
        self._dados = {
            'nome': nome,
            'cpf': cpf
        }

    @property
    def nome(self):
        return self._dados['nome']

    @property
    def cpf(self):
        return self._dados['cpf']

    @abstractmethod
    def listar(self):
        pass

