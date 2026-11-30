
class Smartphone:
    def __init__(self, modelo, saude_bateria, carga_atual, tempo_carregamento):
        self.modelo = modelo
        self.saude_bateria = saude_bateria
        self.carga_atual = carga_atual
        self.tempo_carregamento = tempo_carregamento
        self.status = ""

    def analisando_saude(self):
        if self.saude_bateria <= 10:
            self.status = "Comprometida"
        elif self.saude_bateria <= 35:
            self.status = "Crítica"
        elif self.saude_bateria <= 60:
            self.status = "Atenção"
        elif self.saude_bateria <= 85:
            self.status = "Boa"
        else:
            self.status = "Ótima"

        return self.status


    def analisar_carregamento(self):


        if self.status == "Comprometida":
            taxa_carga_min = 0.0
        elif self.status == "Crítica":
            taxa_carga_min = 0.7
        elif self.status == "Atenção":
            taxa_carga_min = 1.3
        elif self.status == "Boa":
            taxa_carga_min = 2.0
        else:
            taxa_carga_min = 2.5


        if taxa_carga_min == 0:
            return f"Bateria do {self.modelo} comprometida. Carregamento não estimado."


        carga_ganha = self.tempo_carregamento * taxa_carga_min

        # Atualiza a carga, sem ultrapassar 100%
        self.carga_atual = min(100, self.carga_atual + carga_ganha)

        # Retorna as especificações
        return (
            f"\nModelo: {self.modelo}"
            f"\nSaúde da bateria: {self.saude_bateria}%"
            f"\nStatus: {self.status}"
            f"\nTempo carregando: {self.tempo_carregamento} minutos"
            f"\nCarga atual após carregamento: {self.carga_atual:.1f}%"
        )



if __name__ == "__main__":


    celular1 = Smartphone("Galaxy S24", 90, 40, 30)


    celular2 = Smartphone("iPhone 13", 50, 30, 60)


    celular1.analisando_saude()
    celular2.analisando_saude()


    print(celular1.analisar_carregamento())
    print("-------------------------------")
    print(celular2.analisar_carregamento())
