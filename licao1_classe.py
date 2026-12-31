# Dia 1 — Primeira classe
# Classe e molde; objeto e o que sai do molde.
# __init__ roda quando o objeto nasce e guarda os dados nele (self).


class Conta:
    def __init__(self, titular, saldo=0):
        # TODO: guarde titular e saldo no objeto (self.titular, self.saldo)
        self.titular = titular
        self.saldo = saldo


if __name__ == "__main__":
    conta = Conta("Anselmo", 100)
    print(conta.titular == "Anselmo")
    print(conta.saldo == 100)
    outra = Conta("Patience")
    print(outra.saldo == 0)
    print(conta.titular != outra.titular)
