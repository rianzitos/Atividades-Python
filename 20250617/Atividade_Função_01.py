import math
def soma(n1,n2):
    soma = n1 + n2
    return soma
def subtracao(n1,n2):
    sub = n1 - n2
    return sub
def multiplicação (n1,n2): 
    mult = n1*n2
    return mult
def divisao(n1,n2): 
    div = n1/n2
    return div
def resto_divisao(n1,n2): 
    rediv = n1%n2
    return rediv
def valor_inteiro(n1,n2): 
    vint = n1 // n2
    return vint
def raiz_quad(n1, n2): 
    quad = math.sqrt(n1 + n2)
    return quad
def exponencial(n1,n2):
    expo = n1**n2
    return expo
print('Bem-vindo a calculadora')
num1=int(input('Digite o primeiro número: '))
num2=int(input('Digite o segundo número: '))
op = int(input('Digite: \n1 para somar: \n2 para subtrair: \n3 para multiplicar: \n4 para divisão: \n5 para resto da divisão: \n6 para o valor inteiro: \n7 para raiz quadrada: \n8 para exponencial: '))
if op ==1:
    print(f'O valor da soma entre {num1} e {num2} = {soma(num1, num2)}')
elif op ==2:
    print(f'O valor da subtração de {num1} e {num2} = {subtracao(num1, num2)}')
elif op == 3:
    print(f'o valor da multiplicação entre {num1} e {num2} = {multiplicação(num1,num2)}')
elif op == 4:
    print(f'o valor da divisão entre {num1} e {num2} = {divisao (num1,num2)}')
elif op == 5:
    print(f'o valor do resto da divisão entre {num1} e {num2} = {resto_divisao (num1,num2)}')    
elif op == 6:
    print(f'o valor do numero inteiro entre {num1} e {num2} = {valor_inteiro (num1,num2)}')   
elif op == 7:
    print(f'a raiz quadrada de {num1} = {raiz_quad (num1,num2)}') 
elif op == 8:
    print(f'a exponencial de {num1} e {num2}= {exponencial (num1,num2)}') 
else:
    print('comando invalido!')