from math import pow

# Informação do usuário
print("---Potência---")
a = float(input("Digite o primeiro valor: "))
b = float(input("Digite o segundo valor: "))

# Calculando
a_quadrado = pow(a, 2)
a_cubo = pow(a, 3)
a_quarta = pow(a, 4)
a__elevado_b = pow(a, b)

# Imprimindo resultado
print("---Resultado---")
print("Valor do 'a' =", a)
print("Valor do 'b' ", b)
print("O 'a' ao quadrado = ", a_quadrado)
print("O 'a' ao cubo = ", a_cubo)
print("O 'a' a quarta = ", a_quarta)
print("O 'a' elevado = ", a__elevado_b)
