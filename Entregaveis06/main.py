from modelos import Cliente, Conta, ContaCorrente, ContaPoupanca, formatar_moeda


def titulo(texto):
    print("\n" + "=" * 70)
    print(texto)
    print("=" * 70)

titulo("1) CRIAÇÃO DE OBJETOS")

ana = Cliente("Ana Souza", "ana@email.com", "111.111.111-11")
bruno = Cliente("Bruno Lima", "bruno@email.com", "222.222.222-22")
carla = Cliente("Carla Dias", "carla@email.com", "333.333.333-33")
diego = Cliente("Diego Alves", "diego@email.com", "444.444.444-44")

contas = [
    ContaCorrente(1001, ana, 1500),
    ContaPoupanca(1002, ana, 5000),
    ContaCorrente(1003, bruno, 300, tarifa_mensal=10),
    ContaPoupanca(1004, bruno, 1200, taxa_rendimento=0.006),
    ContaCorrente(1005, carla, 8000),
    ContaPoupanca(1006, carla, 25000),
    ContaCorrente(1007, diego, 50),
    ContaPoupanca(1008, diego, 0),
]

for cliente in (ana, bruno, carla, diego):
    print(cliente)
print()
for conta in contas:
    print(conta)


titulo("2) POLIMORFISMO - sacar(100) em todas as contas")
for conta in contas:
    saldo_antes = conta.saldo
    try:
        conta.sacar(100)
        print(f"{conta.TIPO:15} nº {conta.numero}: {formatar_moeda(saldo_antes)} "
              f"-> {formatar_moeda(conta.saldo)}")
    except ValueError as erro:
        print(f"{conta.TIPO:15} nº {conta.numero}: ERRO - {erro}")

titulo("2.1) POLIMORFISMO - fechar_mes() em todas as contas")
for conta in contas:
    variacao = conta.fechar_mes()
    sinal = "+" if variacao >= 0 else "-"
    print(f"{conta.TIPO:15} nº {conta.numero}: {sinal}{formatar_moeda(abs(variacao))} "
          f"-> saldo {formatar_moeda(conta.saldo)}")


titulo("3) MÉTODOS ESPECIAIS (__eq__, __lt__, __repr__)")
print("contas[0] == contas[0]:", contas[0] == contas[0])
print("contas[0] == contas[1]:", contas[0] == contas[1])
print("contas[0] < contas[1]:", contas[0] < contas[1], "(compara saldo)")
print("Cliente ana == outro Cliente com mesmo CPF:",
      ana == Cliente("Ana S.", "outra@email.com", "11111111111"))

print("\nContas ordenadas por saldo (menor -> maior):")
for conta in sorted(contas):
    print(" ", repr(conta))
print("\nConta com maior saldo:", max(contas))

titulo("4) TRATAMENTO DE EXCEÇÕES")


def testar(descricao, funcao):
    try:
        funcao()
        print(f"[FALHOU] {descricao}: nenhum erro foi levantado")
    except (ValueError, TypeError, AttributeError) as erro:
        print(f"[OK] {descricao}\n     -> {type(erro).__name__}: {erro}")


testar("Cliente com e-mail inválido", lambda: Cliente("Eva", "eva#email", "55555555555"))
testar("Cliente com CPF curto", lambda: Cliente("Eva", "eva@email.com", "123"))
testar("Cliente com nome vazio", lambda: Cliente(" ", "eva@email.com", "55555555555"))
testar("Conta com saldo inicial negativo", lambda: ContaCorrente(2001, ana, -10))
testar("Conta com titular que não é Cliente", lambda: ContaPoupanca(2002, "Ana", 100))
testar("Depósito negativo", lambda: contas[0].depositar(-50))
testar("Depósito com texto", lambda: contas[0].depositar("cem"))
testar("Saque maior que o saldo", lambda: contas[6].sacar(9999))
testar("Saque na poupança acima do limite", lambda: contas[5].sacar(5000))
testar("Atribuir saldo negativo direto", lambda: setattr(contas[0], "saldo", -1))
testar("Alterar número da conta (somente leitura)", lambda: setattr(contas[0], "numero", 9))
testar("Taxa de rendimento fora do intervalo", lambda: setattr(contas[1], "taxa_rendimento", 2))
testar("Instanciar classe abstrata Conta", lambda: Conta(3000, ana))

print("\nFim da demonstração.")