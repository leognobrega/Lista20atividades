'''Crie uma classe base Usuario com nome e email. Crie uma classe filha Administrador que herde de Usuario e adicione o atributo nivel_acesso, criando um metodo para exibir permissões especiais.'''

class Usuario:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

class Administrador(Usuario):
    def __init__(self, nome, email, nivel_acesso):
        super().__init__(nome,email)
        self.nivel_acesso = nivel_acesso

    def exibir_permissoes(self):
        return f"Admin com nível de acesso {self.nivel_acesso}: pode gerenciar usuário e configurações do sistema."

if __name__ == "__main__":
    admin1 = Administrador("Leonardo", "leonardo@gmail.com", "Gerência")
    print(f"Nome: {admin1.nome}")
    print(f"E-mail: {admin1.email}")
    print(f"Nível de acesso: {admin1.nivel_acesso}")
    print(admin1.exibir_permissoes())