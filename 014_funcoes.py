# Funções

def hi():
    print('Hello')

hi()

# Função com argumentos
def soma(a, b):
    print(a + b)

soma(1, 10)


def mult(x, y):
    return x * y

c = mult(2, 4)
print(c)


def show(num=10, c='$$'):
    for i in range(1, num):
        print(i, c, sep='', end='')

show(5, ' -- ')
show(c=' // ')