nome_do_arquivo = "20250729\\nomes.txt"
for i in range(3):
    n = str(input("Escreva um nome: "))
    with open(nome_do_arquivo, "a") as arquivo:
        arquivo.write(n+"\n")
