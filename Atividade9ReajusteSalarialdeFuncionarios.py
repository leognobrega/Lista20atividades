'''Crie um objeto da classe Funcionario. Imprima seus dados iniciais, chame o metodo de promoção para atualizar seu cargo e salário, e exiba os novos dados atualizados.'''

class Funcionario:

    def __init__(self, nome, cargo, salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario


    def promover(self, novo_cargo, novo_salario):
        self.cargo = novo_cargo
        self.salario = novo_salario


if __name__ == "__main__":
    funcionario1 = Funcionario("Leonardo", "Estagiário",1750)

    print("Dados atuais do colaborador")
    print(f"Nome: {funcionario1.nome}")
    print(f"Cargo: {funcionario1.cargo}")
    print(f"Salario: R$ {funcionario1.salario:.2f}")

    funcionario1.promover("Analista", 3500)

    print("\nDados atualizados do colaborador")
    print("\nDADOS ATUALIZADOS")
    print(f"Nome: {funcionario1.nome}")
    print(f"Cargo: {funcionario1.cargo}")
    print(f"Salário: R$ {funcionario1.salario:.2f}")




