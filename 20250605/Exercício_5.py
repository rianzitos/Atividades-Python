somaf = 0
somam = 0
while True:
    for i in range(1,6):
        fem = int(input("Em um grupo de 5 pessoas, qual a quantidade de mulheres?: "))
        masc = int(input("E qual a quantidade de homens?: "))       
        for j in range(fem):
            idafem = int(input("Digite a idade das mulheres: "))
            somaf = somaf + idafem
        for k in range(masc):
            idamasc = int(input("Digite a idade dos homens: "))
            somam = somam + idamasc
        break
    if somaf == 0:
        mediaf = somaf 
    else:
        mediaf = somaf / fem
    if somam == 0:
        mediam = somam
    else:
        mediam = somam / masc
    idt = somaf + somam
    somat = masc+ fem
    if somat > 0:
        mediag = idt / somat

    print(f"A média das mulheres é de {mediaf}")    
    print(f"A média dos homens é de {mediam}")
    print(f"A média do grupo é de {mediag}")
    break