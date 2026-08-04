lista = []
while True:
    i = str(input("Digite uma palavra que deseja adicionar na lista: "))
    if i=="0":
        break
    lista.append(i)
print(lista)
p = str(input("Digite a palavra que deseja contar: "))
qnt = lista.count(p)
print(f"A palavra '{p}' apareceu {qnt} vezes")