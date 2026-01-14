i = 1
d = 8
lista = []
while i < d:
    temperatura = float(input(f"Digite a temperatura {i}: "))
    lista.append(temperatura)
    i += 1
i = 0
soma = 0
for i in range(len(lista)):
    soma += lista[i]
media = soma / d
while i < d:
    if lista[i] > media:
        print(lista[i])
    i += 1