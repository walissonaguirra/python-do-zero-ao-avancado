# Lista: representa um sequencia de valores
n1 = [5,7,8,6,9]
n2 = [3,3,3,3]
s = n1 + n2

print(s[2])
print(s[:4])
print(s[-1])

s[0] = 3
s[1] = 3

print(s)

print('len:', len(s))
print('sorted:', sorted(s))
print('sorted:', sorted(s, reverse=True))
print('sum:', sum(s))
print('min:', min(s))
print('max:', max(s))

s.pop()
s.pop(3)
s.append(100)
s.insert(4, 200)
print(s)
print(9 in s)