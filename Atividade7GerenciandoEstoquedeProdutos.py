'''Crie três instâncias da classe Produto com preços e estoques variados. Calcule e exiba o valor total em estoque para cada um utilizando o metodo criado na classe.'''

class Produto:
    def __init__(self, produto, precos, estoque):
        self.produto = produto
        self.precos = precos
        self.estoque = estoque

    def calcular_estoque(self):
        montante = self.precos * self.estoque
        return f"No estoque temos {self.estoque} unidade(s), com o preço de R$ {self.precos:.2f}. O montante do valor é de R$ {montante}."

if __name__ == "__main__":
    produto = input("Digite o nome do produto: ")
    precos = float(input("Insira o valor: R$"))
    estoque = int(input("Insira a quantidade estocada: "))
    produto1 = Produto(produto, precos, estoque)
    print(produto1.calcular_estoque())

    produto = input("Digite o nome do produto: ")
    precos = float(input("Insira o valor: R$"))
    estoque = int(input("Insira a quantidade estocada: "))
    produto2 = Produto(produto, precos, estoque)
    print(produto2.calcular_estoque())

    produto = input("Digite o nome do produto: ")
    precos = float(input("Insira o valor: R$"))
    estoque = int(input("Insira a quantidade estocada: "))
    produto3 = Produto(produto, precos, estoque)
    print(produto3.calcular_estoque())






