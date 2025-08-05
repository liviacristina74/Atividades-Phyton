# Criando o dicionário vazio
frutas = {}

# Cadastrando 3 frutas
for i in range(3):
    nome = input(f"Digite o nome da {i+1} fruta: ")
    preco = float(input(f"Digite o preço por quilo da {nome}: R$ "))
    frutas[nome] = preco

# Mostrando o dicionário completo
print("\nDicionário de frutas e preços por quilo:")
print(frutas)
