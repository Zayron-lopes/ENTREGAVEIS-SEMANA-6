import re
from abc import ABC, abstractmethod


def formatar_moeda(valor):
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


class Cliente:
    _REGEX_EMAIL = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")

    def __init__(self, nome, email, cpf):
        self.nome = nome
        self.email = email
        self.cpf = cpf

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not isinstance(valor, str) or len(valor.strip()) < 2:
            raise ValueError("O nome deve ser um texto com pelo menos 2 caracteres.")
        self._nome = valor.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if not isinstance(valor, str) or not self._REGEX_EMAIL.match(valor.strip()):
            raise ValueError(f"E-mail inválido: {valor!r}")
        self._email = valor.strip().lower()

    @property
    def cpf(self):
        return self._cpf

    @cpf.setter
    def cpf(self, valor):
        digitos = re.sub(r"\D", "", str(valor))
        if len(digitos) != 11:
            raise ValueError(f"CPF inválido (deve ter 11 dígitos): {valor!r}")
        self._cpf = digitos

    @property
    def cpf_formatado(self):
        d = self._cpf
        return f"{d[:3]}.{d[3:6]}.{d[6:9]}-{d[9:]}"

    def __str__(self):
        return f"{self.nome} ({self.email}) - CPF {self.cpf_formatado}"

    def __repr__(self):
        return f"Cliente(nome={self.nome!r}, email={self.email!r}, cpf={self.cpf!r})"

    def __eq__(self, other):
        if not isinstance(other, Cliente):
            return NotImplemented
        return self.cpf == other.cpf

    def __hash__(self):
        return hash(self.cpf)

class Conta(ABC):
    TIPO = "Conta"

    def __init__(self, numero, titular, saldo_inicial=0.0):
        if isinstance(numero, bool) or not isinstance(numero, int) or numero <= 0:
            raise ValueError("O número da conta deve ser um inteiro positivo.")
        self._numero = numero
        self.titular = titular
        self.saldo = saldo_inicial

    @property
    def numero(self):
        return self._numero

    @property
    def titular(self):
        return self._titular

    @titular.setter
    def titular(self, valor):
        if not isinstance(valor, Cliente):
            raise ValueError("O titular deve ser um objeto da classe Cliente.")
        self._titular = valor

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError("O saldo deve ser um número.")
        if valor < 0:
            raise ValueError("O saldo não pode ser negativo.")
        self._saldo = round(float(valor), 2)

    @staticmethod
    def _validar_valor(valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError("O valor da operação deve ser um número.")
        if valor <= 0:
            raise ValueError("O valor da operação deve ser maior que zero.")
        return float(valor)

    def depositar(self, valor):
        valor = self._validar_valor(valor)
        self.saldo += valor

    def sacar(self, valor):
        valor = self._validar_valor(valor)
        if valor > self.saldo:
            raise ValueError(
                f"Saldo insuficiente: saldo {formatar_moeda(self.saldo)}, "
                f"valor pedido {formatar_moeda(valor)}."
            )
        self.saldo -= valor

    @abstractmethod
    def fechar_mes(self):
        
        def __str__(self):
            return (f"{self.TIPO} nº {self.numero} | Titular: {self.titular.nome} "
                f"| Saldo: {formatar_moeda(self.saldo)}")

    def __repr__(self):
        return (f"{type(self).__name__}(numero={self.numero!r}, "
                f"titular={self.titular.nome!r}, saldo={self.saldo:.2f})")

    def __eq__(self, other):
        if not isinstance(other, Conta):
            return NotImplemented
        return self.numero == other.numero

    def __lt__(self, other):
        if not isinstance(other, Conta):
            return NotImplemented
        return self.saldo < other.saldo

    def __hash__(self):
        return hash(self.numero)

class ContaCorrente(Conta):
    TIPO = "Conta Corrente"
    TAXA_SAQUE = 2.50

    def __init__(self, numero, titular, saldo_inicial=0.0, tarifa_mensal=15.0):
        super().__init__(numero, titular, saldo_inicial)
        self.tarifa_mensal = tarifa_mensal

    @property
    def tarifa_mensal(self):
        return self._tarifa_mensal

    @tarifa_mensal.setter
    def tarifa_mensal(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor < 0:
            raise ValueError("A tarifa mensal deve ser um número maior ou igual a zero.")
        self._tarifa_mensal = float(valor)

    def sacar(self, valor):
        valor = self._validar_valor(valor)
        super().sacar(valor + self.TAXA_SAQUE)

    def fechar_mes(self):
        tarifa = min(self.tarifa_mensal, self.saldo)
        self.saldo -= tarifa
        return -tarifa

    def __str__(self):
        return f"{super().__str__()} | Tarifa mensal: {formatar_moeda(self.tarifa_mensal)}"

class ContaPoupanca(Conta):
    TIPO = "Conta Poupança"
    LIMITE_SAQUE = 1000.00

    def __init__(self, numero, titular, saldo_inicial=0.0, taxa_rendimento=0.005):
        super().__init__(numero, titular, saldo_inicial)
        self.taxa_rendimento = taxa_rendimento

    @property
    def taxa_rendimento(self):
        return self._taxa_rendimento

    @taxa_rendimento.setter
    def taxa_rendimento(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)) or not 0 <= valor <= 1:
            raise ValueError("A taxa de rendimento deve estar entre 0 e 1 (ex.: 0.005 = 0,5%).")
        self._taxa_rendimento = float(valor)

    def sacar(self, valor):
        valor = self._validar_valor(valor)
        if valor > self.LIMITE_SAQUE:
            raise ValueError(
                f"Limite por saque na poupança: {formatar_moeda(self.LIMITE_SAQUE)}."
            )
        super().sacar(valor)

    def fechar_mes(self):
        rendimento = round(self.saldo * self.taxa_rendimento, 2)
        self.saldo += rendimento
        return rendimento

    def __str__(self):
        return f"{super().__str__()} | Rendimento: {self.taxa_rendimento:.2%} a.m."