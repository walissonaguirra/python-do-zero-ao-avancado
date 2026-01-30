"""
Aula 16 - Funções Especiais: lambda, map(), filter(), reduce()
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Funções lambda: funções anônimas de uma linha
  Sintaxe: lambda argumentos: expressão
- map(função, iterável): aplica uma função a cada elemento
- filter(função, iterável): filtra elementos que atendem uma condição
- reduce(função, iterável): reduz o iterável a um único valor acumulado
  (precisa importar de functools)
"""

# --- Função lambda ---
# Funções anônimas (sem nome) definidas em uma única linha
# Sintaxe: lambda parâmetros: expressão_de_retorno
q = lambda x: x**2    # Recebe x, retorna x ao quadrado

for i in range(1, 11):
    print(q(i))         # Imprime 1, 4, 9, 16, ..., 100

# Lambda com múltiplos parâmetros
par = lambda x, y: x + y
print(par(1, 2))        # 3

# --- Função map() ---
# Aplica uma função a CADA elemento de um iterável e retorna um iterator
# Sintaxe: map(função, iterável)
num = [1, 2, 3, 4, 5, 6, 7, 8]
duble = list(map(lambda x: x * 2, num))    # Dobra cada elemento
print(duble)    # [2, 4, 6, 8, 10, 12, 14, 16]

# --- Função filter() ---
# Filtra elementos que retornam True para a função passada
# Sintaxe: filter(função, iterável)
is_par = lambda n: n % 2 == 0               # True se o número for par
n_par = tuple(filter(is_par, num))           # Filtra apenas os pares
print(n_par)    # (2, 4, 6, 8)

# --- Função reduce() ---
# Reduz o iterável a um único valor, aplicando a função acumulativamente
# Sintaxe: reduce(função, iterável)
# Importada de functools (não é built-in)
from functools import reduce

def mult(x, y):
    return x * y

# reduce aplica: mult(1,2)=2 → mult(2,3)=6 → mult(6,4)=24 → ... → resultado final
total = reduce(mult, num)
print(total)    # 40320 (fatorial de 8: 1*2*3*4*5*6*7*8)