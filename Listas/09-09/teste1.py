n = 3
s = 0 
notas = []
i = 0
while i < n:
    nota = float(input("Informe a nota: "))
    s = s + nota
    notas.append(nota)
    i += 1
media = s / n
print (media)
i = 0
while i < n:
    if notas[i] < media:
        print("Nota", notas[i], "Abaixo da média")
    i = i + 1
for i in range(len(notas)):
        print(f"Posição {i}: {notas[i]}")
for i in notas:
    print(f"{i},", end= '' )