while True:
    nome = str(input("Digite seu nome de usuário: "))
    senha = str(input("Digite sua senha: "))
    if senha == nome:
        print("Senha inválida, tente novamente")
    else:
        print("Senha cadastrada com sucesso!")
        break