def calcular_medias(notas_alunos):
    for chave in notas_alunos:
        soma = 0
        i = 0
        for valor in notas_alunos[chave]:
            soma += valor
            i += 1
        media = soma/i
        notas_alunos[chave] = media

    return notas_alunos


notas_alunos = {
"Aluno1": [90, 85, 88],
"Aluno2": [78, 92, 87],
"Aluno3": [85, 90, 79]
}

print("Notas por aluno:", notas_alunos)

medias_alunos = calcular_medias(notas_alunos)

print("Médias por aluno:", medias_alunos) 