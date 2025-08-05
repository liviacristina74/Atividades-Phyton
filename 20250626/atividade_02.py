import math

def menu():
    while True:
        print("\n=== MENU DE OPÇÕES ===")
        print("1 - Calcular Bhaskara")
        print("2 - Calcular área do quadrado")
        print("3 - Calcular volume do cubo")
        print("4 - Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            bhaskara()
        elif opcao == "2":
            area_quadrado()
        elif opcao == "3":
            volume_cubo()
        elif opcao == "4":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida. Tente novamente.")

def bhaskara():
    print("\n--- Cálculo da equação de Bhaskara ---")
    try:
        a = float(input("Digite o valor de a: "))
        b = float(input("Digite o valor de b: "))
        c = float(input("Digite o valor de c: "))

        delta = b**2 - 4*a*c

        if delta < 0:
            print("A equação não possui raízes reais.")
        elif delta == 0:
            x = -b / (2*a)
            print(f"A equação possui uma raiz real: x = {x}")
        else:
            x1 = (-b + math.sqrt(delta)) / (2*a)
            x2 = (-b - math.sqrt(delta)) / (2*a)
            print(f"As raízes da equação são: x1 = {x1} e x2 = {x2}")
    except ValueError:
        print("Entrada inválida! Digite números válidos.")

def area_quadrado():
    print("\n--- Cálculo da área do quadrado ---")
    try:
        lado = float(input("Digite o valor do lado do quadrado: "))
        area = lado ** 2
        print(f"A área do quadrado é: {area}")
    except ValueError:
        print("Entrada inválida! Digite um número válido.")

def volume_cubo():
    print("\n--- Cálculo do volume do cubo ---")
    try:
        aresta = float(input("Digite o valor da aresta do cubo: "))
        volume = aresta ** 3
        print(f"O volume do cubo é: {volume}")
    except ValueError:
        print("Entrada inválida! Digite um número válido.")

# Inicia o programa
menu()