# Dia 3 — __str__: o objeto se apresenta
# print(conta) chama o __str__ sozinho.


class Conta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def __str__(self):
        # TODO: devolva f"{self.titular}: R$ {self.saldo:.2f}"
        return f"{self.titular}: R$ {self.saldo:.2f}"


if __name__ == "__main__":
    conta = Conta("Anselmo", 120)
    print(str(conta) == "Anselmo: R$ 120.00")
    print(f"{Conta('Patience', 5)}" == "Patience: R$ 5.00")
