linhas = 5
colunas = linhas
m=[[0,1,2,3,4],[0,1,2,3,4],[0,1,2,3,4],[0,1,2,3,4],[0,1,2,3,4]]
m2=[[0,1,2,3,4],[0,1,2,3,4],[0,1,2,3,4],[0,1,2,3,4],[0,1,2,3,4]]

soma = []

for i in range(linhas):
    soma.append([])
    for j in range(colunas):
        mais = (m[i][j] + m2[i][j])
        soma[i].append(mais)

for i in range(linhas):
    for j in range(colunas):
        print (soma[i][j], end=' ')
    print()