alunos = {}
for i in range (3):
    chave = input("Digite o nome do aluno: ")
    valor = int(input("Digite a nota do aluno: "))
    alunos[chave] = valor

for chave, valor in alunos.items():
    print(f"O aluno {chave} tirou a nota {valor}")

soma =sum(alunos.values())

media = soma / 3

print(f"A média da turma foi {media:.2f}")