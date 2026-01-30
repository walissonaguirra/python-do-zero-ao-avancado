"""
Aula 04 - Operadores Lógicos em Python (AND, OR, NOT)
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Operador AND: retorna True somente se AMBAS as condições forem True
- Operador OR: retorna True se PELO MENOS UMA condição for True
- Operador NOT: inverte o valor booleano (True → False, False → True)
- Conversão de tipo com str() para concatenação de strings
"""

age = 26
height = 1.79

# --- Operador AND ---
# Ambas as condições precisam ser verdadeiras para retornar True
result = (age >= 18) and (height >= 1.70)
print("result: " + str(result))   # True (ambas são verdadeiras)
print()

# --- Operador OR ---
# Basta uma das condições ser verdadeira para retornar True
result = (age >= 18) or (height >= 1.70)
print("result: " + str(result))   # True - str() converte o bool para string (cast)
print()

# --- Operador NOT ---
# Inverte o valor booleano
has_money = False
has_money = not has_money   # not False → True

print("has_money:", has_money)  # True
