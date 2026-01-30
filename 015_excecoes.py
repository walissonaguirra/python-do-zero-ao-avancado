"""
Aula 15 - Manipulação de Exceções (Tratamento de Erros)
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Bloco try/except para capturar exceções
- Exceção específica: ZeroDivisionError
- Bloco else: executado quando NÃO ocorre exceção
- Outros blocos úteis (não exemplificados aqui):
  - finally: executado SEMPRE, com ou sem exceção
  - raise: lança uma exceção manualmente
  - except Exception as e: captura qualquer exceção e acessa a mensagem
"""

n1 = 10
n2 = 3

# --- try/except/else ---
# try: tenta executar o código que pode gerar erro
# except: executado se ocorrer a exceção especificada
# else: executado se NÃO ocorrer exceção
try:
    r = n1 // n2                         # Divisão inteira (pode gerar ZeroDivisionError se n2=0)
except ZeroDivisionError:                # Captura apenas erro de divisão por zero
    print('Não é possivel dividir por zero')
else:
    print(r)                             # Executado com sucesso → imprime o resultado