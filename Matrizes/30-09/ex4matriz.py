linhas = int(input("Digite o número de linhas e colunas (m x m) da matriz: "))
colunas = linhas
matriz = []

for i in range(linhas):
    matriz.append([])
    for j in range(colunas):
        if i == j:
            matriz[i].append(1)
        else:
            matriz[i].append(0)

for i in range(linhas):
    for j in range(colunas):
            print(matriz[i][j], end=' ')
    print()