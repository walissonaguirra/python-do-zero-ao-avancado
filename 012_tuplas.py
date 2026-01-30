"""
Aula 12 - Tuplas em Python
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Criação e concatenação de tuplas
- Indexação e fatiamento (mesmo que listas)
- Funções built-in: len(), sorted(), sum(), min(), max()
- Conversão entre lista e tupla: list() e tuple()
- Operador 'in' para verificar pertencimento

Tuplas são IMUTÁVEIS (não podem ser alteradas após criação)
Diferença principal para listas: usam () ao invés de [] e não permitem modificação
"""

# --- Criação e concatenação ---
n1 = (5, 7, 8, 6, 9)    # Tupla usa parênteses ()
n2 = (3, 3, 3, 3)
s = n1 + n2               # Concatenação cria uma nova tupla

# --- Indexação e fatiamento (igual a listas) ---
print(s[2])     # Índice 2 → 8
print(s[:4])    # Primeiros 4 elementos → (5, 7, 8, 6)
print(s[-1])    # Último elemento → 3

print(s)

# --- Funções built-in (mesmas das listas) ---
print('len:', len(s))                      # Quantidade de elementos
print('sorted:', sorted(s))               # Retorna lista ordenada (não tupla!)
print('sorted:', sorted(s, reverse=True)) # Retorna lista ordenada decrescente
print('sum:', sum(s))                      # Soma de todos os elementos
print('min:', min(s))                      # Menor valor
print('max:', max(s))                      # Maior valor

# --- Operador 'in' ---
print(9 in s)   # True - 9 está na tupla

# --- Conversão entre tipos ---
l = list(s)     # Converte tupla → lista (para poder modificar)
t = tuple(l)    # Converte lista → tupla (para tornar imutável)

print(l, t, sep='\n')  # sep='\n' separa os argumentos com quebra de linha