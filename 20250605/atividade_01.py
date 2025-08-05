letra = input("Digite um caracter:")
letra=letra.lower()
if letra in "aeiou":
    print (f" essa letra é uma vogal!")
elif  letra in "bdghjklmnqrstvwyz":
    print ( f" essa letra é uma consoante!")
else:
    print("esse caracter é um símbolo!")


