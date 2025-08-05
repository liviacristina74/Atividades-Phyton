palavras=[]

while True:#comando de repetição
    palavra=input("digite uma palavra ('0' para sair):")
    if palavra=="0":
     break 
    palavras.append(palavra)

palavra= input("digite a palavra para contagem: ")
if palavra in palavras:
    quantidade= palavras.count(palavra)
    print(f"a palavra '{palavra}' apareceu {quantidade} vez(es) na lista.")
else:
    print("nenhuma palavra foi informada")