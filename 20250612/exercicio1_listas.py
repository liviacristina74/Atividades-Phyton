numero=[]
while True:
    num = int (input("digite um número inteiro (0 para sair):"))
    if num==0:
     break
    numero.append(num)

if numero:
   soma=sum(numero)
   multiplicacao=1
   for i in numero:
      multiplicacao*=i
   maior=max(numero)
   menor=min(numero)
   print("soma do numero:",soma)
   print("multiplicacao do numero:",multiplicacao)
   print("maior numero:",maior)
   print("menor numero: ",menor)
else:
   print("nenhum numero foi informado")