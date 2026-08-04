from datetime import datetime
import os
nome = {}

def menu(): 
    print("========== Sistema de presença ==========")
    print("[1] Registrar presença")
    print("[2] Consultar lista de presença")
    print("[0] Sair")
    print("="*41)
def pre(): 
    agora = datetime.now()
    pr = "Presença"
    n = (input("Digite o nome para marcar presença: "))
    nome[n] = pr
    with open(arquivo, "a")as doc:
        doc.write(f"{n} : {pr} : {agora.strftime('%d/%m/%Y, %H:%M:%S')}\n")
def listp(): 
    with open(arquivo, "r")as ldoc:
        conte = ldoc.read()
        print(conte)
        total = len(nome)
        print(f"Total de presentes: {total}\n")

arquivo = "lista de presença.txt"
while True:
    menu()
    res = str(input("O que você deseja acessar?: "))
    if res == "0":
        break
    if res == "1":
        os.system("cls")
        pre()
    if res == "2":
        os.system("cls")
        listp()
