# Função lambda
q = lambda x: x**2

for i in range(1,11):
    print(q(i))

par = lambda x, y: x + y

print(par(1, 2))

# Função map()

num = [1,2,3,4,5,6,7,8]
duble = list(map(lambda x: x*2, num))
print(duble)

# Função filter()

is_par = lambda n: n % 2 == 0
n_par = tuple(filter(is_par, num))
print(n_par)

# Função reduce()

from functools import reduce

def mult(x, y):
    return x * y

total = reduce(mult, num)
print(total)