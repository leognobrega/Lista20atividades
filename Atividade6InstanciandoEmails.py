'''Instancie dois objetos diferentes da classe Email. Preencha dados distintos para cada um, invoque o metodo enviar e imprima os resultados no console do PyCharm.'''

class Email:
    def __init__(self, nome, endereco):
        self.nome = nome
        self.endereco = endereco

    def enviar(self):
        return f"E-mail enviado para {self.nome} ({self.endereco}) com sucesso!"

if __name__ == "__main__":

    nome = input("Insira o nome do destinatário: ")
    endereco = input("Insira o e-mail do destinatário: ")
    destinatario1 = Email (nome, endereco)

    nome = input("Insira o nome do destinatário: ")
    endereco = input("Insira o e-mail do destinatário: ")
    destinatario2 = Email (nome, endereco)

    print(destinatario1.enviar())
    print(destinatario2.enviar())

