n = int(input("Digite quantos número inteiros terão na lista: "))
lista = []

for i in range (n):
    valor = int(input(f"Digite o {i}° número inteiro positivo ou negativo: "))
    lista.append(valor)

print("Elementos na ordem inversa:")
for i in range(len(lista) - 1, -1, -1):
    print(lista[i])