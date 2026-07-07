# criando uma classe e passando parametros padrões.
class Pessoa:
    # definição de atributos para a classe
    def __init__(self, nome, idade, sexo, cpf, telefone, endereco):
        # validação do nome
        if not isinstance(nome, str) or not nome.strip():
            raise TypeError("Nome Inválido")

        if not isinstance(idade, int):
            raise TypeError("Idade Inválida")
        if idade < 0 or idade > 130:
            raise ValueError("Idade precisa ser entre 0 e 130")

        if not isinstance(sexo, str):
            raise TypeError("Tipo de caractere inválido")

        sexo = sexo.strip().upper()

        if sexo not in ["M", "F", "O"]:
            raise ValueError("Digite M, F ou O")

        if not isinstance(cpf, str):
            raise TypeError("Tipo inválido")

        cpf = cpf.replace(".", "").replace("-", "")

        if not cpf.isdigit() or len(cpf) != 11:
            raise ValueError("CPF precisa ter 11 digitos")

        if not isinstance(telefone, str):
            raise TypeError("Apenas números")

        telefone = telefone.replace("(", "").replace(")", "").replace("-", "").replace(" ", "")

        if not telefone.isdigit():
            raise ValueError("Digite números")
        if len(telefone) != 11:
            raise ValueError("Telefone precisa ter menos de 11 digitos")

        if not isinstance(endereco, str):
            raise TypeError("Endereço Inválido")
        if not endereco.strip():
            raise ValueError("Não pode ter espaços vazios")

        self.nome = nome
        self.idade = idade
        self.sexo = sexo
        self.cpf = cpf
        self.telefone = telefone
        self.endereco = endereco

        # apenas para visualização de informações, sem ele é impossivel fazer a chamada de um print

    def __str__(self):
        return (
            f"Nome: {self.nome}\n"
            f"Idade: {self.idade}\n"
            f"Sexo: {self.sexo}\n"
            f"CPF: {self.cpf}\n"
            f"Telefone: {self.telefone}\n"
            f"Endereco: {self.endereco}\n"
        )


# aqui criamos um objeto e de acordo com a nossa classe criada lá em cima,
# ela será uma pessoa por isso p1 = Pessoa
# esse "Pessoa" inserido no p1 é a class com os atributos que passaremos para o objeto pessoa.
p1 = Pessoa(
    nome="Caroline",
    idade=2,
    sexo="f",
    cpf="518.568.12212",
    telefone="13973302738",
    endereco="Rua da madeira"
)

p2 = Pessoa(
    nome="Eric",
    idade=25,
    sexo="M",
    cpf="228145.125-10",
    telefone="(13)978421451",
    endereco="Rua da clemencia"
)
# Para visualização dos objetos no console, precisamos imprimir na tela com print()
# A impressão na tela só funcionará se existir o __str__ ou algum metodo que seja possivel chamar.

# exemplo:       def apresentar(self):
# print(
# f"Olá, meu nome é {self.nome}, Tenho {self.idade} anos. É um prazer te conhecer."

# Assim sendo possível chamar print(OBJETO) sem a necessidade de __str__
print(p2)
print(p1)

