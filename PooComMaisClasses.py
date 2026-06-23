from multiprocessing.pool import Pool


class Endereco:
    def __init__(self, rua, bairro, numero, estado):
        self.rua = rua
        self.bairro = bairro
        self.numero = numero
        self.estado = estado
    def __str__(self):
        return(
            f"Rua: {self.rua},\n"
            f"Bairro {self.bairro},\n"
            f"Número {self.numero},\n"
            f"Estado {self.estado}\n"
        )

class Dados:
    def __init__(self, nome, idade, cpf, telefone):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf
        self.telefone = telefone
    def __str__(self):
        return(
            f"Nome: {self.nome},\n"
            f"Idade: {self.idade},\n"
            f"CPF: {self.cpf},\n"
            f"Telefone: {self.telefone}\n"
        )

class Pessoa:
    def __init__(self, Dados, Endereco):
        self.endereco = Endereco
        self.dados = Dados

    def __str__(self):
        return(
            f" {self.dados}, {self.endereco}"
        )

endereco = Endereco(
    rua="almirante barroso",
    bairro="Rio de Janeiro",
    numero=145,
    estado="SP"
)
dados = Dados(
    nome="Caroline",
    idade=19,
    cpf="508.238.088-10",
    telefone="13972102172",
)
C1 = Pessoa(dados, endereco)
print(C1)

procurar no youtube como é estruturado o Poo
procurar joguinhos para treinar Poo
pedir mais exercicios ao chat gpt