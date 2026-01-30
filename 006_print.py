"""
Aula 06 - Saída de Dados: função print(), format() e f-strings
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Função print() e seus parâmetros (end, sep)
- Concatenação de strings com operador +
- Formatação com .format() usando índices posicionais
- f-strings (format strings literais) - forma moderna e preferida
- Formatação de números decimais com :.2f
- Caracteres de escape: \\n (nova linha), \\t (tabulação), \\' (aspas)
"""

# --- Sintaxe do print ---
# print(objetos, sep=' ', end='\\n')

first_name = "Walisson"
last_name = "Aguirra"
age = 26

# Concatenação com + (precisa converter tipos não-str com str())
msg = 'Olá, meu nome é ' + first_name + ', tenho ' + str(age)
print(msg)

# print() aceita múltiplos argumentos separados por vírgula (sep padrão é espaço)
print(first_name, last_name, age)

# Parâmetro end='' remove a quebra de linha padrão (\n)
print("item 1", end='')
print("item 2")   # Imprime na mesma linha que "item 1"

# --- Formatação com .format() ---
# {0} e {1} são placeholders posicionais
msg_formatted = 'Olá, meu nome é {0}, tenho {1}'.format(first_name, age)
print(msg_formatted)

# --- f-strings (Python 3.6+) ---
# Permite inserir variáveis e expressões diretamente dentro da string
print(f'Olá, meu nome é {first_name}, tenho {age}')

a = 10
b = 5
print(f'O resultado da soma de {a} + {b} é igual á {a+b}')  # Expressão dentro da f-string

# --- Formatação de números decimais ---
val = 125.573637
print(f'O valor é {val:.2f}')          # :.2f → 2 casas decimais → 125.57
print(f'O valor é \'{val:.2f}\'')      # Aspas escapadas com \"

# --- Caracteres de escape ---
print(f'\nNome: \t {first_name} {last_name}')   # \n = nova linha, \t = tabulação
print(f'Idade: \t {age}')