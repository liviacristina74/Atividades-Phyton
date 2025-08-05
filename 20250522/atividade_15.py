nome=str (input ("digite seu nome"))
idade=int (input ("digite sua idade"))
tem_carteira=str (input ("você tem carteira de habilitação"))
tem_veiculo=str (input (" você tem veiculo"))

if idade >=18:
    if tem_carteira == "sim":
        if tem_veiculo== "sim":
            print("pode dirigir")
        else:
            print("você precisa comprar um veiculo")
    else:
        print("você precisar tirar CNH")
else:
    print(" muito jovem para dirigir")











