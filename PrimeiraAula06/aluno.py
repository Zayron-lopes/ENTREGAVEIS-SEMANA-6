class Aluno:
    def __init__(self, 
        nome: str, 
        email: str,
        celular: str,
        ra: str):

        self.nome = nome
        self.email = email
        self.celular = celular
        self.ra = ra

    def listarTodos(self):
        print(f"Listando todos os alunos: aluno: {self.nome}")

    def listarRa(self, ra: str):
        if self.ra == ra:
            print(f"Aluno enocntrado | Nome: {self.nome} | RA: {self.ra}")
        else:
            print("RA não correspondente a este aluno")