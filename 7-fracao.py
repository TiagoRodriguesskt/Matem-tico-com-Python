from fractions import Fraction

# a = Fraction(1, 4)
# b = Fraction(2, 3)

numerador = Fraction(input("Digite a primeira fração: (Ex:1/4) "))
denominador = Fraction(input("Digite a segunda fração: (Ex:2/3) "))


soma = numerador + denominador
subtracao = numerador - denominador
multiplcacao = numerador * denominador
divisao = numerador / denominador

print("A sua primeira fração é ", numerador)
print("A sua segunda fração é ", denominador)
print("O soma da sua fração é ", soma)
print("A subtração da sua fração é ", subtracao)
print("A subtração da sua fração é ", multiplcacao)
print("A divisão da sua fração é ", divisao)
