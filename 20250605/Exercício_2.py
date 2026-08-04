vogais = ["A", "E", "I", "O", "U"]
frase = str(input("Digite uma frase: ")).upper()
cont = 0
for letra in frase:
    if letra in vogais:
        cont = cont + 1
print(f"Sua frase tem {cont} vogais")