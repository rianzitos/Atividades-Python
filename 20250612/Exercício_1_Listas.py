lista = []
mult = 1
soma = 0
while True:
    num = int(input("Digite um número (digite 0 para sair, ver a multiplicação e a soma): "))
    if num == 0:
        break
    lista.append(num)
    soma += num
    print(f"A lista é {lista}")
    lista.sort()
    print(f"O menor número da lista é {lista[0]}")
    lista.reverse()
    print(f"O maior número da lista é {lista[0]}")
for i in lista:
    mult*= i
print(f"A multiplicação dos valores é {mult}")
print(f"A soma dos valores é {soma}")