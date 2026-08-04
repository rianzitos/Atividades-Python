import math
def bhaskara(n1,n2,n3):
    delta = (n2^2) - (4*n1*n3)
    if delta < 0:
        return print("Não existem raízes para essa equação.")
    else:
        x1 = -n2 + (delta**0.5)/2
        x2 = -n2 - (delta**0.5)/2
        return print(f"O resultado da equação do segundo grau é de x1= {x1} e x2= {x2}")

def area(n):
    area = n**2
    return area

def volume(a):
    volume = a**3
    return volume

def menu():
    print("Bem-vindo ao menu:")
    print("1. Calcular Bhaskara")
    print("2. Calcular Área do Quadrado")
    print("3. Calcular Volume do Cubo")
    print("4. Sair")
    opcao = input("Escolha uma opção: ")
    return opcao

    
while True:
    opcao = menu()    
    if opcao == "1":
        n1 = int(input("Digite o valor de 'a': "))
        if n1 == 0:
            print("Não é equação do segundo grau")
        else:
            n2 = int(input("Digite o valor de 'b': "))
            n3 = int(input("Digite o valor de 'c': "))
            bhaskara(n1,n2,n3)
    elif opcao == "2":
        n = int(input("Digite o valor do lado do quadrado: "))
        print(f"O valor da área do quadrado é de: {area(n)}")
    elif opcao == "3":
        a = int(input("Digite o valor do lado do cubo: "))
        print(f"O valor do volume do cubo é de : {volume(a)}")
    elif opcao == "4":
        print("Saindo do programa...")
        break
    elif opcao != 1 and 2 and 3 and 4:
        print("     " *10)
        print("Comando inválido")
        print("Tente novamente")
        print("     "*10)