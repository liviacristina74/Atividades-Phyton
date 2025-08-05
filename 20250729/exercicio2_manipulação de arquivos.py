#abrindo o arquivo como somente leitura
with open("nomes.txt", "r") as arquivo:
    linhas = arquivo.readlines()


    #exiba os nomes com o numero da linha
    for i, nome in enumerate(linhas, start=1):
        print(f"{i}: {nome.strip()}")  