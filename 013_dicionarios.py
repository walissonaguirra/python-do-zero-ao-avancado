# Dicionarios

el = {
    'Z': 3,
    'name': 'Lítio',
    'dencity': 0.534
}

print(el)
print(el['name'])

for i in el.values():
    print(f'v: {i}')

for key, value in el.items():
    print(f'key: {key} - value: {value}')