def funcao (x, y):
    if x[-1] == y:
        return funcao(x[:-1], y)
    else:
        return funcao(x[:-1], y) + x[-1]

validador = True
lista1 = []    
while validador == True:
    elemento = input("Digite o elemento para lista: ")
    if len(lista1) == 2:
        validador = False
    lista1.append(elemento)

outro_elemento = input("Digite outro elemento: ")

print(funcao(lista1[0], outro_elemento))