
class Cargo:
    def calcular_bonus(self, salario):
        pass


class Desenvolvedor(Cargo):
    def calcular_bonus(self, salario):
        bonus = salario * 0.05
        return bonus


class Gerente(Cargo):
    def calcular_bonus(self, salario):
        bonus = salario * 0.10
        return bonus


if __name__ == "__main__":

    desenvolvedor = Desenvolvedor()
    gerente = Gerente()

    print(f"Bônus do Desenvolvedor: R$ {desenvolvedor.calcular_bonus(3000):.2f}")
    print(f"Bônus do Gerente: R$ {gerente.calcular_bonus(5000):.2f}")
