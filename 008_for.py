"""
Aula 08 - Laço de Repetição For e Função range()
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Laço for iterando sobre listas, strings e tuplas
- Função range(inicio, fim, passo) para gerar sequências numéricas
- Comando continue para pular uma iteração do laço
- range() com passo negativo para contagem regressiva
"""

# --- Iterando sobre uma lista ---
list_items = [2, 6, 7, 8, 23]

for item in list_items:
    print(item)

# --- Iterando sobre caracteres de uma string ---
name = 'Aguirra'

for l in name:      # Cada caractere da string é um item
    print(l)

# --- Função range() ---
# range(inicio, fim) → gera números de 'inicio' até 'fim - 1'
for n in range(1, 11):    # 1 até 10
    print(n)

# range(fim) → gera números de 0 até 'fim - 1'
for n in range(10):       # 0 até 9
    print(n)

# range(inicio, fim, passo) → incrementa de 'passo' em 'passo'
for n in range(2, 20, 2):  # Números pares de 2 a 18
    print(n)

# range() com passo negativo → contagem regressiva
for n in range(20, 2, -1):  # 20 até 3 (decrescente)
    print(n)

# --- Comando continue ---
# Pula a iteração atual e vai para a próxima
names = ('Sara', 'Manu', 'Walisson')   # Tupla

for name in names:
    if name == 'Manu':
        continue    # Pula 'Manu', não executa o print abaixo
    print(name)     # Imprime apenas 'Sara' e 'Walisson'