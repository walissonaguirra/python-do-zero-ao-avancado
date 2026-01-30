# num = 1

# while (num <= 10):
#     print(num)
#     num += 1

# print("End")

name = None

while True:
    print("Digite seu nome, ou x para parar:")
    name = input()

    if name == "x" or name == "X":
        break
    
    print(f"Bem-vindo, {name}")

print('Até logo!')
        