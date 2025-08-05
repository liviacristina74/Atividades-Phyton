#criando arquivo
nomes =[]
for i in range(3):
  nome = input(f"digite o nome")
  nomes.append(nome)

  #grava os nomes no arquivo nomes.txt, cada  um em uma nova linha
  with open("nomes.txt", "w",)as arquivo:
    for nome in nomes:
      arquivo.write(nome + "\n")

      print("nomes gravados com sucesso no arquivo nomes.txt!")


