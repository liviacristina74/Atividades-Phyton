import random
nomes=[]#lista
print("digite os nomes(digite '0' pra sair):")
while True:#laço de repetição
    nome=input("nome:")
    if nome.lower()=='0': #minusculo
        break
    nomes.append(nome)
    sorteados=[]
    while nomes:
        sorteados=random.choice(nomes)
        sorteados.append(sorteados)
        nomes.remove(sorteados)
print("ordem do sorteio.")
for i, nome in enumerate(sorteados,start=1):
    print(f"{i}º-{nome}")
    alfabetica=sorted(sorteados)
    print("\nLista de nomes em ordem alfabetica:")
    for nome in alfabetica:
        print(nome)