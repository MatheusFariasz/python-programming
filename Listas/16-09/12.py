n = int(input("Digite quantos número inteiros terão na lista: "))
lista = []

for i in range (n):
    num = int(input("Digite os números: "))
    lista.append(num)

x = int(input("Digite o número inteiro que será removido: "))

remove = False
for i in lista:
    if i == x and remove == False:
        del lista[i]
        remove = True

print(f"A lista ficou: {lista}")
