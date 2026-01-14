def potencia (x, y):
    if not x:  # Caso base: se a lista x estiver vazia, retorna uma lista vazia
        return []
    if x[0] in y:  # Se o primeiro elemento de x estiver em y, ignorá-lo
        return potencia(x[1:], y)  # Recursão com o restante de x
    else:
        return [x[0]] + potencia(x[1:], y) # Manter o elemento e continuar a recursão


validador = True
lista1 = []
lista2 = []    
while validador == True:
    numero = int(input("Digite o número para a lista 1: "))
    if numero < 0:
        validador = False
    lista1.append(numero)
validador = True
while validador == True:
    numero = int(input("Digite o número para a lista 2: "))
    if numero < 0:
        validador = False
    lista2.append(numero)
    

print(potencia(lista1, lista2))