import random

v = random.randint(1, 20)

print(v)

v = random.random()

print(f'Random: {round(v * 10, 2)} - {v}')

v = random.uniform(1, 100)

print(f'Uniform: {v:.2f}')

l = range(1, 30, 3)

n = random.choice(l)
print(n)

n = random.sample(l, 3)
print(n)
