"""
Aula 01 - Variáveis e Tipos de Dados em Python
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Declaração e atribuição de variáveis
- Tipos primitivos: str, int, bool, float, complex
- Desempacotamento de variáveis (multiple assignment)
- Função type() para verificar o tipo de uma variável
- Função isinstance() para validar se um valor é de determinado tipo
"""

# --- Declaração de variáveis ---
# Em Python não é necessário declarar o tipo; ele é inferido automaticamente
name = "Walisson Aguirra"              # str  - texto/string
bio, age = "Sou dev backend", 26       # Desempacotamento: atribui múltiplas variáveis em uma linha
working = True                          # bool - valor lógico (True/False)
height = 1.79                           # float - número decimal (ponto flutuante)

print(name, bio, age, "\n")

# --- Função type() ---
# Retorna o tipo da variável/valor passado como argumento
print("Tipos primitivos em Python:")
print(type(name))       # <class 'str'>
print(type(age))        # <class 'int'>
print(type(working))    # <class 'bool'>
print(type(height))     # <class 'float'>

print("\nExtra:")
print(type(1+2j))       # <class 'complex'> - números complexos (parte real + imaginária)

# --- Função isinstance() ---
# Verifica se um objeto é instância de um tipo (ou tupla de tipos)
# Retorna True ou False
a = 10
b = "Dez"
print()
print("a, int", isinstance(a, int))              # True - a é int
print("b, str", isinstance(b, str))              # True - b é str
print("b, float", isinstance(b, float))          # False - b não é float
print("a, (str, bool)", isinstance(a, (str, bool)))  # False - a não é str nem bool
print("b, (int, str)", isinstance(b, (int, str)))    # True - b é str (um dos tipos da tupla)

# --- Operações básicas com variáveis ---
print()
a = 40
c = 3
r = a * c   # Multiplicação simples
print(r)