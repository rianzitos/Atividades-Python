altura = float(input("Informe a altura em cm: "))
largura = float(input("Informe a largura em cm: "))
comprimento = float(input("Informe o comprimento em cm: "))
cmd = float(input("Informe o consumo médio diário em litros: "))

volume = altura * largura * comprimento
vl = volume/1000
adr = vl/cmd



print(f"A autonomia do reservatório em dias é de {adr:.2f}")

if adr < 2:
    print("O consumo é elevado")
elif adr >= 2  and adr<= 7:
    print("O consumo é moderado")
elif adr > 7:
    print("O consumo é reduzido")