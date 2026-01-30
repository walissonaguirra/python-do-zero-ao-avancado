"""
Aula 11 - Listas em Python
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Criação e concatenação de listas
- Indexação (positiva e negativa) e fatiamento (slicing)
- Modificação de elementos (listas são mutáveis)
- Funções built-in: len(), sorted(), sum(), min(), max()
- Métodos de lista: pop(), append(), insert()
- Operador 'in' para verificar pertencimento

Listas são MUTÁVEIS (podem ser alteradas após criação)
"""

# --- Criação e concatenação ---
n1 = [5, 7, 8, 6, 9]
n2 = [3, 3, 3, 3]
s = n1 + n2             # Concatena as duas listas → [5, 7, 8, 6, 9, 3, 3, 3, 3]

# --- Indexação e fatiamento (slicing) ---
print(s[2])     # Índice 2 → 8 (indexação começa em 0)
print(s[:4])    # Do início até índice 3 → [5, 7, 8, 6]
print(s[-1])    # Último elemento → 3 (índice negativo conta de trás para frente)

# --- Modificação de elementos ---
s[0] = 3        # Listas são mutáveis: podemos alterar valores por índice
s[1] = 3
print(s)

# --- Funções built-in para listas ---
print('len:', len(s))                      # Quantidade de elementos
print('sorted:', sorted(s))               # Retorna nova lista ordenada (crescente)
print('sorted:', sorted(s, reverse=True)) # Retorna nova lista ordenada (decrescente)
print('sum:', sum(s))                      # Soma de todos os elementos
print('min:', min(s))                      # Menor valor
print('max:', max(s))                      # Maior valor

# --- Métodos de lista ---
s.pop()         # Remove e retorna o último elemento
s.pop(3)        # Remove e retorna o elemento no índice 3
s.append(100)   # Adiciona 100 ao final da lista
s.insert(4, 200)  # Insere 200 na posição 4 (desloca os demais)
print(s)

# --- Operador 'in' ---
print(9 in s)   # Verifica se 9 está na lista → True ou False