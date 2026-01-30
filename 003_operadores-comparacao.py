"""
Aula 03 - Operadores de Comparação em Python
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Operadores de comparação (==, !=, >, <, >=, <=)
- Todos retornam um valor booleano (True ou False)
- Utilizados em estruturas condicionais e laços de repetição
"""

# --- Tabela de operadores de comparação ---
# Operador      Operação              Exemplo
# ==            Igual a               10 == 5 → False
# !=            Diferente de          10 != 5 → True
# >             Maior que             10 > 5  → True
# <             Menor que             10 < 5  → False
# >=            Maior ou igual a      10 >= 5 → True
# <=            Menor ou igual a      10 <= 5 → False

a = 10
b = 5

print("a", a)
print("b", b)
print("a == b", a == b)    # False - 10 não é igual a 5
print("a != b", a != b)    # True  - 10 é diferente de 5
print("a > b", a > b)      # True  - 10 é maior que 5
print("a < b", a < b)      # False - 10 não é menor que 5
print("a >= b", a >= b)    # True  - 10 é maior ou igual a 5
print("b <= a", a <= b)    # False - 10 não é menor ou igual a 5