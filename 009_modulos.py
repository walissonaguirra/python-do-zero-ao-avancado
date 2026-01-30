"""
Aula 09 - Import de Módulos e Gerenciamento de Pacotes (pip)
Curso: Python Completo - Bóson Treinamentos

Conceitos abordados:
- Formas de importar módulos: import, from...import, import...as
- Módulo math (sqrt, pi)
- Importação de módulo personalizado (mod_func)
- Guarda __name__ == '__main__' para execução direta
- Gerenciamento de pacotes com pip (via terminal):
  - pip install pacote
  - pip uninstall pacote
  - pip list
"""

# --- Formas de importar módulos ---

# Forma 1: import módulo (acessa com módulo.função)
# import math
# print(math.pi)
# print(math.sqrt(81))

# Forma 2: from módulo import * (importa tudo - não recomendado, polui o namespace)
# from math import *

# Forma 3: from módulo import função1, função2 (importa apenas o necessário)
from math import sqrt, pi

print(pi)          # 3.141592653589793
print(sqrt(81))    # 9.0

# Forma 4: import módulo as alias (cria um apelido para o módulo)
import math as m

print(m.pi)

# --- Importando módulo personalizado ---
# mod_func.py é um arquivo Python na mesma pasta
import mod_func as mf

# __name__ == '__main__' garante que o código abaixo só executa
# quando este arquivo é rodado diretamente (não quando é importado)
if __name__ == '__main__':
    mf.msg()
    