from aluno import Aluno

aluno1 = Aluno(ra="147258", nome="Fabio costa", email="fabiocosta@email.com", celular="11 92536-7485")
aluno2 = Aluno(ra="258369", nome="Zayron victor", email="zayronvictro@email.com", celular="12 92569-8574")
aluno3 = Aluno(ra="123456", nome="Ana luiza", email="analuiza@email.com", celular="98 958697412")

print("=== Alunos Instanciados===")
aluno1.listarTodos()
aluno2.listarRa("258369")
aluno3.listarTodos()