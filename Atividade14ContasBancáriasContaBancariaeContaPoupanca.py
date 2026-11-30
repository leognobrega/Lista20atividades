'''Desenvolva uma classe base ContaBancaria com titular e saldo. Crie uma classe filha ContaPoupanca que adicione o atributo taxa_rendimento e um metodo para aplicar o rendimento ao saldo atual.'''

class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo, taxa_rendimento):
        super().__init__(titular, saldo)
        self.taxa_rendimento = taxa_rendimento

    def rendimento(self):
        self.saldoatual = (self.saldo * (self.taxa_rendimento / 100)) + self.saldo
        return f"O saldo de {self.titular} é de R${saldo:.2f}. A taxa de rendimento é de {self.taxa_rendimento}%. O novo saldo será de R${self.saldoatual:.2f}."

if __name__ == "__main__":

    titular = input(f"Insira o nome do titular da conta: ")
    saldo = float(input("Digite o saldo: R$"))
    taxa_rendimento = float(input("Qual a taxa de rendimento? "))
    conta1 = ContaPoupanca(titular, saldo, taxa_rendimento)
    print(conta1.rendimento())




