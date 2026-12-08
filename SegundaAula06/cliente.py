class Cliente:
    """Representa um cliente da empresa."""

    def __init__(self, nome, email, cpf):
        """Construtor: inicializa os atributos."""
        self.nome = nome
        self.email = email
        self.cpf = cpf

    def exibir(self):
        """Exibe os dados do cliente."""
        print(f"Nome: {self.nome}")
        print(f"Email: {self.email}")
        print(f"Cpf: {self.cpf}")

ana = Cliente("Ana Sila", "ana@email.com", "123.456.789.00")
zayron = Cliente("Zayron", "zayron@email.com", "612.768.963-52")

ana.exibir()
print("---")
zayron.exibir()