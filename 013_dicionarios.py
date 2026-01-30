"""
Aula 13 - Dicionários em Python
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Criação de dicionários com pares chave: valor
- Acesso a valores por chave usando colchetes []
- Iteração sobre valores com .values()
- Iteração sobre pares chave-valor com .items()
- Desempacotamento de chave e valor no laço for

Dicionários são MUTÁVEIS e armazenam dados em pares chave: valor
As chaves devem ser únicas e imutáveis (str, int, tupla)
"""

# --- Criação de dicionário ---
# Usa chaves {} com pares chave: valor separados por vírgula
el = {
    'Z': 3,               # Chave 'Z', valor 3 (número atômico)
    'name': 'Lítio',      # Chave 'name', valor 'Lítio'
    'dencity': 0.534      # Chave 'dencity', valor 0.534
}

# --- Acesso a valores ---
print(el)                  # Imprime o dicionário completo
print(el['name'])          # Acessa o valor da chave 'name' → 'Lítio'

# --- Iteração sobre valores ---
# .values() retorna apenas os valores do dicionário
for i in el.values():
    print(f'v: {i}')

# --- Iteração sobre chaves e valores ---
# .items() retorna tuplas (chave, valor) que podem ser desempacotadas
for key, value in el.items():
    print(f'key: {key} - value: {value}')