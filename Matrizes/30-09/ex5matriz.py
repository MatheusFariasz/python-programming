qtd = int(input("Digite o número de linhas e colunas (m x m) da matriz: "))
colunas = qtd
linhas = qtd
matriz = []
matriz2 = []

print("Para a primeira matriz:")
for i in range(linhas):
    matriz.append([])
    for j in range(colunas):
        x = int(input(f"Informe o número: [{i}][{j}]: "))
        matriz[i].append(x)

for i in range(linhas):
    for j in range(colunas):
            print(matriz[i][j], end=' ')
    print()
i = 0
j = 0
colunas = qtd
colunas = linhas

print("Para a segunda matriz:")
for i in range(linhas):
    matriz.append([])
    for j in range(colunas):
        x = int(input(f"Informe o número: [{i}][{j}]: "))
        matriz[i].append(x)

for i in range(linhas):
    for j in range(colunas):
            print(matriz2[i][j], end=' ')
    print()