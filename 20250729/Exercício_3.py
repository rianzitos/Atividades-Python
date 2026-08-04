nome_do_arquivo = "20250729\\nomes.txt"
arquivo = "20250729\\copia.txt"
with open(nome_do_arquivo, "r") as arqui:
    nome = arqui.read()
with open(arquivo, "a") as copy:
    copy.write(nome)
    print(copy)