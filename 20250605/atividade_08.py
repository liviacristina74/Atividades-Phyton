maior=0
menor=0
soma=0
for i in range (7):
    numero = int (input(f" digite o {i+1}ºnumero inteiro" ))
    soma =+numero
    if maior is 0 or numero > maior:
        maior = numero
    if menor is 0 or numero < menor:
        menor = numero
media=soma/7
print(f"maior valor:{maior}")
print(f"menor valor:{menor}")
print(f"media dos numeros:{media:.2f}")
