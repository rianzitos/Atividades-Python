nome_do_arquivo = "20250729\\notas.txt"
notas = {}
with open(nome_do_arquivo, "a") as arqui:
    while True:
        nome = str(input("Escreva o nome do aluno: "))
        if nome == "sair":
            break
        nota = str(input("Digite a nota do aluno: "))
        notas[nome] = nota
with open(nome_do_arquivo, "a") as arqui:
        for nome, nota in notas.items():
            arqui.write(f"{nome} = {nota}\n")