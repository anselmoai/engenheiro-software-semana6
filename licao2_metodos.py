# Dia 2 — Metodos: o objeto faz coisas
# depositar soma; sacar so tira se houver saldo, senao devolve False.


class Conta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        # TODO: some valor ao saldo e devolva o saldo novo
        self.saldo += valor
        return self.saldo

    def sacar(self, valor):
        # TODO: se valor > saldo, devolva False sem mexer;
        # senao tire do saldo e devolva True
        if valor > self.saldo:
            return False
        self.saldo -= valor
        return True


if __name__ == "__main__":
    conta = Conta("Anselmo", 100)
    print(conta.depositar(50) == 150)
    print(conta.sacar(30) is True)
    print(conta.saldo == 120)
    print(conta.sacar(1000) is False)
    print(conta.saldo == 120)
