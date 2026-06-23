class ContaBancaria:
    titular: str
    saldo: float

    def __init__(self, titular, saldo):
        if saldo < 0:
            raise ValueError("Saldo inicial não pode ser negativo.")
        self._titular = titular
        self._saldo = saldo

        @property
        def titular(self):
            return self._titular

        @property
        def saldo(self):
            #Retorna saldo atual
            return self._saldo

        @saldo.setter
        def saldo(self, valor):
            if valor <= 0:
                raise ValueError("Saldo não pode ser negativo.")
            self._saldo = valor

    def __str__(self):
        return (f"Conta Bancaria\n"
               f"Titular: {self._titular}\n"
               f"Saldo: {self._saldo:.2f}"
)
    def saldo_atual(self):
        return f"O saldo de {self._titular} é de {self._saldo:.2f} reais."

    def depositar(self, valor):
        if valor <= 0:
            return "Valor deve ser maior que zero"

        self._saldo += valor

        return f"Você depositou {valor:.2f} reais"

    def sacar(self, valor):
        if valor <= 0:
            return "Valor de saque deve ser maior que zero."

        if valor > self._saldo:
            return "Quantidade maior do que saldo em conta."

        self._saldo -= valor
        return f"Você sacou {valor:.2f} reais"

    def transferir(self, destino, valor):
        if destino == self:
            return "Impossivel transferir para sí próprio"

        if valor <= 0:
            return "Valor de transferencia deve ser maior que zero."

        if valor > self._saldo:
            return "Saldo insuficiente."

        self._saldo -= valor

        destino._saldo += valor

        return f"Titular {self._titular} transferiu {valor:.2f} reais para {destino._titular}"

titular1 = ContaBancaria("Caroline", 795.13)
titular2 = ContaBancaria("Eric", 530.24)
titular3 = ContaBancaria("Luan", 210)

print(titular1)

#Pesquisar melhor sobre @property
#Buscar praticar e entender Encapsulamento