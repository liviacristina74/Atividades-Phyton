nome_do_arquivo ="nomes.txt"
copia_do_arquivo ="copias de nomes.txt"
with open(nome_do_arquivo,"r") as arquivo:
    #lendo o conteudo do arquivo
    conteudo = arquivo.read()

with open(copia_do_arquivo, "a") as arquivo:
    arquivo.write(conteudo)
