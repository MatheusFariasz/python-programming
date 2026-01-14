lista = []
i = 1
m = 11
lidos = 0
while i < m:
    valor = int(input(f"Digite o valor número {i}:"))
    lista.append(valor)
    i += 1
print (f"Os valores lidos são {lista}") #Imprimir todos os valores

i = 1
for i in range(len(lista)):
    lidos = lidos + lista[i]
print(lidos)

pares = []
for i in range(len(lista)):
    if i % 2 == 0:
        pares.append(i)
print(pares)
    