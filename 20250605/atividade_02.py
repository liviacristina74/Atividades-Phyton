frase = input("digite uma frase ao usuário")
frase= frase.lower()
vogais="aeiou"
contador= 0
for letra in frase :
    if letra in vogais:
        contador+=1
print(f" a frase contém {contador}vogais.")
