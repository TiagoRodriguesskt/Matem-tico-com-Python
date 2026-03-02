"""
(3x^2 + 2x - 1) + (4x^2 - x + 3)
(3x^2 - 2x + 1) - (2x^2 + 4)
"""

from numpy import polyadd, polysub

coeficientes_plo1 = [3, 2, -1]  # 3x^2 +2 - 1
coeficientes_plo2 = [4, -1, 3]  # 4x^2 -x + 3

soma = polyadd(coeficientes_plo1, coeficientes_plo2)
subtracao = polysub(coeficientes_plo1, coeficientes_plo2)

print(soma)
print(subtracao)
