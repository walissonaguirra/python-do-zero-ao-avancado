"""
Aula 17 - Programação Orientada a Objetos (POO) em Python
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Definição de classes com class
- Método construtor __init__ (inicializa atributos do objeto)
- Parâmetro self (referência ao próprio objeto)
- Atributos privados com __ (name mangling: __atributo → _Classe__atributo)
- Métodos de instância
- Herança: classe filha herda atributos e métodos da classe pai
- Sobrescrita de métodos (override): classe filha redefine método da pai
- Guarda __name__ == '__main__'
"""

# --- Classe base (pai) ---
class Veiculo:
    # Método construtor: chamado automaticamente ao criar o objeto
    def __init__(self, fabricante, modelo):
        self.__fabricante = fabricante       # Atributo privado (name mangling)
        self.__modelo = modelo               # Atributo privado
        self.__num_registro = None           # Atributo privado com valor padrão

    # Método de instância
    def movimentar(self):
        print("Sou um veiculo e me movimento")

    # Método getter para acessar atributos privados
    def get_fab_mod(self):
        return self.__fabricante + self.__modelo

# --- Classe filha (herança) ---
# Moto herda todos os atributos e métodos de Veiculo
class Moto(Veiculo):
    # Sobrescrita (override) do método movimentar
    def movimentar(self):
        print("Sou um Moto e me movimento")

# --- Execução principal ---
if __name__ == '__main__':
    # Criando objeto da classe Veiculo
    meu_veiculo = Veiculo('GM', 'Cadillac Escalade')
    meu_veiculo.movimentar()               # Chama método da classe Veiculo
    print(meu_veiculo.get_fab_mod())       # GMCadillac Escalade

    # Criando objeto da classe Moto (herda de Veiculo)
    moto = Moto('Honda', 'CG')
    moto.movimentar()                      # Chama método SOBRESCRITO da classe Moto
    print(moto.get_fab_mod())              # HondaCG (método herdado de Veiculo)