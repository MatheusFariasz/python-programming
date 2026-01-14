def montar (linhas, colunas, meio):
    matriz = []
    for i in range(linhas):
        matriz.append([])
        for j in range(colunas):
            numero = int(input(f"Digite os números nos seus devidos indices {i} {j}: "))
            matriz[i].append(numero)

    if linhas % 2 == 0:
        return matriz
    else: 
        for i in range(linhas):
            x = matriz[i][meio]
            matriz[i][meio] = matriz[meio][i]
            matriz[meio][i] = x
        return matriz
#Programa principal

linhas = int(input("Digite quantas linhas e colunas MxM terá a matriz: "))
colunas = linhas
meio = linhas // 2
mat = montar(linhas, colunas, meio)

for i in range(linhas):
    for j in range(colunas):
            print(mat[i][j], end=" ")
    print()
