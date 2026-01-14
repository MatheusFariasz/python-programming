texto = int(input("Quantas pessoas a serem listadas?: "))
lista = []
i = 0
maior = True
for i in range(texto):
    altura = float(input("Digite a altura da pessoa: "))
    lista.append(altura)
    i += 1
print(lista)

for i in range(len(lista)):
    if i is True:
        print(f"Posição {i}: {lista[i]}")
