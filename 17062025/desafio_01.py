contatos = {}  # Dicionário para armazenar os contatos

while True:
    nome = input("Digite o nome (ou 'fim' para encerrar): ")
    if nome.lower() == "fim":
        break
    telefone = input(f"Digite o telefone de {nome}: ")
    email = input(f"Digite o e-mail de {nome}: ")
    
    contatos[nome] = {"telefone": telefone, "email": email}

print("\nLista de contatos:")
for nome, info in contatos.items():
    print(f"Nome: {nome} | Telefone: {info['telefone']} | E-mail: {info['email']}")
