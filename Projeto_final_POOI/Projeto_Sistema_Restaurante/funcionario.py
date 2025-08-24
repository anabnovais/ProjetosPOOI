from modelo import Pessoa,Autenticar

class Funcionario(Pessoa, Autenticar):
    def __init__(self, nome, cpf, cargo, senha):
        super().__init__(nome, cpf)
        self._dados['cargo'] = cargo
        self._dados['senha'] = senha

    def autenticar(self, senha):
        return self._dados['senha'] == senha

    @staticmethod
    def autenticar_senha(funcionarios):
        print("=======Login do Funcionário=======\n")
        try:
            cpf = input("Digite seu CPF: ")
            if not cpf.isdigit() or len(cpf) != 11:
                print("CPF deve conter 11 dígitos")
                return None
            senha = input("Digite sua senha: ")
        except:
            print("Tente Novamente!\n")
            return None

        funcionario = funcionarios.get(cpf)
        if funcionario and funcionario.autenticar(senha):
            print(f"Bem-vindo, {funcionario.nome}! \n")
            return funcionario
        print("CPF ou senha incorretos.\n")
        return None

    @staticmethod
    def cadastrar_funcionario(funcionarios):
        from garcom import Garcom
        from cozinheiro import Cozinheiro
        try:
            nome = input("Nome do funcionário: ")
            cpf = input("CPF (apenas números): ")
            senha = input("Senha (mínimo 4 caracteres): ")
            cargo = input("Cargo (Garçom/Cozinheiro): ").strip().lower()

            if not nome or not cpf.isdigit() or len(cpf) != 11 or len(senha) < 4:
                print("Dados inválidos.")
                return
            if cpf in funcionarios:
                print("CPF já cadastrado.")
                return
            if cargo not in {"garçom", "garcom", "cozinheiro"}:
                print("Cargo inválido.")
                return

            if cargo in {"garçom", "garcom"}:
                funcionarios[cpf] = Garcom(nome, cpf, senha)
                print("Garçom cadastrado com sucesso!")
            elif cargo == "cozinheiro":
                funcionarios[cpf] = Cozinheiro(nome, cpf, senha)
                print("Cozinheiro cadastrado com sucesso!")
        except:
            print("Erro ao cadastrar. Tente novamente!")

    def listar(self):
        return f"Nome: {self.nome}, CPF: {self.cpf}, Cargo: {self._dados['cargo']}"
    

