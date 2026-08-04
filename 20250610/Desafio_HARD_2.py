result = 0
contcor = 0
conterros = 0
num = int(input("Digite um número de 1 a 10 que deseja aprender a tabuada: "))
for i in range(1, 11, 1):
    res = int(input(f"Quanto é {num} x {i}: "))
    result = num * i
    if res == result:
        print("Correto!")
        contcor = contcor + 1
    else:
        print(f"Que pena, você errou, o valor correto é {result}.")
        conterros = conterros + 1
    print(f"Você acertou {contcor}, e errou {conterros}")