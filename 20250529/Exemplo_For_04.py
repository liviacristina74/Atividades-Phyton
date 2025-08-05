#Somando números do intervalo informado limitando o maior número 
início= int (input("Informe o primeiro número:"))
fim = int (input( "informe o número final: "))
salto = int (input("informe o salto :" ))
texto = "Cálculo :"
soma = 0
for numero in range  (início , fim , salto):
    soma = soma + numero
    texto = texto + str(numero)
    if numero > 50:
        texto = texto + "\npassou de 50"
        break
    if numero != fim-1:
        texto = texto + " + "
print (f"{texto}")
print(f"soma : {soma}")
