'''Desenvolva uma classe Funcionario com os atributos nome, cargo e salario. Crie um metodo chamado promover que receba um novo cargo e um novo salário, atualizando os atributos do objeto.'''

class Funcionario:
    def __init__(self, nome, cargo,  salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def promover(self, novo_cargo, novo_salario):
        cargo_anterior = self.cargo
        salario_anterior = self.salario
        self.cargo = novo_cargo
        self.salario = novo_salario

        return f"Prezado(a) {self.nome}: você foi promovido(a) do cargo {cargo_anterior} para {self.cargo}. Seu salário sofrerá reajuste de R${salario_anterior:.2f} para R${self.salario:.2f}. Compareça ao RH para atualização das novas demandas. Parabéns!"

if __name__ == "__main__":
    nome = input("Insira o nome do colaborador: ")
    cargo = input("Insira o cargo atual: ")
    salario = float(input("Insira o salário atual: R$"))


    funcionario1 = Funcionario(nome, cargo, novo_cargo, salario, novo_salario)

    novo_cargo = input("Novo cargo: ")
    novo_salario = float(input("Novo salário: R$"))

    print(funcionario1.promover(novo_cargo, novo_salario))