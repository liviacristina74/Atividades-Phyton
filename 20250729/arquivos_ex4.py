#criando arquivo 
nome_do_arquivo = "20250729\\exemplo4.txt"

#escrevendo no arquivo
with open(nome_do_arquivo, "w") as arquivo:
    arquivo.write("primeira\n")
    arquivo.write("segunda\n")
    arquivo.write("terceira\n")

#abrindo arquivo
with open(nome_do_arquivo, "r") as arquivo:
    #linha toda
    linha = arquivo.readline()
    print(f"1:{linha}")
    #somente 5 caracteres
    linha = arquivo.readline(5)
    print(f"2:{linha}")
    #somente 10 caracteres ou fim da linha
    linha =arquivo.readline(10)
    print(f"3:{linha}")
    #somente 10 caracteres ou fim da linha 
    linha = arquivo.readline(10)
    print(f"4:{linha}")