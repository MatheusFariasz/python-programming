n = int(input("Digite quantos número inteiros terão na lista: "))
lista = []

for i in range (n):
    num = int(input("Digite os números: "))
    lista.append(num)

x = int(input("Digite o número inteiro que irá ser verificado: "))

vezes = 0
for i in lista:
    if i == x:
        vezes = vezes + 1
print(f"O número de vezes que o número apareceu é {vezes}")


