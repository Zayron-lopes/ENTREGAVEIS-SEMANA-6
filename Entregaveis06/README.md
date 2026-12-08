# Sistema Bancário em Python (POO)

Projeto de Programação Orientada a Objetos com classe abstrata, herança, `@property`,
polimorfismo e métodos especiais.

## Estrutura

```
sistema_bancario/
├── modelos.py   # classes: Cliente, Conta (abstrata), ContaCorrente, ContaPoupanca
├── main.py      # demonstração (12 objetos, polimorfismo e exceções)
└── README.md
```

## Como executar

```bash
python main.py
```

Requer apenas Python 3.8+ (sem bibliotecas externas).

## Diagrama de classes

```mermaid
classDiagram
    class Cliente {
        -str _nome
        -str _email
        -str _cpf
        +nome
        +email
        +cpf
        +cpf_formatado
        +__str__()
        +__repr__()
        +__eq__(other)
    }

    class Conta {
        <<abstract>>
        -int _numero
        -Cliente _titular
        -float _saldo
        +numero
        +titular
        +saldo
        +depositar(valor)
        +sacar(valor)
        +fechar_mes()* float
        +__str__()
        +__repr__()
        +__eq__(other)
        +__lt__(other)
    }

    class ContaCorrente {
        +TAXA_SAQUE = 2.50
        -float _tarifa_mensal
        +tarifa_mensal
        +sacar(valor)
        +fechar_mes() float
        +__str__()
    }

    class ContaPoupanca {
        +LIMITE_SAQUE = 1000.00
        -float _taxa_rendimento
        +taxa_rendimento
        +sacar(valor)
        +fechar_mes() float
        +__str__()
    }

    Conta <|-- ContaCorrente
    Conta <|-- ContaPoupanca
    Cliente "1" --o "0..*" Conta : titular de
```

## Decisões de modelagem

**Por que herança entre `Conta`, `ContaCorrente` e `ContaPoupanca`?**
Existe uma relação "é um": toda conta corrente *é uma* conta, e toda poupança *é uma* conta.
Número, titular, saldo, `depositar()` e `sacar()` são comuns, então ficam na classe mãe
e são reaproveitados. O que muda (taxa por saque, limite de saque, fechamento do mês)
fica nas filhas.

**Por que `Conta` é abstrata?**
Não existe "uma conta genérica" no mundo real: o cliente sempre abre um tipo específico.
Com `ABC` e `@abstractmethod`, o Python impede `Conta(...)` diretamente e obriga cada filha
a implementar `fechar_mes()`.

**Por que `Cliente` e `Conta` usam composição?**
Um cliente *não é* uma conta, mas a conta *tem um* titular. Por isso `Conta` guarda um
objeto `Cliente` (relação "tem um"), em vez de herdar dele. Um mesmo cliente pode ter
várias contas.

## Polimorfismo

| Método | `ContaCorrente` | `ContaPoupanca` |
|---|---|---|
| `sacar(valor)` | Cobra taxa fixa de R$ 2,50 por saque | Bloqueia saque acima de R$ 1.000,00 |
| `fechar_mes()` | Cobra a tarifa mensal | Credita o rendimento mensal |

No `main.py`, um único `for conta in contas:` chama `sacar()` e `fechar_mes()` em objetos
de classes diferentes, e cada um responde à sua maneira.

## Validações com `@property`

| Classe | Atributo | Regra |
|---|---|---|
| `Cliente` | `nome` | Texto com pelo menos 2 caracteres (espaços nas pontas removidos) |
| `Cliente` | `email` | Deve casar com o formato `usuario@dominio.ext`; é guardado em minúsculas |
| `Cliente` | `cpf` | Precisa ter 11 dígitos (aceita pontos e traço, guarda só os números) |
| `Conta` | `numero` | Inteiro positivo; **somente leitura** (sem setter) |
| `Conta` | `titular` | Deve ser um objeto `Cliente` |
| `Conta` | `saldo` | Número e **nunca negativo**; arredondado para 2 casas |
| `ContaCorrente` | `tarifa_mensal` | Número maior ou igual a zero |
| `ContaPoupanca` | `taxa_rendimento` | Número entre 0 e 1 (ex.: `0.005` = 0,5%) |

Como o `__init__` atribui usando `self.atributo = valor`, o setter é chamado já na criação.
Assim, é impossível construir um objeto em estado inválido.

## Métodos especiais

- `__str__`: texto amigável para o usuário (todas as classes).
- `__repr__`: representação técnica, útil para depuração.
- `__eq__`: `Cliente` compara por CPF; `Conta` compara por número.
- `__lt__`: `Conta` compara por saldo, permitindo `sorted(contas)` e `max(contas)`.
- `__hash__`: definido junto com `__eq__` para os objetos poderem ser usados em `set` e `dict`.

## Exemplos de uso

```python
from modelos import Cliente, ContaCorrente, ContaPoupanca

ana = Cliente("Ana Souza", "ana@email.com", "111.111.111-11")

corrente = ContaCorrente(1001, ana, saldo_inicial=1500)
poupanca = ContaPoupanca(1002, ana, saldo_inicial=5000)

corrente.depositar(200)
corrente.sacar(100)          # debita 100 + 2,50 de taxa
print(corrente)

for conta in (corrente, poupanca):
    print(conta.fechar_mes())  # polimorfismo

# Validações
try:
    corrente.saldo = -10
except ValueError as erro:
    print(erro)               # O saldo não pode ser negativo.
```
