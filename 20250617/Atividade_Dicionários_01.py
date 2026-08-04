palavra = {"Mundo": "World",
       "Maçã": "Apple",
       "Café": "Coffee",
       "Cadeira": "Chair",
       "Gato": "Cat"}

plv = input("Digite uma palavra que tenha no dicionário para eu lhe mostrar a tradução em inglês: ")
if plv in palavra:
    print(f"A palavra {plv} em inglês fica {palavra[plv]}")
    exit()
else:
    print("A palavra não está no dicionário")