lista = []
listanova = []
import random
while True:
    plv = str(input("Digite nomes para eu armazenar em uma lista (digite 0 para sair): "))
    if plv == "0":
        break
    lista.append(plv)
print(f"A listou ficou assim: {lista}")
for i in range(len(lista)):    
    sorteado = random.choice(lista)
    print(f"O sorteado foi {sorteado}")
    lista.remove(sorteado)
    print(f"Lista base: {lista}")
    listanova.append(sorteado)
    print(f"Lista dos sorteados: {listanova}")