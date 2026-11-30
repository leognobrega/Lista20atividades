'''Crie uma classe base Notificacao com o metodo enviar(). Crie duas classes filhas (NotificacaoEmail e NotificacaoSMS) que sobrescrevam o metodo enviar() com mensagens específicas para cada canal.'''

class Notificacao:
    def enviar(self):
        pass

class NotificacaoEmail(Notificacao):
    def enviar(self):
        return "Enviando notificação por e-mail!"

class NotificacaoSMS(Notificacao):
    def enviar(self):
        return "Enviando notificação por SMS!"

if __name__ == "__main__":

    email = NotificacaoEmail()
    sms = NotificacaoSMS()

    print(email.enviar())
    print(sms.enviar())