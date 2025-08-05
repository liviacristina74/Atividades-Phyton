média_de_mulher=0
idade_de_mulher=0
média_de_homem=0
idade_de_homem=0
média_do_grupo=0
quantidade_de_mulher=0
quantidade_de_homem= 0
for i in range(5):
    idade= int (input ("digite a sua idade"))
    sexo= input ("digite o seu sexo(feminino/masculino)")
    if sexo=="feminino":
        quantidade_de_mulher +=1
        idade_de_mulher+=idade
    else:
        quantidade_de_homem +=1
        idade_de_homem+=idade

média_de_mulher = idade_de_mulher/quantidade_de_mulher
média_de_homem = idade_de_homem/quantidade_de_homem
média_do_grupo=(idade_de_mulher+idade_de_homem)/(quantidade_de_mulher+quantidade_de_homem)
print(f"a idade média das mulheres é {média_de_mulher}")
print(f" a idade média dos homens é {média_de_homem}")
print(f" a idade média dos grupo é {média_do_grupo}")

