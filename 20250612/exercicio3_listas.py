numero=[]#lista
while True:
 num=int(input("digite um  numero inteiro:('0' para poder sair:"))
 if num==0:
  break
 numero.append(num)


sem_repeticao=[]
repetidos=[]



for i in numero:
  if numero.count(i)>1:
        repetidos.append(i)
  else:
     sem_repeticao.append(i)


  numero.sort()
  sem_repeticao.sort
  numero.sort()
  repetidos.sort()
else:
   numero.reverse()
   sem_repeticao.reverse
   numero.reverse()
   repetidos.reverse

   print(f"numero repetidos {2}")
   print(f"numero sem repeticao {3}")
