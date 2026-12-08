class Pessoa:
        _id = int
        _nome = str
        _email = str
        _celular = str

    def adicionar(self, id: int, nome: str, email: str, celular: str):
        self._id = id
        self._nome = nome
        self._email = email
        self._celular = celular

    def mostrar(self):
        print (f"##########\nPESSOA\nnome: {self.nome}\nemail: {self.email}\ncelular ={self._celular}")
    


p = Pessoa()
p.adicionar(1, "Zayron", "exemple@exemple.com", "98 99988-5566")
p.mostrar()

p._id = 2
p._nome = "Zayron"
p._email = "exemple@exemple.com"
p._celular = "98 99988-5566"
p.mostrar()