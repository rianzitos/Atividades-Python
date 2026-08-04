nome_do_arquivo = "20250729\\nomes.txt"
with open(nome_do_arquivo, "r") as arquivo:
    nome = arquivo.readlines()

contador = 1
for i in nome:
    print(f"{contador}: {i}")
    contador+=1