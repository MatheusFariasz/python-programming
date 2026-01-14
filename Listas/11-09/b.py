soma = 0
i = 1
d = 8
lista = []
lista2 = []
while i < d:
    temperatura = float(input(f"Digite a temperatura {i}: "))
    lista.append(temperatura)
    i += 1

for i in range (len(lista)):
    soma += lista[i]

media = soma / 7
print(f"A média das temperaturas é: {media}")

for i in range (len(lista)):
    if lista[i] > media:
        lista2.append(lista[i])

qtd_temp = len(lista2)
print(f"Foram {qtd_temp} temperaturas a cima da média e elas são: {lista2}")