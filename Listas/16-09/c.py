somapar = 0
somaimpar = 0
listaA = []

for i in range (15):
    num = int(input(f"Digite o {i} número inteiro positivo ou negativo: "))
    listaA.append(num)

for i in listaA:
    if i % 2 == 0:
        somapar = somapar + i
    else:
        somaimpar = somaimpar + i

print(f"A soma dos números impares é: {somaimpar}")
print(f"A soma dos números pares é: {somapar}")