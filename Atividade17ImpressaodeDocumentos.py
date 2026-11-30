'''Implemente classes DocumentoPDF e DocumentoWord, ambas contendo o metodo imprimir(). Crie uma função externa que aceite qualquer documento e acione sua impressão polimorficamente.'''

class Documento:
    def imprimir(self):
        pass

class DocumentoPDF(Documento):
    def imprimir(self):
        return f"Imprimindo documento em PDF"

class DocumentoWord(Documento):
    def imprimir(self):
        return f"Imprimindo documento em Word"

def imprimir_documento(documento):
    print(documento.imprimir())

if __name__ == "__main__":

    print("SELECIONE O ARQUIVO")
    tipo = input(f"Qual a extensão do arquivo? (pdf / word?) ").casefold()

    if tipo == "word":
        arquivo = DocumentoWord()
        imprimir_documento(arquivo)

    elif tipo == "pdf":
        arquivo = DocumentoPDF()
        imprimir_documento(arquivo)

    else:
        print(f"Arquivo inválido!")