class Veiculo:
    def movimentar(self):
        print("Sou um veiculo e me movimento")

    def __init__(self, fabricante, modelo):
        self.__fabricante = fabricante
        self.__modelo = modelo
        self.__num_registro = None

    def get_fab_mod(self):
        return self.__fabricante + self.__modelo

class Moto(Veiculo):
    def movimentar(self):
        print("Sou um Moto e me movimento")

if __name__ == '__main__':
    meu_veiculo = Veiculo('GM', 'Cadillac Escalade')
    meu_veiculo.movimentar()

    print(meu_veiculo.get_fab_mod())

    moto = Moto('Honda', 'CG')
    moto.movimentar()
    print(moto.get_fab_mod())