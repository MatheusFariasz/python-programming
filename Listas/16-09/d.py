n = int(input("Digite quantos número inteiros terão na lista: "))
lista = []

for i in range (n):
    num = int(input("Digite os números: "))
    lista.append(num)

x = int(input("Digite o número inteiro que irá ser verificado: "))

pos = []
achou = False
for i in lista:
    if i == x:
        print(f"O número {x} está na lista.")
        achou = True
for i in range (len(lista)):
    if lista[i] == x:
        print(f"A sua posição é {i}")

if not achou: 
    print(f"O número {x} não está na lista.")
    print("-1")


