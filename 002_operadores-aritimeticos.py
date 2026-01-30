"""
Aula 02 - Operadores Aritméticos em Python
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Operadores aritméticos básicos (+, -, *, /)
- Divisão inteira (//) - retorna apenas a parte inteira do resultado
- Módulo (%) - retorna o resto da divisão
- Potenciação (**) - eleva um número a uma potência
"""

# --- Tabela de operadores aritméticos ---
# Operador      Operação            Exemplo
# +             Soma                10 + 5 = 15
# -             Subtração           10 - 5 = 5
# *             Multiplicação       10 * 5 = 50
# /             Divisão real        10 / 5 = 2.0 (sempre retorna float)
# //            Divisão inteira     10 // 3 = 3 (descarta a parte decimal)
# %             Módulo (MOD)        10 % 3 = 1 (resto da divisão)
# **            Potenciação         10 ** 5 = 100000

a = 10
b = 5

print("a", a)
print("b", b)
print("a + b", a + b)      # Soma: 15
print("a - b", a - b)      # Subtração: 5
print("a / b", a / b)      # Divisão real: 2.0
print("a // b", a // b)    # Divisão inteira: 2
print("a % b", a % b)      # Módulo (resto): 0
print("b ** a", a ** b)    # Potenciação: 100000