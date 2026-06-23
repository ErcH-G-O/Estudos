class Pessoa:
    nome: str
    idade: int
    sexo: str

    def __init__(self, nome, idade, sexo):
        self.nome = nome
        self.idade = idade
        self.sexo = sexo

    def apresentar(self):
        print(
        f"Olá, meu nome é {self.nome}, Tenho {self.idade} anos. É um prazer te conhecer."
)
    def comer(self):
        print(
           f"{self.nome}, esta comendo."
        )
    def dormir(self):
        print(
            f"{self.nome}, esta dormindo."
)

p = Pessoa(nome= "caroline", idade= 19, sexo= "Feminino")
p2 = Pessoa(nome= "Eric", idade= 25, sexo= "Masculino")
p.apresentar()
p2.apresentar()
p.comer()
p.dormir()