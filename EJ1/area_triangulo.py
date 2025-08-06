from vectores import *

"""El área de un triangulo con lados A, B y C es la mitad de la norma del producto vectorial de AB y AC"""
def calcular_area_triangulo(x1, y1, z1, x2, y2, z2, x3, y3, z3):
    
    """Armo los vectores AB y AC"""
    x4, y4, z4 = diferencia(x1, y1, z1, x2, y2, z2)
    x5, y5, z5 = diferencia(x1, y1, z1, x3, y3, z3)

    """Hago el producto vectorial de AB y AC"""
    x6, y6, z6 = hacer_prod_vect(x4, y4, z4, x5, y5, z5)

    """Hago la norma"""
    Norma = norma(x6, y6, z6)

    """Divido la norma por 2 para tener el área del triangulo"""
    Area = Norma/2

    return Area

assert(calcular_area_triangulo(5, 8, -1, -2, 3, 4, -3, 3, 0) == 19.45507645834372)
assert(calcular_area_triangulo(6, 9, 3, -4, -2, 1, 3, 8, 2) == 12.509996003196804)
assert(calcular_area_triangulo(29,32,-47,-5,10,-23,38,29,12) == 1277.7284531542687)

