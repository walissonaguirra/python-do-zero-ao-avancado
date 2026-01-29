# Simples, Compost, Encadeado

n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))

med = (n1 + n2) / 2

if (med >= 7):
    print("Resoltado: Aprovado!") 
    print("Parabéns!")
elif (med >= 5):
    print("Você está de recuperação")
else:
    print("Aluno reprovado...")

print("Sua média é {}".format(med))
