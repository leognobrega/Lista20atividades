'''Desenvolva uma classe base Instrumento e classes filhas Violao e Bateria, sobrescrevendo o metodo tocar() de forma específica para cada instrumento musical.'''

class Instrumento:
    def tocar(self):
        pass

class Violao(Instrumento):
    def tocar(self):
        return f"blém blém blém blém!"

class Bateria(Instrumento):
    def tocar(self):
        return f"badum tsss, bum bum tss"


if __name__ == "__main__":

    violao = Violao()
    bateria = Bateria()

    print(violao.tocar())
    print(bateria.tocar())

