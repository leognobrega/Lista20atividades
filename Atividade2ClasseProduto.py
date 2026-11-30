''' Implemente uma classe Produto contendo os atributos nome, preco e
quantidade_estoque. Adicione um metodo valor_total_estoque que calcule e retorne o valor monetário
total imobilizado naquele produto.'''

class Produto:

    def __init__(self, nome, preco, qtd_estoque):
        self.nome = nome
        self.preco = preco
        self.qtd_estoque = qtd_estoque

    def valor_total_estoque(self):
        total = self.preco * self.qtd_estoque
        return f"O valor total em estoque do produto {self.nome} agora é de R${total:.2f}"


if __name__ == "__main__":
    nome = input("Digite o produto:")
    preco = float(input("Digite o valor: "))
    qtd_estoque = int(input("Insira a quantidade em estoque: "))

    produto1 = Produto(nome, preco, qtd_estoque)

    print(produto1.valor_total_estoque())


