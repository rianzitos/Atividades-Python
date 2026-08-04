opcao = "editar"
match opcao:
    case "novo":
        print("Criar novo arquivo")
    case "abrir":
        print("Abrir arquivo existente")
    case "editar":
        print("Editar arquivo")
    case _:
        print("Opção inválida")
        