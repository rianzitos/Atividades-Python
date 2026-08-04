maior = 0
menor = 999999
soma = 0
for n in range(1,8):
    numero = int(input("Digite um número: "))
    if numero > maior:
        maior = numero
    if numero < menor:
        menor = numero
    soma = soma + numero
    media = soma/n
print(f"O maior número é {maior}")
print(f"O menor número é {menor}")
print(f"O maior número é {media}")