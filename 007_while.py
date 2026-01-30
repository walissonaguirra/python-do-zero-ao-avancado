"""
Aula 07 - Laço de Repetição While em Python
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Laço while com condição numérica (exemplo comentado)
- Laço infinito com while True
- Comando break para interromper o laço
- Entrada de dados interativa com input()
"""

# --- Exemplo básico de while (comentado) ---
# Imprime números de 1 a 10 usando um contador
# num = 1
# while (num <= 10):
#     print(num)
#     num += 1          # Incrementa o contador
# print("End")

# --- Laço infinito com while True e break ---
# O loop roda indefinidamente até que o usuário digite "x"
name = None

while True:
    print("Digite seu nome, ou x para parar:")
    name = input()

    if name == "x" or name == "X":  # Condição de saída
        break                        # Interrompe o laço imediatamente

    print(f"Bem-vindo, {name}")

print('Até logo!')
        