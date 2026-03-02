"""
a = (b *(a // b)) + (a % b)
"""

# Informação do usuário
a = float(input("Digite um valor inteiro:(Ex:5.0 ) "))
b = float(input("Digite outro valor inteiro:(Ex:5 ) "))


# Fazendo a divisão
divisao_interio = a // b
# Fazendo o resto da divisão
resto_divisao = a % b
# Fazendo a divisão
resultado = a / b

# Imprimido o resultado
print("a = ", a)
print("b = ", b)
print("Resultado a / b é resultado = ")
print("Resultado da divisão de a e b = ", divisao_interio)
print("Resultado do resto de a e b = ", resto_divisao)
