'''Crie uma classe Smartphone com os atributos marca, modelo e capacidade_bateria. Adicione um metodo carregar que receba uma quantidade de minutos e exiba uma mensagem informando que o celular está carregando.'''



class Smartphone:
    def __init__(self, marca, modelo, carga_atual):
        self.marca = marca
        self.modelo = modelo
        self.carga_atual = carga_atual

    def carregar(self):
        carga_restante = 100 - self.carga_atual
        tempo_minuto = 3
        tempo_carregamento = carga_restante * tempo_minuto

        return f"O aparelho {self.marca} {self.modelo} está com {self.carga_atual}% de bateria. Faltam {tempo_carregamento} minutos para atingir 100%."


if __name__ == "__main__":
    marca = input("Qual a marca? ")
    modelo = input("Qual o modelo? ")
    carga_atual = int(input("Insira a porcentagem atual da bateria: "))

    celular1 = Smartphone(marca, modelo, carga_atual)

    print(celular1.carregar())

