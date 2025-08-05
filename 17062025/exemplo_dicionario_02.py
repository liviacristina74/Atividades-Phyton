#declarando um dicionario
supermercado ={
      "café": 15.00,
      "achocolatado": 10.00,
      "pão": 4.00,  
      "arroz": 10.00,
}

#imprimindo todos os itens

print("**"*30)
for chave, valor in supermercado.items():
    print(f"0 {chave}custa R$ {valor}")

    #escolhendo produto
    print("**"*30)

    while True:
        produto = input("Informe o produto a ser pesquisado(escreva 'fim' para sair):")
        if produto == 'fim':
            break
        if produto in supermercado:
            print(f"o produto {produto}custa R$ {supermercado[produto]}")
        else:
            print(f" o produto {produto}não foi encontrado")