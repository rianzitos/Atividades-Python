lista = []
lista2 = []
lista3 = []
while True:
    num = int(input("Digite um número (digite 0 para sair): "))
    if num == 0:
        break
    lista.append(num)
for i in lista:
    if lista.count(i) > 1:
        lista3.append(i)
        lista3.sort()
    else:
        lista2.append(i)
        lista2.sort()

print(f"A lista completa é: {lista}")
print(f"A lista dos números que não se repetem é: {lista3}")
print(f"A lista dos números que se repetem é: {lista2}")