def main():
    numeros = []
    while True:
        try:
            num = int(input("Digite um número (0 para encerrar): "))
            if num == 0:
                break
            numeros.append(num)
        except ValueError:
            print("Por favor, digite um número inteiro válido.")

    pares = []
    impares = []

    for numero in numeros:
        if numero % 2 == 0:
            pares.append(numero)
        else:
            impares.append(numero)

    pares.sort()
    impares.sort()

    print("\nNúmeros pares em ordem crescente:", pares)
    print("Números ímpares em ordem crescente:", impares)

    soma_total = sum(numeros)
    print("\nSoma de todos os números digitados (exceto o zero):", soma_total)

# Executa o programa
main()
