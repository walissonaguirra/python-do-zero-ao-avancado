n1 = (5,7,8,6,9)
n2 = (3,3,3,3)
s = n1 + n2

print(s[2])
print(s[:4])
print(s[-1])

print(s)

print('len:', len(s))
print('sorted:', sorted(s))
print('sorted:', sorted(s, reverse=True))
print('sum:', sum(s))
print('min:', min(s))
print('max:', max(s))

print(9 in s)

l = list(s)
t = tuple(l)

print(l, t, sep='\n')