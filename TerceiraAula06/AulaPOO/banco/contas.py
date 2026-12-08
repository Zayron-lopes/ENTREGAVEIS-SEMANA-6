from abc import ABC, abstractmethod


class Conta(ABC):
    """Classe abstrata para contas bancarias"""

    def __init__(self, numero: str, titular: str, saldo: float = 0.0):
        self._numero = numero
        self._titular = titular
        self._saldo = saldo

    @property
    def saldo(self) -> float:
        return self._saldo

    def depositar(self, valor: float):
        if valor > 0:
            self._saldo += valor
        
    @abstractmethod
    def sacar(self, valor: float) -> bool:
        """Cada tipo de conta  define sua propria regra de saque."""
        pass
    
    @abstractmethod
    def atualizar_mensal(self):
        """Cada tipo de conta define sua tarifa ou rendimento mensal"""
        pass
    
    def __str__(self) -> str:
        return f"Conta {self._numero} ({self._titular}) - Saldo: R$ {self._saldo:.2f}"


class ContaCorrente(Conta):

    def __init__(self, numero: str, titular: str, saldo: float =0.0, limite: float = 500.0):
        super().__init__(numero, titular, saldo)
        self._limite = limite

    def sacar(self, valor: float) -> bool:
        if 0 < valor <= (self._saldo + self._limite):
            self._saldo -= valor
            return True
        return False
    
    def atualizar_mensal(self):
        self._saldo -= 15.00

class ContaPaupanca(Conta):

    def sacar(self, valor:float) -> bool:
        if 0 < valor <= self._saldo:
            self._saldo -= valor
            return True
        return False

    def atualizar_mensal(self):
        self._saldo *= 1.005