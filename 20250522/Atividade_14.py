nome = input("Qual o seu nome? ")
nota = int(input("Qual a sua nota? "))

if nota == 10:
    print("Excelente nota, está de parabéns!")
elif nota >= 9:
    print("Nota muito boa")
elif nota >= 7:
    print("Boa nota")
elif nota >= 5:
    print("Regular")
else:
    print("Está reprovado!")
