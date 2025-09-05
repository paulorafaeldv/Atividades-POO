class Veiculo:
    def __init__(self, tipo):
        self.tipo = tipo

    def acelerar(self):
        print (f"O(A) {self.tipo} acelerou")

    def frear(self):
        print (f"O(A) {self.tipo} freou")

    def estancar(self):
        print(f"O(A) {self.tipo} estancou")


teste1 = Veiculo("moto")
teste1.acelerar()

teste2 = Veiculo("caminhão")
teste2.frear()

teste3 = Veiculo("onibus")
teste3.estancar()




