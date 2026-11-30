'''Crie uma classe base Eletrodomestico com voltagem e preco. Crie uma classe filha Microondas que herde de Eletrodomestico, adicionando o atributo potencia_watts e um metodo de funcionamento.'''

class Eletrodomestico:
    def __init__(self, voltagem, preco):
        self.voltagem = voltagem
        self.preco = preco

class Microondas (Eletrodomestico):
    def __init__(self, voltagem, preco, potencia_watts):
        super().__init__(voltagem, preco)
        self.watts = potencia_watts
        self.funcionando = False

    def ligar(self, ligado):
        if ligado.upper() == "S":
            self.funcionando = True
            return f"O aparelho está ligado e esquentando o alimento."
        else:
            self.funcionando = False
            return f"O aparelho está desligado."

    def contagem(self, tempo):
        if self.funcionando:
            print(f"Ligando!")
            for i in range(tempo, 0, -1):
                print(f"{i}")
            print(f"Pi! Pi! Pi!")

    def descrição(self):
        return f"O Microondas possui a voltagem de {self.voltagem}v e aquece com {self.watts} watts. Seu preço é de R${self.preco:.2f}."


if __name__ == "__main__":
    microondas1 = Microondas("220", 690.00, "70")

    print(f"Voltagem: {microondas1.voltagem}v.")
    print(f"Preço: R$ {microondas1.preco:.2f}.")
    print(f"Potência: {microondas1.watts} watts")
    print(microondas1.descrição())

    ligado = input("Deseja ligar o aparelho? (S/N): ")
    print(microondas1.ligar(ligado))

    if microondas1.funcionando:
        tempo = int(input("Digite o tempo de aquecimento: "))
        microondas1.contagem(tempo)







