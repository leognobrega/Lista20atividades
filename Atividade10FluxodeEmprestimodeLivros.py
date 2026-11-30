'''Instancie um objeto LivroBiblioteca. Tente realizar o empréstimo duas vezes consecutivas e observe no console do PyCharm a validação do atributo booleano de disponibilidade.'''
class LivroBiblioteca:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            return f"O livro {self.titulo} foi emprestado com sucesso!"
        else:
            return f"O livro {self.titulo} já está emprestado."

    def devolver(self):
        if self.disponivel == False:
            self.disponivel = True
            return f"O livro {self.titulo} foi devolvido com suceesso!"
        else:
            return f"O livro {self.titulo} já se encontra na biblioteca."



if __name__ == "__main__":

    titulo = input("Qual livro deseja consultar? ")
    autor = input("Qual o autor? ")

    livro1 = LivroBiblioteca(titulo, autor)

    print(livro1.emprestar())
    print(livro1.emprestar())

