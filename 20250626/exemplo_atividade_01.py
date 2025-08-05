import math

def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b != 0:
        return a / b
    else:
        return "Erro: divisão por zero"

def resto_divisao(a, b):
    if b != 0:
        return a % b
    else:
        return "Erro: divisão por zero"

def divisao_inteira(a, b):
    if b != 0:
        return a // b
    else:
        return "Erro: divisão por zero"

def raiz_quadrada(a):
    if a >= 0:
        return math.sqrt(a)
    else:
        return "Erro: número negativo"
def exponencial(a, b):
    return 

# Programa principal
print("Calculadora com várias funções")
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))

#codigo ´principal














print(f"Soma: {soma(a, b)}")
print(f"Subtração: {subtracao(a, b)}")
print(f"Multiplicação: {multiplicacao(a, b)}")
print(f"Divisão: {divisao(a, b)}")
print(f"Resto da divisão: {resto_divisao(a, b)}")
print(f"Valor inteiro da divisão: {divisao_inteira(a, b)}")
print(f"Raiz quadrada do primeiro número: {raiz_quadrada(a)}")
print(f"Raiz quadrada do segundo número: {raiz_quadrada(b)}")
print(f"Exponencial (a^b): {exponencial(a, b)}")
