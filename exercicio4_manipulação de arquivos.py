nome_do_arquivo="20250729\\alunos.e.notas.txt"

while True :
    nomes = input("digite o nome do aluno:")
    if (nomes =="sair"):
        break
    notas = float(input("digite a nota do aluno:"))
    with open(nome_do_arquivo, "a") as arquivo:
      arquivo.write(f"{nomes}={notas}")

