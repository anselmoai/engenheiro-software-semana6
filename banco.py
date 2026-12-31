# Dia 5 — Projeto: banco com varias contas


class Conta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        return self.saldo

    def sacar(self, valor):
        if valor > self.saldo:
            return False
        self.saldo -= valor
        return True

    def __str__(self):
        return f"{self.titular}: R$ {self.saldo:.2f}"


class Banco:
    def __init__(self):
        self.contas = []

    def abrir_conta(self,titular, saldo=0):
       conta = Conta(titular,saldo)
       self.contas.append(conta)
       return conta

    def buscar(self, titular):
        for conta in self.contas:
            if conta.titular == titular:
                return conta
        return None

    def total(self):
        soma = 0 
        for conta in self.contas:
            soma += conta.saldo
        return soma

if __name__ == "__main__":
    banco = Banco()
    banco.abrir_conta("Anselmo", 100)
    banco.abrir_conta("Patience", 50)
    for conta in banco.contas:
        print(conta)
    print(f"Total: R$ {banco.total():.2f}")
