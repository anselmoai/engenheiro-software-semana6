# Dia 4 — Heranca: classe filha aproveita a mae
# ContaPoupanca e uma Conta que tambem rende juros.


class Conta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        return self.saldo


class ContaPoupanca(Conta):
    def render(self, taxa):
        # TODO: saldo cresce taxa por cento (ex.: 10 -> +10%)
        # e devolva o saldo novo
        self.saldo += self.saldo * taxa / 100
        return self.saldo


if __name__ == "__main__":
    poupanca = ContaPoupanca("Anselmo", 100)
    print(poupanca.depositar(50) == 150)
    print(poupanca.render(10) == 165.0)
    print(isinstance(poupanca, Conta))
