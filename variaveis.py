# Declaração de variaveis

name = "Walisson Aguirra"
bio, age = "Sou dev backend", 26
working = True
height = 1.79

print(name, bio, age, "\n")

# Função type()
print("Tipos primitivos em Python:")
print(type(name))
print(type(age))
print(type(working))
print(type(height))

print("\nExtra:")
print(type(1+2j))

# Função isinstance()
a = 10
b = "Dez"
print()
print("a, int", isinstance(a, int))
print("b, str", isinstance(b, str))
print("b, float", isinstance(b, float))
print("a, (str, bool)", isinstance(a, (str, bool)))
print("b, (int, str)", isinstance(b, (int, str)))

print()
a = 40
c = 3
r = a * c
print(r)