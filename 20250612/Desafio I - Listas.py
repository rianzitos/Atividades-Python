lista = []
lista2 = []
lista3 = []
soma = 0
while True:
    num = int(input("Digite um número (digite 0 para sair): "))
    if num == 0:
        break
    lista.append(num)
    lista.sort()
    soma += num
for i in lista:
    if i %2==0:
        lista3.append(i)
        lista3.sort()
    else:
        lista2.append(i)
        lista2.sort()
print(f"A lista completa é {lista}")
print(f"Os números pares da lista é {lista3}")
print(f"Os valores ímpares da lista é {lista2}")
print(f"A soma dos valores da lista é de {soma}")