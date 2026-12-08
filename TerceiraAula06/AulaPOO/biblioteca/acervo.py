from abc import ABC, abstractmethod

class ItemAcervo(ABC):
    """Classe abstrata base para qualquer item emprestavel da biblioteca."""
    def __init__(self, titulo: str, codigo: str):
        self._titulo = titulo
        self._codigo = codigo
        self._disponivel = True
        