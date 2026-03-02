from math import ceil, floor

# Informações do usuário
a = float(input("Digite um valor(EX: 3.456): "))
b = float(input("Digite outro valor(Ex: 7.890): "))

# numeros inteiros
piso_a = floor(a) # Retorna o maior valor interio
teto_a = ceil(a) # Retorna o menor valor inteiro

piso_b = floor(b)
teto_b = ceil(b)

print("Resultado")
print("a = ", a)
print("Piso de a = ", piso_a)
print("Teto de a = ", teto_a)
print("b = ", b)
print("Piso de b = ", piso_b)
print("Teto de b = ", teto_b)
