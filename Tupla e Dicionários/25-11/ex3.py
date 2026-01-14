def chave_maior_valor(dicionario_notas):
    validador = True
    for chave, valor in dicionario_notas.items():
        if validador:
            maior_chave = chave
            maior_valor = valor
            validador = False
        elif valor > maior_valor:
            maior_chave = chave
            maior_valor = valor
    return maior_chave


dicionario_notas = {
"Aluno1": 5398,
"Aluno2": 578,
"Aluno3": 2485,
"Aluno4": 4200
}

chave_maior = chave_maior_valor(dicionario_notas)

print("Dicionário de notas:", dicionario_notas)
print("Chave associada ao maior valor:", chave_maior)