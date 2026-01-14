def calcular_potencia (x, y):

    if y == 0:
       return 0
    if y == 1:
        return x
    else:
        return x * calcular_potencia(x, y-1)

num = int(input("Digite o número: "))
pot = int(input("Digite a potência: "))
print(calcular_potencia(num, pot))