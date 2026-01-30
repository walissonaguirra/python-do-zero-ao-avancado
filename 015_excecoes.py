n1 = 10
n2 = 3

try:
    r = n1 // n2
except ZeroDivisionError:
    print('Não é possivel dividir por zero')
else:
    print(r)