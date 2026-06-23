    #criando uma classe e passando parametros padrões.
class Pessoa:
    nome = str
    idade = int
    sexo = str
    cpf = str
    telefone = str
    endereco = str

    #definição de atributos para a classe
    def __init__(self, nome, idade, sexo, cpf, telefone, endereco):
        if idade < 0:
            raise ValueError("Idade não pode ser negativa")
        self.nome = nome
        self.idade = idade
        self.sexo = sexo
        self.cpf = cpf
        self.telefone = telefone
        self.endereco = endereco

        #apenas para visualização de informações, sem ele é impossivel fazer a chamada de um print
    def __str__(self):
        return(
            f"Nome: {self.nome}\n"
            f"Idade: {self.idade}\n"
            f"Sexo: {self.sexo}\n"
            f"CPF: {self.cpf}\n"
            f"Telefone: {self.telefone}\n"
            f"Endereco: {self.endereco}\n"
        )

#aqui criamos um objeto e de acordo com a nossa classe criada lá em cima,
#ela será uma pessoa por isso p1 = Pessoa
#esse "Pessoa" inserido no p1, é a mescla da classe com os atributos que passaremos para o objeto pessoa.
p1 = Pessoa(
    nome="Caroline",
    idade=19,
    sexo="F",
    cpf="508.068.122-10",
    telefone="13978002738",
    endereco="Guarujá-SP"
)

p2 = Pessoa(
    nome="Eric",
    idade=20,
    sexo="M",
    cpf="228.145.122-10",
    telefone="13978421451",
    endereco="Guarujá-SP"
)
#Para visualização dos objetos no console, precisamos imprimir na tela com print()
#A impressão na tela só funcionará se existir o __str__ ou algum motodo que seja possivel chamar.

#exemplo:       def apresentar(self):
            #print(
            #f"Olá, meu nome é {self.nome}, Tenho {self.idade} anos. É um prazer te conhecer."

#Assim sendo possível chamar print(OBJETO) sem a necessidade de __str__
print(p2)