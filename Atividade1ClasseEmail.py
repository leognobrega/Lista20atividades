''' Desenvolva uma classe chamada Email que possua os atributos remetente,
destinatario e assunto. Crie um metodo chamado enviar que retorne uma mensagem
simulando o envio do e-mail formatada.'''

class Email:

    def __init__(self, remetente, destinatario, assunto):
        self.remetente = remetente
        self.destinatario = destinatario
        self.assunto = assunto

    def enviar(self):
        return f"O email '{self.assunto} foi enviado por {self.remetente}' com destino a {self.destinatario}."

if __name__ == "__main__":
    envio = Email("meu@email.com", "seu@email.com", "Atividade de aula")

print(envio.enviar())

