def calcular_fatorial (x):
    if x == 1 or x == 0:
        return 1
    else:
        return x * calcular_fatorial (x- 1)

num = int(input("Digite o número para calcular o fatorial: "))
print(calcular_fatorial(num))