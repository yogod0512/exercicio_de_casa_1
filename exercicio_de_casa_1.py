class Veiculo:
    def __init__(self, modelo, ano, preco):
        self.modelo = str(modelo)
        self.ano = int(ano)
        self.preco = float(preco)

    def calcular_imposto(self):
        return self.preco * 1.10

class Carro(Veiculo):
    def __init__(self, modelo, ano, preco, marca):
        super().__init__(modelo, ano, preco)
        self.marca = str(marca)

    def desconto(self):
        return self.preco * 0.95

class Moto(Veiculo):
    def __init__(self, modelo, ano, preco, cilindrada):
        super().__init__(modelo, ano, preco)
        self.cilindrada = int(cilindrada)

    def calcular_imposto(self):
        return self.preco * 1.05
    
carro1 = Carro("Fiat Uno Mille 2012", 2012, 24600, "Fiat")
moto1 = Moto("Honda CG 160 Start", 2016, 16800, 162)

print(f"Imposto do carro: R$ {carro1.calcular_imposto():.2f}")
print(f"Imposto da moto: R$ {moto1.calcular_imposto():.2f}")