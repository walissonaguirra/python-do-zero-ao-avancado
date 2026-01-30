"""
Aula 05 - Desvios Condicionais em Python (if, elif, else)
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Condicional simples (if)
- Condicional composta (if/else)
- Condicional encadeada (if/elif/else)
- Entrada de dados com input() e conversão com float()
- Formatação de string com .format()
"""

# --- Condicional Encadeada (if / elif / else) ---
# Lê duas notas do usuário e calcula a média
n1 = float(input('Digite a primeira nota: '))   # input() retorna str; float() converte para decimal
n2 = float(input('Digite a segunda nota: '))

med = (n1 + n2) / 2

# Avaliação encadeada: testa condições em sequência
if (med >= 7):                          # Se a média for >= 7 → Aprovado
    print("Resoltado: Aprovado!")
    print("Parabéns!")
elif (med >= 5):                        # Senão, se a média for >= 5 → Recuperação
    print("Você está de recuperação")
else:                                   # Caso contrário → Reprovado
    print("Aluno reprovado...")

# Exibe a média usando .format() para inserir o valor na string
print("Sua média é {}".format(med))
