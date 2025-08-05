numeroR = int(input("qual numero voce quer treinar na tabuada: "))
acerto = 0
erro = 0
for i in range(1, 11):
    resposta =int(input(f"{numeroR} X {i}= "))
    if resposta == numeroR * i:
        print("Voce acertou parabemns")
        acerto = acerto + 1
    else:
        print(f"Voce errouuuuuu, o valor certo é {numeroR * i}")
        erro = erro + 1
print(f"Os acertos foram {acerto} e os erros foram {erro}")
