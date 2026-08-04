contatos = {}

while True:
    chave = input("Digite o nome do contato: ")
    valor = int(input("Digite o telefone do contato: "))
    valor1 = input("Digite o email do contato")
    contatos[chave] = [valor, valor1]
    res = input("Deseja continuar cadastrando? (Digite 'fim' para encerrar e visualizar os contatos)")
    if res == 'fim':
        break

for chave, (valor, valor1) in contatos.items():
    print(f"Nome: {chave} | Telefone: {valor} | E-mail: {valor1}")