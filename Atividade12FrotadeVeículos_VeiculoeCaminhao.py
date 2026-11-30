'''Implemente uma classe base Veiculo com marca e ano. Crie uma classe filha Caminhao que herde de Veiculo, adicione o atributo capacidade_carga_toneladas e um metodo descritivo.'''

class Veiculo:
    def __init__(self, marca, ano):
        self.marca = marca
        self.ano = ano

class Caminhao (Veiculo):
    def __init__(self, marca, ano, cpcde_carga_ton):
        super().__init__(marca, ano)
        self.cpcde_carga_ton = cpcde_carga_ton

    def descricao(self):
        return f"O caminhão da marca {self.marca} e ano {self.ano} pode carregar {self.cpcde_carga_ton}t."


if __name__ == "__main__":
    caminhao1 = Caminhao("Scania", "2020", "25")

    print(f"Marca: {caminhao1.marca}.")
    print(f"Ano: {caminhao1.ano}.")
    print(f"Capaciadde: {caminhao1.cpcde_carga_ton}")
    print(caminhao1.descricao())