linhas = int(input("Digite o número de linhas da matriz: "))
colunas = int(input("Digite o número de colunas da matriz: "))
matriz = []

for i in range(linhas):
    matriz.append([])
    for j in range(colunas):
        x = int(input(f"Informe o número: [{i}][{j}]: "))
        matriz[i].append(x)

for i in range(linhas):
    for j in range(colunas):
            print(matriz[i][j], end=' ')
    print()