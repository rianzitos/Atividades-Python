vogais = ["A", "E", "I", "O"]
consoantes = ["B", "C", "Ç", "D", "F", "G", "H", "J", "k", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Y", "Z"]
letra = str(input("Digite uma letra: ")).upper()
if letra in vogais:
    print("É uma vogal")
elif letra in consoantes:
    print("É uma consoante")
else:
    print("É um símbolo")