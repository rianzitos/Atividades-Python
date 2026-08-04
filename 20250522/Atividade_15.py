nome = input("Qual o seu nome? ")
idade = int(input("Qual sua idade? "))
chn = str(input("Você tem carteira? (s/n)"))
veiculo = str(input("Você possúi veículo? (s/n)"))


if idade >= 18:
    if chn == "s":
        if veiculo == "s":
            print("Você pode dirigir")
        else:
            print("Precisa comprar um carro")
    else:
        print("Precisa tirar habilitação")
else:
    print("Muito jovem para dirigir")
