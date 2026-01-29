# Sintaxe:
# print(Objetos, argumentos)

first_name = "Walisson"
last_name = "Aguirra"
age = 26

msg = 'Olá, meu nome é ' + first_name + ', tenho ' + str(age)
print(msg)
print(first_name, last_name, age)

# remove o \n default da função print
print("item 1", end='')
print("item 2")

msg_formatted = 'Olá, meu nome é {0}, tenho {1}'.format(first_name, age)
print(msg_formatted)


print(f'Olá, meu nome é {first_name}, tenho {age}')

a = 10
b = 5
print(f'O resultado da soma de {a} + {b} é igual á {a+b}')


val = 125.573637
print(f'O valor é {val:.2f}')
print(f'O valor é \'{val:.2f}\'')

print(f'\nNome: \t {first_name} {last_name}')
print(f'Idade: \t {age}')