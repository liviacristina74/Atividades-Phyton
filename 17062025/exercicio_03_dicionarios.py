aluno = {}

for i in range(3):
    nome_dos_alunos = input(f"digite os nomes dos {i+1}°alunos: ")
    nota_dos_alunos = float(input(f"digite a nota dos alunos ' {nome_dos_alunos}"))
    aluno[nome_dos_alunos]=nota_dos_alunos
      
print("nota dos alunos :")
soma_das_notas =0
for nome_dos_alunos, nota_dos_alunos in aluno.items():
    print(f"{nome_dos_alunos}: {nota_dos_alunos}")
    soma_das_notas += nota_dos_alunos
    media=soma_das_notas/3
    print(f"a media da turma é: {media}")