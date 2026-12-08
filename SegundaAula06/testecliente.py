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




    ####Meu codigo


    def validar_cpf(cpf):
    if not isinstance(cpf, str) or not re.fullmatch(
        r"(?:\d{11}|\d{3}\.\d{3}\d{3}-\d{2})", cpf
    ):
        return False

    digitos = re.sub(r"[.-]", "", cpf)

    if len(set(digitos)) == 1:
        return False

    for quantidade in (9, 10):
        soma = sum(
            int(digitos[indice]) * (quantidade + 1 - indice)
            for indice in range(quantidade)
        )

        digito_verificador = (soma * 10) % 10
        if digito_verificador == 10:
            digito_verificador = 0
        
        if digito_verificador != int(digitos[quantidade]):
            return False

    return True