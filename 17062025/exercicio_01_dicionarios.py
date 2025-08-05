palavras = {
"gato":"cat",
"cachorro":"dog",
"carro":"car",
"moto":"Motorcycle",
"rato":"Mouse",
}
palavra=(input('digite a palavra a ser traduzido: ')).lower()
#verifica se a palavra esta no dicionario
if palavra in palavras:
    print(f"a traducao de '{palavra}'e ' {palavras[palavra]}'.")
else:
    print(f"a palavra  {palavra} nao foi encontrado")  

