'''Crie classes FreteSedex e FreteTransportadora, ambas implementando o metodo calcular_preco(peso). Demonstre como o cálculo varia conforme a classe injetada.'''

class Frete:
    def calcular_preco(self, peso):
        pass

class FreteSedex(Frete):
    def calcular_preco(self,peso):
        preco = peso * 12
        return f"O preço do frete com Sedex e com um pacote de {peso}kg é de R${preco:.2f}"

class FreteTransportadora(Frete):
    def calcular_preco(self, peso):
        preco = peso * 9
        return f"O preço do frete pela transportadora e com um pacote de {peso}kg é de R${preco:.2f}"

def calcular_entrega(frete, peso):
    print(frete.calcular_preco(peso))

if __name__ == "__main__":

    peso = float(input("Digite o peso do pacote em kg: "))

    sedex = FreteSedex()
    transportadora = FreteTransportadora()

    calcular_entrega(sedex, peso)
    calcular_entrega(transportadora, peso)