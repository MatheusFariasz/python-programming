linhas = int(input("Digite o número de linhas e colunas (m x m) da matriz: "))
colunas = linhas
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

print("-=-=-=-==-=--=--===--==--=-=-==")

for i in range(linhas):
    for j in range(colunas):
        if i == j:
            print(matriz[i][j], end=' ')
