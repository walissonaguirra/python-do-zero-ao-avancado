"""
Aula 10 - Números Aleatórios com Módulo random
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- random.randint(a, b) → inteiro aleatório entre a e b (inclusive)
- random.random() → float aleatório entre 0.0 e 1.0
- random.uniform(a, b) → float aleatório entre a e b
- random.choice(seq) → seleciona 1 elemento aleatório de uma sequência
- random.sample(seq, k) → seleciona k elementos aleatórios sem repetição
"""

import random

# --- randint(a, b) ---
# Gera um número inteiro aleatório entre a e b (ambos inclusivos)
v = random.randint(1, 20)
print(v)

# --- random() ---
# Gera um float aleatório entre 0.0 (inclusive) e 1.0 (exclusive)
v = random.random()
print(f'Random: {round(v * 10, 2)} - {v}')   # round() arredonda para 2 casas decimais

# --- uniform(a, b) ---
# Gera um float aleatório entre a e b (inclusive)
v = random.uniform(1, 100)
print(f'Uniform: {v:.2f}')

# --- choice() e sample() ---
l = range(1, 30, 3)        # Sequência: 1, 4, 7, 10, 13, 16, 19, 22, 25, 28

# choice() → seleciona 1 elemento aleatório da sequência
n = random.choice(l)
print(n)

# sample() → seleciona k elementos aleatórios (sem repetição)
n = random.sample(l, 3)    # Retorna uma lista com 3 elementos aleatórios
print(n)
