#funcao soma
def soma (n1,n2):
    soma = n1+n2
    return soma
#funcao subtracao
def subtracao(n1,n2):
    sub = n1-n2
    return sub
#funcao multiplicacao
def multiplicacao(n1,n2):
    mult = n1*n2
    return mult

#funçao divisao
def divisao (n1,n2):
    divisao = n1/n2
    return divisao

def resto_divisao(n1,n2):
    divisao = n1%n2
    return divisao

def inteiro_divisao(n1,n2):
    divisao = n1//n2
    return divisao
#raiz quadrada
import math
def raiz_quadrada(n1,n2):
    raiz_quadrada = math.sqrt(n1+n2)
    return raiz_quadrada
    
    #exponenciacao
def exponencial(n1,n2):
    exponencial =n1**n2
    return exponencial


#codigo principal
print('bem vindo a calculadora')
num1=int(input('digite o primeiro numero: '))
num2=int(input('digite o segundo numero: '))
op = int(input(' digite 1 para  somar, 2 para subtrair, 3 para multiplicacao ,\n' \
' 4 para divisao, 5 para resto de divisao,6 para inteiro de divisao, 7 para exponenciacao '))
if op ==1:
    print(f'o valor de soma {num1} + {num2} = {soma(num1,num2)}')
elif op ==2:
    print(f'o valor da subtracao {num1}-{num2}={subtracao(num1,num2)}')
elif op ==3:
    print(f'o valor da multiplicaçao {num1}*{num2}={multiplicacao(num1,num2)}')
elif op ==4:
    print(f'o valor da divisao {num1}/{num2}={divisao(num1,num2)}')
elif op ==5:
    print(f'o valor do resto da divisao {num1}%{num2}={resto_divisao(num1,num2)}')
elif op ==6:
    print(f'o valor inteiro da divisão {num1}//{num2}={inteiro_divisao(num1,num2)}')
elif op ==7:
        print(f' o valor da raiz quadrada √{num1}+{num2}={raiz_quadrada(num1,num2)}')
elif op ==8:
    print(f' o valor da exponenciacao {num1}**{num2}={exponencial(num1,num2)}')

else:
    print('comando invalido')
