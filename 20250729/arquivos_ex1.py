#nome do arquivo
nome_do_arquivo = "20250729\\exemplo.txt"

with open(nome_do_arquivo,"w")as arquivo:

    #escrevendo no arquivo
    arquivo.write("hello,sesi!\n")
    arquivo.write("segunda linha de texto.\n")


#arquivos_ex2.py
nome_do_arquivo = "20250729\\exemplo.txt"

#adicionando a um arquivo
with open(nome_do_arquivo, "a") as arquivo:
    arquivo.write("linha adicionada ao final do arquivo.\n")


#arquivos_ex3.py
 
 #adicionando arquivo como somente leitura
 
with open(nome_do_arquivo,"r") as arquivo:
    #lendo o conteudo do arquivo
    conteudo = arquivo.read()

    #imprimindo o arquivo
    print(conteudo)


    
