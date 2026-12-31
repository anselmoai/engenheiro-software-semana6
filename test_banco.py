from banco import Banco


def test_abrir_conta():
    banco = Banco()
    conta = banco.abrir_conta("Ana", 100)
    assert conta.titular == "Ana"
    assert conta.saldo == 100
    assert len(banco.contas) == 1


def test_buscar():
    banco = Banco()
    banco.abrir_conta("Ana", 100)
    assert banco.buscar("Ana").saldo == 100
    assert banco.buscar("Bruno") is None


def test_total():
    banco = Banco()
    banco.abrir_conta("Ana", 100)
    banco.abrir_conta("Bruno", 50)
    assert banco.total() == 150


def test_sacar_sem_saldo():
    banco = Banco()
    conta = banco.abrir_conta("Ana", 10)
    assert conta.sacar(50) is False
    assert conta.saldo == 10
