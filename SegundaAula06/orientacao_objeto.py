#o modulo re permite procurar padroes em texto usando expressoes regulares(re = )
import re

def validar_email(email):
    #confere um formato basico: texto@dominio.extensao.
    # isinstance evita tentar validar valores que não sejam textos.
    return isinstance(email, str) and re.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+", email
    ) is not None

def validar_cpf(cpf):
    # Aceita o CPF com pontuação (000.000.000-00) ou somente com números.
    if not isinstance(cpf, str) or not re.fullmatch(
        r"(?:\d{11}|\d{3}\.\d{3}\.\d{3}-\d{2})", cpf
    ):
        return False

    # Retira a pontuação para facilitar os cálculos dos dígitos verificadores.
    digitos = re.sub(r"[.-]", "", cpf)

    # CPFs formados por um único número repetido não são válidos.
    if len(set(digitos)) == 1:
        return False

    # Calcula os dois dígitos verificadores: primeiro usando 9 números,
    # depois usando os 9 números e o primeiro dígito calculado.
    for quantidade in (9, 10):
        soma = sum(
            int(digitos[indice]) * (quantidade + 1 - indice)
            for indice in range(quantidade)
        )
        # Aplica a regra do CPF para obter o próximo dígito verificador.
        digito_verificador = (soma * 10) % 11
        if digito_verificador == 10:
            digito_verificador = 0

        # Se o dígito calculado for diferente do informado, o CPF é inválido.
        if digito_verificador != int(digitos[quantidade]):
            return False

    return True

#A classe é um modulo que reune os dados e as ações de um cliente.
class Cliente:
    def __init__(self, nome, email, cpf):
        #__init__ é chamado ao criar um cliente.(É um construtor)
        # Self representa o objeto que está sendo criado
        self.nome = nome
        self.email = email
        self.cpf = cpf

    def validar(self):
        # Metodos acessam os dados do objeto por meio de self.
        # and so retorna True se o email e o cpf forem validos.
        return (validar_email(self.email) and validar_cpf(self.cpf))

    def exibir(self):
        print(f"{self.nome} - {self.email}")

#cria uma instancia (objeto) da classe Cliente com estes dados
cliente = Cliente("Ana", "ana@email.com", "123.456.789-00")

#chamamos os metodos usando o ponto: objeto.metodo()
cliente.exibir()  #Ana - ana@email.com
print(cliente.validar())  #True

cliente2 = Cliente("Zayron", "zayron@email.com", "612.768.963-52")

cliente2.exibir() 
print(cliente2.validar())

cliente3 = Cliente("Fabio", "fabio@email.com", "147.258.369-03")

cliente3.exibir() 
print(cliente3.validar())