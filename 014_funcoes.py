"""
Aula 14 - Funções em Python
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Definição de funções com def
- Funções sem parâmetros e sem retorno
- Funções com parâmetros (argumentos)
- Retorno de valores com return
- Parâmetros com valor padrão (default)
- Chamada com argumentos nomeados (keyword arguments)
"""

# --- Função simples (sem parâmetros, sem retorno) ---
def hi():
    print('Hello')

hi()    # Chamada da função

# --- Função com parâmetros ---
def soma(a, b):
    print(a + b)

soma(1, 10)    # Passa 1 e 10 como argumentos → imprime 11

# --- Função com retorno ---
# return devolve um valor para quem chamou a função
def mult(x, y):
    return x * y

c = mult(2, 4)   # c recebe o valor retornado (8)
print(c)

# --- Função com parâmetros padrão (default) ---
# Se o argumento não for passado, usa o valor padrão
def show(num=10, c='$$'):
    for i in range(1, num):
        print(i, c, sep='', end='')

show(5, ' -- ')     # Passa ambos: num=5, c=' -- '
show(c=' // ')      # Usa num padrão (10), passa c=' // ' como argumento nomeado