'''Crie uma classe base Animal com nome e idade. Crie uma classe filha Gato que herde de Animal, adicione o atributo raca e sobrescreva o metodo de emissão de som para 'Miau!'.'''

class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

class Gato(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.raca = raca

    def som(self):
        return f"Miau!"

if __name__ == "__main__":
    animal1 = Gato("Theo", 4, "Siamês")

    print(f"Nome: {animal1.nome}.")
    print(f"Idade: {animal1.idade}")
    print(f"Raca: {animal1.raca}")
    print(f"{animal1.som()}")
